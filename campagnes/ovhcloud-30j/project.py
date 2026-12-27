"""Public projection of the ten fixed probes. No visitor payload is exported."""
import json
from hashlib import sha256
from pathlib import Path

def digest(text):
    return sha256(text.encode("utf-8")).hexdigest()

def extract(ledger, questions):
    rows = {}
    seen = set()
    for line in ledger.open(encoding="utf-8"):
        record = json.loads(line)
        kind = record["integrity"]["record_type"]
        p = record["payload"]
        oid = p.get("observation_id")
        if kind == "observation" and p.get("campaign_id") == "ovhcloud-30j":
            key = p["prompt_version"]
            if p["flow_type"] != "L" or digest(questions[key]) != p["prompt_sha256"]:
                raise ValueError("unexpected control")
            day = (p.get("received_at") or p["sent_at"])[:10]
            if not "2026-12-13" <= day <= "2027-01-11" or (day,key) in seen or oid in rows:
                raise ValueError("unexpected date or duplicate")
            seen.add((day,key))
            ok = p["execution_status"] == "ok"
            text = p["response_text"] if ok else None
            if ok and digest(text) != p["response_sha256"]:
                raise ValueError("invalid answer digest")
            rows[oid] = dict(question=key, date=day, received_at=p.get("received_at"),
                model=p["model_requested"], execution=p["execution_status"],
                response_text=text, response_sha256=p["response_sha256"] if ok else None,
                measurement=None, aggregates_publishable=None)
        elif oid in rows and kind == "measurement":
            if rows[oid]["measurement"] is not None:
                raise ValueError("multiple measurements")
            m = {k:p[k] for k in ("status","measurement_version","measured_at")}
            m["signals"] = {k:p["signals"].get(k) for k in ("coherence_score","stability_score","semantic_risk","semantic_instability_score","factual_hallucination_score")}
            if any(type(x) not in (int,float,type(None)) for x in m["signals"].values()):
                raise ValueError("unexpected signal")
            rows[oid]["measurement"] = m
        elif oid in rows and kind == "measurement_disclosure":
            rows[oid]["aggregates_publishable"] = p["aggregates_publishable"]
    return sorted(rows.values(),key=lambda x:(x["date"],x["question"]))


def publishable(ledger, questions, approved):
    rows = extract(ledger, questions)
    if not rows:
        raise ValueError("empty controls")
    for row in rows:
        if row["response_sha256"] not in approved:
            row["response_text"] = None
    return rows
