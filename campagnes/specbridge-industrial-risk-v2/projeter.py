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
    views = {}
    proofs = {}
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
            proof = {"record_sha256": meta["record_sha256"]}
            if kind == "mcp_source":
                evidence.setdefault(subject, {})[kind] = proof
            elif subject in collected:
                if kind == "measurement_absence":
                    evidence.setdefault(subject, {})["initial_refusal"] = proof
                if kind == "measurement_prompt_view":
                    if value["method"] != "mcp-json-whitespace-v1":
                        raise ValueError("Unknown input representation")
                    views[subject, value["measurement_id"]] = proof
                if kind in {"measurement_coverage", "measurement_evaluators"}:
                    proofs.setdefault((subject, value["measurement_id"]), {})[kind] = proof
                if kind == "measurement":
                    # Retain the first initial measure, otherwise the first replay.
                    # Never replace it with a regression or a later replay.
                    reason = value["measurement_reason"]
                    if reason not in ("initiale", "A_rejeu"):
                        continue
                    group = evidence.setdefault(subject, {})
                    if "measurement" in group:
                        continue
                    key = (subject, value["measurement_id"])
                    proof.update(
                        status=value["status"], version=value["measurement_version"],
                        reason=reason, recorded_at=meta["recorded_at"],
                        prompt_view="mcp-json-whitespace-v1" if key in views else "original",
                    )
                    if key in views:
                        proof["prompt_view_proof"] = views[key]
                    proof["signals"] = {
                        name: signal if type(signal) in (float, int, bool) else None
                        for name in SIGNALS
                        for signal in [value.get("signals", {}).get(name)]
                    }
                    group["measurement"] = proof
                    group["_key"] = key
    observations = []
    for subject, item in collected.items():
        group = evidence.get(subject, {})
        key = group.pop("_key", None)
        if key:
            group.update(proofs.get(key, {}))
        observations.append({**item, **group})
    measures = [row["measurement"] for row in observations if "measurement" in row]
    return {
        "campaign": CAMPAIGN,
        "as_of_utc": datetime.now(timezone.utc).isoformat(),
        "expected": 3024,
        "attempted": len(observations),
        "succeeded": sum(row["status"] == "ok" for row in observations),
        "with_measurement_record": sum("measurement" in row for row in observations),
        "initial_measurements": sum(m["reason"] == "initiale" for m in measures),
        "replayed_measurements": sum(m["reason"] == "A_rejeu" for m in measures),
        "compact_prompt_measurements": sum(m["prompt_view"] != "original" for m in measures),
        "observations": observations,
    }


if __name__ == "__main__":
    print(json.dumps(project(sys.argv[1]), indent=2, allow_nan=False))
