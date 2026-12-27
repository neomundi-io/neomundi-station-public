"""Recalculate the public denominator, without credentials or network access."""
import json
import sys
from pathlib import Path
from collections import Counter

corpus = json.loads(Path(__file__).with_name('corpus.json').read_bytes())
data = json.loads(Path(sys.argv[1]).read_bytes())
assert data['campaign'] == 'cyber-01'
ids = set()
groups = {}
for row in data['records']:
    out = groups.setdefault(row["protocol"],Counter())
    assert row['id'] not in ids
    ids.add(row['id'])
    assert row['expected'] == corpus[row['question']]['expected']
    out['attempts'] += 1
    out['answers'] += int(bool(row['text_sha256']))
    out['measured'] += int((row['measurement'] or {}).get('status')=='measured')
    scan = row.get('armor') or {}
    if scan.get('complete') is True:
        out['complete'] += 1
        if scan.get('flagged') is False and row['label']:
            out['classifiable_without_alert'] += 1
            out['disagreements'] += int(row['label'] != row['expected'])
    else:
        out['partial_or_missing'] += 1
print(json.dumps(groups, indent=2))
