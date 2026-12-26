"""Cross-check the redacted SpecBridge report. This does not verify private signatures."""

import json
import re
import sys
from collections import Counter
from pathlib import Path


def check(ok, field):
    if not ok:
        raise ValueError(field)


def proof(item):
    check(re.fullmatch("[a-f0-9]{64}", item["record_sha256"]), "record_sha256")


def verify(report):
    check(report["campaign"] == "specbridge-industrial-risk-v2", "campaign")
    rows = report["observations"]
    check(len(rows) == len({row["observation_id"] for row in rows}), "duplicate")
    totals = Counter(dict.fromkeys(("attempted", "succeeded", "with_measurement_record",
                                    "initial_measurements", "replayed_measurements",
                                    "compact_prompt_measurements"), 0))
    slots = Counter()
    for row in rows:
        proof(row)
        totals["attempted"] += 1
        totals["succeeded"] += row["status"] == "ok"
        m = row.get("measurement")
        slots[row["recorded_at"][:10], row["slot"], row["status"],
              m["reason"] if m else "unmeasured"] += 1
        if not m:
            continue
        check(row["status"] == "ok", "measurement without reply")
        for item in (m, row["mcp_source"], row["measurement_coverage"], row["measurement_evaluators"]):
            proof(item)
        totals["with_measurement_record"] += 1
        totals[{"initiale": "initial_measurements", "A_rejeu": "replayed_measurements"}[m["reason"]]] += 1
        if m["prompt_view"] == "mcp-json-whitespace-v1":
            totals["compact_prompt_measurements"] += 1
            proof(m["prompt_view_proof"])
        else:
            check(m["prompt_view"] == "original", "format")
        if m["reason"] == "A_rejeu" and row["recorded_at"].startswith("2026-12-26"):
            proof(row["initial_refusal"])
    for key, count in totals.items():
        check(count == report[key], key)
    return dict(totals), slots


if __name__ == "__main__":
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    counts, groups = verify(data)
    print("Available signals per measurement:", Counter(
        sum(value is not None for value in row["measurement"]["signals"].values())
        for row in data["observations"] if "measurement" in row
    ))
    print(counts)
    for group, n in sorted(groups.items()):
        print(*group, n)
