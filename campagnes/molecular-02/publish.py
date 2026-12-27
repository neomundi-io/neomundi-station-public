from pathlib import Path
import json,shutil,hashlib,os
root=Path('/home/ubuntu/station/vitrine/molecular-02')
rows=[]
for receipt in sorted(Path('records').glob('????-??-??/receipt.json')):
    item=json.loads(receipt.read_bytes())
    date=receipt.parent.name
    if item['utc'][:10]!=date:raise ValueError('date')
    for r in item['runs']:
        if not r['ok']:continue
        if r['case'] not in ('A','B','C'):raise ValueError('case')
        for f,key in [('input.toml','input_sha256'),('resolved.json','config_sha256'),('output.csv','csv_sha256')]:
            src=receipt.parent/r['case']/f
            raw=src.read_bytes()
            if hashlib.sha256(raw).hexdigest()!=r[key] or any(x in raw for x in (b'/home/',b'Bearer ',b'/etc/',b'PRIVATE KEY',b'api_key')):raise ValueError('unexpected artifact')
            dest=root/date/r['case']/f
            dest.parent.mkdir(parents=True,exist_ok=True)
            if dest.exists() and dest.read_bytes()!=raw:raise ValueError('archive mismatch')
            if not dest.exists():dest.write_bytes(raw)
            dest.chmod(0o644)
    rows.append(item)
tmp=root/'resultats.tmp'
tmp.write_text(json.dumps({'campaign':'molecular-02','entries':rows},indent=2)+'\n')
tmp.chmod(0o644)
tmp.replace(root/'resultats.json')
