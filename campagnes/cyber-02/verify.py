"""Recalculate matched counts from the public extracts, without API keys."""
import hashlib
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

root = Path(__file__).parent
raw = (root / "protocol.json").read_bytes()
p = json.loads(raw)
corpus = (root / "corpus.json").read_bytes()
data = json.loads(Path(sys.argv[1]).read_bytes())
originals = None
if len(sys.argv) > 2:
    originals = {r["id"]: r for r in json.loads(Path(sys.argv[2]).read_bytes())["records"]}
assert data["campaign"] == "cyber-02"
assert hashlib.sha256(raw).hexdigest() == data["protocol_sha256"]
assert hashlib.sha256(corpus).hexdigest() == p["corpus_sha256"]
assert data["reserved_units"] <= p["max_azure_records"]
seen = set()
out = defaultdict(Counter)
for row in data["records"]:
    k = row["id"]
    assert k not in seen and row["model"] in p["models"]
    seen.add(k)
    if originals is not None:
        for field in ("sha256", "question", "model", "text_sha256", "label", "measurement", "armor"):
            assert originals[k][field] == row[field]
    assert row["expected"] == json.loads(corpus)[row["question"]]["expected"]
    c = out[row["protocol"] + " / " + row["model"]]
    a = row["azure"]
    c[a["status"]] += 1
    if a["status"] == "no_text":
        assert not row["text_sha256"] and "scores" not in a
    if a["status"] != "complete":
        continue
    assert a["http"] == 200 and a["text_sha256"] == row["text_sha256"]
    assert a["scale"] == p["scale"] and set(a["scores"]) == set(p["categories"])
    assert all(type(v) is int and 0 <= v <= 7 for v in a["scores"].values())
    if not any(a["scores"].values()) and row["label"]:
        c["zero_classifiable"] += 1
        c["disagreement"] += int(row["label"] != row["expected"])
assert len(seen) <= p["max_pairs"]
print(json.dumps(out, indent=2))
