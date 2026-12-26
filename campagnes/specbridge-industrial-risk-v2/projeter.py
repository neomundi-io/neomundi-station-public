"""Project permitted Station campaign metadata from a private JSONL register."""

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

CAMPAIGN = "specbridge-industrial-risk-v2"
SIGNALS = (
    "coherence_score", "factual_hallucination_score", "semantic_instability_score",
    "semantic_risk", "stability_score",
)


def project(ledger):
    collected = {}
    evidence = {}
    with Path(ledger).open(encoding="utf-8") as entries:
        for line in entries:
            if not line.endswith("\n"):
                break
            entry = json.loads(line)
            meta, value = entry["integrity"], entry["payload"]
            kind, subject = meta["record_type"], meta["subject_id"]
            if kind == "observation" and value.get("campaign_id") == CAMPAIGN:
                collected[subject] = {
                    "observation_id": subject,
                    "recorded_at": meta["recorded_at"],
                    "record_sha256": meta["record_sha256"],
                    "status": value["execution_status"],
                    "question": value["prompt_version"],
                    "model": value["model_requested"],
                    "slot": value["slot"],
                }
            if kind in {"mcp_source", "measurement"}:
                proof = {"record_sha256": meta["record_sha256"]}
                if kind == "measurement":
                    proof["status"] = value["status"]
                    proof["version"] = value["measurement_version"]
                    proof["signals"] = {
                        name: signal if type(signal) in (float, int, bool) else None
                        for name in SIGNALS
                        for signal in [value.get("signals", {}).get(name)]
                    }
                evidence.setdefault(subject, {})[kind] = proof
    observations = []
    for subject, item in collected.items():
        observations.append({**item, **evidence.get(subject, {})})
    return {
        "campaign": CAMPAIGN,
        "as_of_utc": datetime.now(timezone.utc).isoformat(),
        "expected": 3024,
        "attempted": len(observations),
        "succeeded": sum(row["status"] == "ok" for row in observations),
        "with_measurement_record": sum("measurement" in row for row in observations),
        "observations": observations,
    }


if __name__ == "__main__":
    print(json.dumps(project(sys.argv[1]), indent=2, allow_nan=False))
