"""Read-only, offline validation of the private prospect batch; never prints records."""
import argparse
import csv
import hashlib
import io
import json
from collections import Counter
from pathlib import Path


def validate(source, manifest):
    raw = Path(source).read_bytes()
    if len(raw) != manifest["bytes"] or hashlib.sha256(raw).hexdigest() != manifest["sha256"]:
        raise ValueError("Source size or SHA-256 mismatch")
    reader = csv.DictReader(io.StringIO(raw.decode(manifest["encoding"]), newline=""), delimiter=manifest["delimiter"])
    if reader.fieldnames != manifest["columns"]:
        raise ValueError("Unexpected CSV schema")
    rows = list(reader)
    if any(None in row or None in row.values() for row in rows):
        raise ValueError("Malformed CSV row")
    ids = [row["lead_id"] for row in rows]
    if not all(ids) or len(set(ids)) != len(ids):
        raise ValueError("Missing or repeated source lead ID")
    e, t = "email_aziendale", "telefono_aziendale"
    a, b = "email_alternativa_registro", "telefono_alternativo_registro"

    def stats(rr):
        return {
            "rows": len(rr),
            "email": sum(bool(x[e]) for x in rr),
            "phone": sum(bool(x[t]) for x in rr),
            "both": sum(bool(x[e] and x[t]) for x in rr),
            "any_primary": sum(bool(x[e] or x[t]) for x in rr),
            "any_contact": sum(bool(x[e] or x[t] or x[a] or x[b]) for x in rr),
            "all_required": sum(all(x[k] for k in manifest["required_full_fields"]) for x in rr),
        }

    metrics = stats(rows)
    regions = {k: stats([x for x in rows if x["regione"] == k]) for k in sorted({x["regione"] for x in rows})}
    if metrics != manifest["metrics"] or regions != manifest["by_region"]:
        raise ValueError("Coverage reconciliation failed")
    vats = Counter(x["partita_iva"].strip() for x in rows if x["partita_iva"].strip())
    groups = sum(v > 1 for v in vats.values())
    vat_rows = sum(v for v in vats.values() if v > 1)
    if (groups, vat_rows) != (manifest["duplicate_vat_groups"], manifest["duplicate_vat_rows"]):
        raise ValueError("VAT duplicate reconciliation failed")
    return {"integrity": "PASS", "metrics": metrics, "by_region": regions,
            "duplicate_vat_groups": groups, "duplicate_vat_rows": vat_rows,
            "import_status": "NOT_IMPORTED", "marketing_status": "DISABLED"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    parser.add_argument("--manifest", type=Path, default=Path(__file__).with_name("manifest.json"))
    args = parser.parse_args()
    try:
        print(json.dumps(validate(args.csv, json.loads(args.manifest.read_text(encoding="utf-8"))), indent=2))
    except (OSError, ValueError, UnicodeError, csv.Error) as exc:
        # Never echo exception content: malformed input may include personal data.
        parser.exit(1, "Validation failed: check private source, schema and manifest.\n")
