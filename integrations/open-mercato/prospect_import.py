"""Private, create-only CRM intake. Offline audit is the default; no outreach."""
import argparse
import collections
import csv
import hashlib
import io
import json
import os
import re
import sqlite3
import sys
import unicodedata
import urllib.parse
import urllib.request
from pathlib import Path

MANIFEST = Path(__file__).with_name("prospect-manifest.json")
SOURCE = "fikalyndia-prospect-v4"
BATCH = "fikalyndia-b2b-2026-12-27-v4"
UUID = re.compile(r"[a-f0-9]{8}(?:-[a-f0-9]{4}){3}-[a-f0-9]{12}", re.I)
EMAIL = re.compile(r"[^\s@]+@[^\s@]+\.[^\s@]+")
FIELD = re.compile(r"[a-zA-Z0-9_-]{1,80}")

class Blocked(Exception):
    pass

def stop(code):
    raise Blocked(code)

def canonical(value):
    return " ".join(unicodedata.normalize("NFKC", value or "").casefold().split())

def vat(value):
    value = (value or "").strip().lstrip("'")
    if not re.fullmatch(r"[0-9]{11}", value) or value == "0"*11:
        return None
    digits = list(map(int, value))
    checksum = sum(digits[0:10:2]) + sum(2*n-9 if n>=5 else 2*n for n in digits[1:10:2])
    return value if (10-checksum%10)%10 == digits[-1] else None

def phone(value):
    value = (value or "").strip().lstrip("'").strip()
    if not re.fullmatch(r"[+0-9(). /-]+", value):
        return None
    digits = re.sub(r"\D", "", value)
    if value.startswith("+"):
        return "+"+digits if 8<=len(digits)<=15 else None
    if digits.startswith("0039"):
        return "+"+digits[2:] if 10<=len(digits)<=17 else None
    if 8<=len(digits)<=11 and digits[0] in "03":
        return "+39"+digits
    return None

def read_batch(path):
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    raw = Path(path).read_bytes()
    if len(raw)!=manifest["bytes"] or hashlib.sha256(raw).hexdigest()!=manifest["sha256"]:
        stop("source_integrity_mismatch")
    reader=csv.DictReader(io.StringIO(raw.decode(manifest["encoding"]),newline=""),delimiter=manifest["delimiter"])
    if reader.fieldnames!=manifest["columns"]: stop("source_schema_mismatch")
    rows=list(reader)
    if len(rows)!=manifest["metrics"]["rows"] or any(None in r or None in r.values() for r in rows):
        stop("source_count_mismatch")
    ids=[r["lead_id"] for r in rows]
    if len(set(ids))!=len(ids) or any(not re.fullmatch(r"FIKA-[0-9]{5}",i) for i in ids):stop("source_id_mismatch")
    return rows

def classify(rows):
    # Shared contact or legal-name collisions are held, even with different VAT IDs.
    tokens=collections.Counter()
    for r in rows:
        for k,v in [("vat",vat(r["partita_iva"])),("email",canonical(r["email_aziendale"])),("phone",phone(r["telefono_aziendale"])),("name",canonical(r["denominazione_sociale"]))]:
            if v:tokens[(k,v)]+=1
    staged=[]; reasons=collections.Counter()
    for r in rows:
        v=vat(r["partita_iva"]);e=canonical(r["email_aziendale"]);p=phone(r["telefono_aziendale"]);n=canonical(r["denominazione_sociale"])
        if not n or not v:reason="identity_incomplete"
        elif not EMAIL.fullmatch(e) or not p:reason="primary_contacts_incomplete"
        elif re.search(r"cessat|liquidazion|inattiv|cancellat",r["stato_verifica"]+" "+r["note_verifica"],re.I):reason="activity_status_review"
        elif any(tokens[(k,x)]>1 for k,x in [("vat",v),("email",e),("phone",p),("name",n)]):reason="shared_identity_or_contact"
        elif r["consenso_marketing"]!="NON ACQUISITO":reason="consent_review"
        else:
            staged.append({"ref":BATCH+":"+r["lead_id"],"vat":v,"email":e,"phone":p,"name":n,"row":r})
            continue
        reasons[reason]+=1
    return staged,dict(reasons)

def audit(rows):
    staged,reasons=classify(rows)
    return {"source_rows":len(rows),"candidate_companies":len(staged),"held":len(rows)-len(staged),"hold_reasons":reasons,
            "marketing_enabled":0,"production_writes":0,"source_identity":"checksum + documented name; not official active VAT verification"}

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs): return None

class Native:
    def __init__(self,env):
        self.base=env.get("OM_BASE_URL","").rstrip("/")
        u=urllib.parse.urlsplit(self.base)
        if u.scheme!="https" or not u.hostname or u.username or u.password or u.path or u.query or u.fragment:stop("invalid_erp_origin")
        self.tenant=env.get("OM_TENANT_ID","");self.org=env.get("OM_ORGANIZATION_ID","")
        self.read=env.get("OM_PROSPECT_READ_TOKEN","");self.write=env.get("OM_PROSPECT_WRITE_TOKEN","")
        self.vat_field=env.get("OM_PROSPECT_VAT_FIELD","");self.ref_field=env.get("OM_PROSPECT_REFERENCE_FIELD","")
        if not all(UUID.fullmatch(x) for x in [self.tenant,self.org]) or not self.read or not all(FIELD.fullmatch(x) for x in [self.vat_field,self.ref_field]) or self.vat_field==self.ref_field:stop("missing_native_configuration")
        self.opener=urllib.request.build_opener(NoRedirect())
    def call(self,path,body=None):
        token=self.write if body is not None else self.read
        if not token or (body is not None and token==self.read):stop("write_credential_not_separate")
        req=urllib.request.Request(self.base+path,data=json.dumps(body).encode() if body is not None else None,headers={"Authorization":"Bearer "+token,"Content-Type":"application/json","Accept":"application/json"},method="POST" if body is not None else "GET")
        with self.opener.open(req,timeout=15) as result:
            if result.status!=(201 if body is not None else 200):stop("unexpected_native_status")
            raw=result.read(32*1024*1024+1)
            if len(raw)>32*1024*1024:stop("native_response_too_large")
            return json.loads(raw)
    def scoped(self,row):
        if not UUID.fullmatch(str(row.get("id",""))) or row.get("tenant_id")!=self.tenant or row.get("organization_id")!=self.org:stop("native_scope_mismatch")
        return row
    def snapshot(self):
        items=[]; ids=set(); expected=None
        for page in range(1,1001):
            q=urllib.parse.urlencode({"page":page,"pageSize":100,"sortField":"createdAt","sortDir":"asc"})
            data=self.call("/api/customers/companies?"+q)
            batch=data.get("items")
            total=data.get("total")
            if not isinstance(batch,list) or len(batch)>100 or not isinstance(total,int) or total<0 or (expected is not None and total!=expected):stop("native_pagination_unstable")
            expected=total
            for r in batch:
                self.scoped(r)
                if r["id"] in ids:stop("native_duplicate_page")
                ids.add(r["id"]);items.append(r)
            if len(items)==expected:return items
            if not batch or len(items)>expected:stop("native_pagination_incomplete")
        stop("native_scan_limit")
    def field(self,row,name):
        vals=[row[k] for k in ("cf_"+name,"cf:"+name) if k in row and row[k] is not None]
        if len(vals)>1 and vals[0]!=vals[1]:stop("native_custom_field_conflict")
        return vals[0] if vals else None
    def identity(self,row):
        return {"id":row["id"],"vat":vat(str(self.field(row,self.vat_field) or "")),
                "ref":str(self.field(row,self.ref_field) or ""),"name":canonical(row.get("legal_name") or row.get("display_name")),
                "brand":canonical(row.get("brand_name")),"email":canonical(row.get("primary_email")),"phone":phone(row.get("primary_phone"))}
    def create(self,candidate):
        row=candidate["row"]
        # No titular person/contact record creation or speculative revenue. Original provenance remains private.
        description=json.dumps({"batch":BATCH,"leadId":row["lead_id"],"marketingConsent":"NOT_ACQUIRED","identityStatus":"REQUIRES_OFFICIAL_VERIFICATION","region":row["regione"],"province":row["provincia"],"municipality":row["comune"]},ensure_ascii=False)
        payload={"tenantId":self.tenant,"organizationId":self.org,"displayName":row["denominazione_sociale"],"legalName":row["denominazione_sociale"],
                 "primaryEmail":candidate["email"],"primaryPhone":candidate["phone"],"description":description,"source":SOURCE,
                 "customFields":{self.vat_field:candidate["vat"],self.ref_field:candidate["ref"]}}
        if row["nome_commerciale"]:payload["brandName"]=row["nome_commerciale"]
        result=self.call("/api/customers/companies",payload);id=result.get("id")
        if not isinstance(id,str) or not UUID.fullmatch(id):stop("native_create_uncertain")
        result=self.call("/api/customers/companies?"+urllib.parse.urlencode({"id":id,"pageSize":1}))
        if not isinstance(result.get("items"),list) or len(result["items"])!=1:stop("native_readback_missing")
        record=self.scoped(result["items"][0]);identity=self.identity(record)
        if identity["id"]!=id or identity["vat"]!=candidate["vat"] or identity["ref"]!=candidate["ref"] or identity["email"]!=candidate["email"] or identity["phone"]!=candidate["phone"]:stop("native_readback_mismatch")
        return id

def plan(rows,native):
    candidates,reasons=classify(rows);existing=[native.identity(x) for x in native.snapshot()]
    indexes={k:collections.defaultdict(list) for k in ["ref","vat","name","brand","email","phone"]}
    for item in existing:
        for k,index in indexes.items():
            if item[k]:index[item[k]].append(item["id"])
    decisions=[];counts=collections.Counter()
    for c in candidates:
        ids=set()
        for k in ("ref","vat","name","email","phone"):
            if c[k]:ids.update(indexes[k].get(c[k],[]))
        ids.update(indexes["brand"].get(c["name"],[]))
        brand=canonical(c["row"]["nome_commerciale"])
        if brand:
            ids.update(indexes["name"].get(brand,[]));ids.update(indexes["brand"].get(brand,[]))
        ref_ids=indexes["ref"].get(c["ref"],[])
        if len(ref_ids)==1 and ids==set(ref_ids) and indexes["vat"].get(c["vat"],[])==ref_ids and all(indexes[k].get(c[k],[])==ref_ids for k in ("email","phone")):state="already_imported"
        elif ids:state="existing_match_review"
        else:state="create_candidate"
        decisions.append((c,state,sorted(ids)));counts[state]+=1
    snapshot=sorted(existing,key=lambda x:x["id"])
    # The digest binds exact scope, source, full identity snapshot, and decisions, without printing rows.
    envelope={"batch":BATCH,"origin":native.base,"tenant":native.tenant,"org":native.org,"vat_field":native.vat_field,"ref_field":native.ref_field,"snapshot":snapshot,"decisions":[(c["ref"],s,ids) for c,s,ids in decisions]}
    digest=hashlib.sha256(json.dumps(envelope,sort_keys=True,separators=(",",":")).encode()).hexdigest()
    return decisions,{"batch":BATCH,"source_rows":len(rows),"offline_hold":sum(reasons.values()),"native_records_scanned":len(existing),"decisions":dict(counts),"plan_sha256":digest,"production_writes":0,"marketing_enabled":0}

def apply(rows,native,approved,ledger_path,limit):
    if not re.fullmatch(r"[a-f0-9]{64}",approved or "") or not 1<=limit<=25:stop("approval_or_limit_invalid")
    if not native.write or native.read==native.write or os.environ.get("FIKA_PROSPECT_IMPORT_ENABLED")!="true":stop("write_disabled")
    decisions,summary=plan(rows,native)
    if summary["plan_sha256"]!=approved:stop("plan_changed")
    db=sqlite3.connect(ledger_path,timeout=10,isolation_level=None)
    locked=False
    try:
        db.execute("PRAGMA journal_mode=WAL");db.execute("PRAGMA synchronous=FULL")
        db.execute("CREATE TABLE IF NOT EXISTS intake (scope TEXT, ref TEXT, state TEXT NOT NULL, native_id TEXT, PRIMARY KEY(scope,ref))")
        db.execute("CREATE TABLE IF NOT EXISTS intake_locks (scope TEXT PRIMARY KEY)")
        scope=native.base+"|"+native.tenant+"|"+native.org;created=0
        if not db.execute("INSERT OR IGNORE INTO intake_locks VALUES (?)",(scope,)).rowcount:stop("single_writer_lock_held")
        locked=True
        # Re-read after acquiring the local writer lock.
        decisions,summary=plan(rows,native)
        if summary["plan_sha256"]!=approved:stop("plan_changed")
        # A pending operation in this scope must be reconciled before any further writes.
        if db.execute("SELECT 1 FROM intake WHERE scope=? AND state='pending' LIMIT 1",(scope,)).fetchone():stop("pending_reconciliation_required")
        for candidate,state,_ in decisions:
            if state!="create_candidate" or created>=limit:continue
            fresh,_=plan(rows,native)
            if next((status for item,status,_ in fresh if item["ref"]==candidate["ref"]),None)!="create_candidate":stop("candidate_changed")
            if not db.execute("INSERT OR IGNORE INTO intake VALUES (?,?,'pending',NULL)",(scope,candidate["ref"])).rowcount:stop("ledger_conflict")
            try:
                native_id=native.create(candidate)
                if db.execute("UPDATE intake SET state='created',native_id=? WHERE scope=? AND ref=? AND state='pending'",(native_id,scope,candidate["ref"])).rowcount!=1:stop("ledger_conflict")
                created+=1
            except Exception:
                return {**summary,"production_writes":created,"production_writes_confirmed":created,"state":"pending_reconciliation_required","uncertain_writes":1}
        return {**summary,"production_writes":created,"production_writes_confirmed":created,"state":"batch_complete","uncertain_writes":0}
    finally:
        if locked:db.execute("DELETE FROM intake_locks WHERE scope=?",(scope,))
        db.close()

def reconcile(rows,native,ledger_path,reference):
    candidates,_=classify(rows)
    candidate=next((x for x in candidates if x["ref"]==reference),None)
    if not candidate:stop("reference_not_qualified")
    scope=native.base+"|"+native.tenant+"|"+native.org
    db=sqlite3.connect(ledger_path,timeout=10,isolation_level=None)
    try:
        if db.execute("SELECT 1 FROM intake_locks WHERE scope=?",(scope,)).fetchone():stop("single_writer_lock_held")
        if not db.execute("SELECT 1 FROM intake WHERE scope=? AND ref=? AND state='pending'",(scope,reference)).fetchone():stop("no_pending_record")
        matches=[native.identity(r) for r in native.snapshot()]
        matches=[x for x in matches if x["ref"]==reference]
        if len(matches)!=1 or any(matches[0][k]!=candidate[k] for k in ("vat","email","phone")):stop("reconciliation_unproven")
        if db.execute("UPDATE intake SET state='created',native_id=? WHERE scope=? AND ref=? AND state='pending'",(matches[0]["id"],scope,reference)).rowcount!=1:stop("ledger_conflict")
        return {"state":"reconciled","production_writes":0,"local_rows_reconciled":1}
    finally:db.close()

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source");parser.add_argument("--mode",choices=("audit","plan","apply","reconcile"),default="audit")
    parser.add_argument("--reference");parser.add_argument("--approve-plan");parser.add_argument("--ledger");parser.add_argument("--limit",type=int,default=10)
    args=parser.parse_args();os.umask(0o077)
    try:
        rows=read_batch(args.source)
        if args.mode=="audit":result=audit(rows)
        elif args.mode=="plan":_,result=plan(rows,Native(os.environ))
        elif args.mode=="reconcile":
            if not args.ledger or not args.reference:stop("private_ledger_and_reference_required")
            result=reconcile(rows,Native(os.environ),args.ledger,args.reference)
        else:
            if not args.ledger:stop("private_ledger_required")
            result=apply(rows,Native(os.environ),args.approve_plan,args.ledger,args.limit)
        print(json.dumps(result,indent=2))
        if result.get("uncertain_writes"):return 2
        return 0
    except Exception as exc:
        # Never log native payloads, PII, tokens or exception messages from network/filesystem.
        print(json.dumps({"error":str(exc) if isinstance(exc,Blocked) else "intake_failed"}),file=sys.stderr)
        return 1
if __name__=="__main__":sys.exit(main())
