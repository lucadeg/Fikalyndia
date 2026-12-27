import os
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path
import prospect_import as p

def valid_vat(prefix):
    digits=list(map(int,prefix))
    n=sum(digits[0:10:2])+sum(2*x-9 if x>=5 else 2*x for x in digits[1:10:2])
    return prefix+str((10-n%10)%10)

def row(i=1,**overrides):
    r={"lead_id":f"FIKA-{i:05}","partita_iva":valid_vat(f"{i:010}"),"denominazione_sociale":f"Synthetic company {i}","nome_commerciale":f"Synthetic brand {i}","email_aziendale":f"company{i}@example.invalid","telefono_aziendale":f"+3933312345{i:02}","stato_verifica":"documented identity","note_verifica":"","consenso_marketing":"NON ACQUISITO","regione":"Puglia","provincia":"BA","comune":"Test"}
    return {**r,**overrides}

class Fake:
    base="https://example.invalid";tenant="11111111-1111-4111-8111-111111111111";org="22222222-2222-4222-8222-222222222222"
    read="synthetic-read";write="synthetic-write";vat_field="vat";ref_field="reference"
    def __init__(self):self.records=[];self.writes=0;self.lose=False
    def snapshot(self):return list(self.records)
    def identity(self,r):return r
    def create(self,c):
        self.writes+=1
        self.records.append({k:c[k] for k in ("ref","vat","name","email","phone")}|{"id":f"{self.writes:08}-1111-4111-8111-111111111111","brand":p.canonical(c["row"]["nome_commerciale"])})
        if self.lose:raise TimeoutError()
        return self.records[-1]["id"]

class TestIntake(unittest.TestCase):
    def test_checksum_and_phone(self):
        v=valid_vat("1234567890")
        self.assertEqual(p.vat(v),v);self.assertIsNone(p.vat(v[:-1]+str((int(v[-1])+1)%10)))
        self.assertEqual(p.phone("' +39 3331234567"),"+393331234567");self.assertIsNone(p.phone("N/A"))
    def test_unqualified_and_shared_records_held(self):
        rows=[row(1),row(2,partita_iva=""),row(3,email_aziendale=""),row(4,stato_verifica="liquidazione"),row(5,telefono_aziendale=row(6)["telefono_aziendale"]),row(6)]
        result=p.audit(rows);self.assertEqual(result["candidate_companies"],1);self.assertEqual(result["held"],5)
        self.assertEqual(result["marketing_enabled"],0);self.assertEqual(result["hold_reasons"]["shared_identity_or_contact"],2)
    def test_manifest_rejects_modified_file(self):
        with tempfile.TemporaryDirectory() as d:
            f=Path(d)/"file.csv";f.write_text("not the approved source")
            with self.assertRaisesRegex(p.Blocked,"source_integrity_mismatch"):p.read_batch(f)
    def test_native_existing_matches_never_overwritten(self):
        api=Fake();c=p.classify([row(1)])[0][0]
        api.records=[{"id":"native-id","ref":"","vat":c["vat"],"email":"","phone":None,"name":"different legal name","brand":""}]
        _,summary=p.plan([row(1),row(2)],api)
        self.assertEqual(summary["decisions"],{"existing_match_review":1,"create_candidate":1});self.assertEqual(api.writes,0)
    def test_approval_changed_rejected(self):
        api=Fake()
        with tempfile.TemporaryDirectory() as d,patch.dict(os.environ,{"FIKA_PROSPECT_IMPORT_ENABLED":"true"}):
            with self.assertRaisesRegex(p.Blocked,"plan_changed"):p.apply([row(1)],api,"0"*64,Path(d)/"ledger",1)
        self.assertEqual(api.writes,0)
    def test_create_only_idempotent(self):
        api=Fake();rows=[row(1),row(2)]
        with tempfile.TemporaryDirectory() as d,patch.dict(os.environ,{"FIKA_PROSPECT_IMPORT_ENABLED":"true"}):
            ledger=Path(d)/"ledger";_,summary=p.plan(rows,api)
            result=p.apply(rows,api,summary["plan_sha256"],ledger,1);self.assertEqual(result["production_writes_confirmed"],1)
            _,summary=p.plan(rows,api);self.assertEqual(summary["decisions"],{"already_imported":1,"create_candidate":1})
            p.apply(rows,api,summary["plan_sha256"],ledger,1)
            _,summary=p.plan(rows,api);self.assertEqual(summary["decisions"],{"already_imported":2})
            p.apply(rows,api,summary["plan_sha256"],ledger,1)
            self.assertEqual(api.writes,2)
    def test_lost_response_stops_and_recovers_only_via_readback(self):
        api=Fake();api.lose=True;rows=[row(1),row(2)]
        with tempfile.TemporaryDirectory() as d,patch.dict(os.environ,{"FIKA_PROSPECT_IMPORT_ENABLED":"true"}):
            ledger=Path(d)/"ledger";_,summary=p.plan(rows,api)
            result=p.apply(rows,api,summary["plan_sha256"],ledger,2)
            self.assertEqual(result["uncertain_writes"],1);self.assertEqual(api.writes,1)
            _,summary=p.plan(rows,api)
            with self.assertRaisesRegex(p.Blocked,"pending_reconciliation_required"):p.apply(rows,api,summary["plan_sha256"],ledger,2)
            result=p.reconcile(rows,api,ledger,p.BATCH+":"+rows[0]["lead_id"])
            self.assertEqual(result["local_rows_reconciled"],1);self.assertEqual(api.writes,1)
    def test_no_write_without_gate(self):
        api=Fake();_,summary=p.plan([row(1)],api)
        with patch.dict(os.environ,{"FIKA_PROSPECT_IMPORT_ENABLED":"false"}):
            with self.assertRaisesRegex(p.Blocked,"write_disabled"):p.apply([row(1)],api,summary["plan_sha256"],"unused",1)
        self.assertEqual(api.writes,0)

if __name__=="__main__":unittest.main()
