"""Extract the two published scores from the public profile. Never overwrite a dated reading."""
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
from urllib.request import urlopen

URL = "https://apis.io/providers/neomundi-io/"


def extract(raw):
    html = raw.decode("utf-8")
    dated = set(re.findall(r"scored (\d{4}-\d{2}-\d{2})\s*(?:&middot;|·)\s*rubric (v[\d.]+)", html))
    pairs = set(re.findall(r'data-score="([\d.]+)"[^>]*?data-agent-score="([\d.]+)"', html))
    if len(dated) != 1 or len(pairs) != 1 or 'data-name="NeoMundi"' not in html:
        raise ValueError("Check provider, scoring date, rubric and score format manually")
    date, rubric = dated.pop()
    kin, agent = map(float, pairs.pop())
    if not all(0 <= n <= 100 for n in (kin, agent)):
        raise ValueError("Unexpected scale")
    return dict(provider="neomundi-io", source=URL, scored_on=date, rubric=rubric,
                kin_score=kin, agent_readiness=agent, scale_max=100,
                source_sha256=sha256(raw).hexdigest())


if __name__ == "__main__":
    if len(sys.argv) > 1:
        file = Path(sys.argv[1])
        raw = file.read_bytes()
        stamp = datetime.fromtimestamp(file.stat().st_mtime, timezone.utc)
    else:
        with urlopen(URL, timeout=25) as response:
            raw = response.read()
        stamp = datetime.now(timezone.utc)
    record = extract(raw)
    record["retrieved_utc"] = stamp.isoformat(timespec="seconds")
    target = Path(__file__).with_name(record["scored_on"] + ".json")
    with target.open("x", encoding="utf-8", newline="\n") as out:
        json.dump(record, out, indent=2)
        out.write("\n")
    print(target.name)
