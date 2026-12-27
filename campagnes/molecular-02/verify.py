"""Verify published artifacts entirely offline. Python 3.11+."""
from pathlib import Path
import json,csv,hashlib,sys,tomllib
def check(ok):
    if not ok:raise ValueError('inconsistent record')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
here=Path(__file__).parent
d=Path(sys.argv[1]) if len(sys.argv)>1 else here/'records'/'2026-12-27'
data=json.loads((d/'receipt.json').read_bytes())
check(data['campaign']=='molecular-02' and data['contract_sha256']==sha(here/'contract.json'))
check(data['utc'][:10]==d.name and [x['case'] for x in data['runs']]==list('ABC'))
for x in data['runs']:
    name=x['case']
    folder=d/name
    check(x['ok'] and x['returncode']==0)
    for f,k in [('input.toml','input_sha256'),('resolved.json','config_sha256'),('output.csv','csv_sha256')]:
        check(sha(folder/f)==x[k])
    cfg=json.loads((folder/'resolved.json').read_bytes())
    original=tomllib.loads((folder/'input.toml').read_text())
    check(cfg['parameters']['temperature']==x['saved_temperature']==original['parameters']['temperature']==x['requested_temperature'])
    check('seed' in cfg and cfg['seed']==x['saved_seed'])
    requested=int(x['args'][1]) if x['args'][0]=='-s' else original['seed']
    check(requested==x['requested_seed'])
    with (folder/'output.csv').open() as fp:values=[r['SMILES'] for r in csv.DictReader(fp)]
    check(len(values)==x['rows'] and len(values)>0)
    check(hashlib.sha256(json.dumps(values,separators=(',',':')).encode()).hexdigest()==x['ordered_sha256'])
    print(name,len(values),x['saved_seed'],x['csv_sha256'])
for j,key in [(1,'temperature_comparison'),(2,'seed_comparison')]:
    check(data[key]=={k:data['runs'][0][k]==data['runs'][j][k] for k in ('csv_sha256','ordered_sha256')})
print('Verified',data['utc'])
