#!/bin/bash
set -euo pipefail
export TZ=UTC
cd /home/ubuntu/station-shadow02
day=$(date +%F)
[[ "$day" < 2026-12-27 || "$day" > 2027-01-09 ]] && exit 0
exec 8>run.lock
flock -n 8 || exit 6
test ! -e PAUSE
sha256sum --quiet -c freeze.sha256
python3 -IB probe.py
python3 -IB - <<'PY'
from pathlib import Path
import json,os,datetime
rows=[]
for d in sorted(Path('.').glob('20??-??-??')):
    row=d/'record.json'
    if row.is_file():
        rows.append(json.loads(row.read_bytes()))
    else:
        rows.append({'utc':d.name,'complete':False,'error':'incomplete acquisition'})
out=Path('/home/ubuntu/station/vitrine/shadow-02/resultats.json')
tmp=out.with_suffix('.tmp')
tmp.write_text(json.dumps({'campaign':'shadow-02','entries':rows},indent=2)+'\n')
tmp.chmod(0o644)
tmp.replace(out)
PY

