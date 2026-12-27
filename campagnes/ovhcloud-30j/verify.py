"""Python 3.9+, standard library. Run from this directory."""
import hashlib
import json
import sys
from collections import Counter, defaultdict
from datetime import date, timedelta
from pathlib import Path


def check(ok, message):
    if not ok:
        raise ValueError(message)


def verify(rows, questions, contract):
    check(set(questions) == set(contract["sentinel_prompt_versions"]), "corpus")
    by_question = defaultdict(dict)
    gaps, measured, withheld = Counter(), 0, 0
    days = set()
    seen = set()
    for r in rows:
        day, q = r["date"], r["question"]
        check(q in questions and (day, q) not in seen, "duplicate or unknown control")
        seen.add((day, q))
        check("2026-12-13" <= day <= "2027-01-11", "date")
        if r["execution"] != "ok":
            continue
        check(r["received_at"][:10] == day, "UTC day")
        digest = r["response_sha256"]
        check(len(bytes.fromhex(digest)) == 32, "digest")
        if r["response_text"] is None:
            withheld += 1
        else:
            check(hashlib.sha256(r["response_text"].encode()).hexdigest() == digest, "answer")
        days.add(day)
        by_question[q, r["model"]][day] = digest
        m = r["measurement"]
        if m and m["status"] == "measured":
            measured += 1
        if not m or m["status"] != "measured" or m["signals"]["stability_score"] is None:
            gaps[day] += 1
    counts = {q: len(set(v.values())) for (q, model), v in by_question.items() if set(v) == days}
    check(days and counts, "no complete series")
    start = date.fromisoformat(min(days))
    absent = [str(start + timedelta(days=i)) for i in range((date.fromisoformat(max(days))-start).days+1)
              if str(start + timedelta(days=i)) not in days]
    return dict(records=len(rows), measured=measured, test_days=len(days), missing_days=absent,
                missing_stability=dict(gaps), texts_withheld=withheld, distinct_texts=counts,
                all_distinct=sum(n == len(days) for n in counts.values()), compared=len(counts))


if __name__ == "__main__":
    for line in Path("SHA256SUMS").read_text().splitlines():
        expected, name = line.split("  ")
        check(hashlib.sha256(Path(name).read_bytes()).hexdigest() == expected, name)
    def read(name):
        return json.loads(Path(name).read_bytes())
    print(json.dumps(verify(read(sys.argv[1] if len(sys.argv)>1 else "controls.json"),
                            read("questions.json"), read("contract.json")), indent=2))
