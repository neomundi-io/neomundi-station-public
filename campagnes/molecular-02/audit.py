"""REINVENT 4.9.34 fixed public regression on Station, CPU only."""
from pathlib import Path
import datetime as dt, json, os, sys, csv, subprocess, hashlib, time, importlib.metadata
root=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def now():return dt.datetime.now(dt.timezone.utc).isoformat()
def save(p,obj):
    tmp=p.with_suffix('.tmp')
    tmp.write_text(json.dumps(obj,indent=2,allow_nan=False)+'\n')
    tmp.replace(p)
def compare(a,b):
    if not (a['ok'] and b['ok']): return None
    return {key:a[key]==b[key] for key in ('csv_sha256','ordered_sha256')}
def run():
    c=json.loads((root/'contract.json').read_bytes())
    day=now()[:10]
    if not c['start']<=day<=c['end']:return
    if importlib.metadata.version('reinvent')!=c['version_host'] or sha(root/'reference.prior')!=c['prior_sha256']:raise ValueError('version or prior')
    sys.path.insert(0,str(root/'reader'))
    from reinvent4_neomundi import read_run,ReinventRunRecorder
    target=root/'records'/day
    if target.exists():return
    target.mkdir(parents=True)
    data={'campaign':c['campaign'],'contract_sha256':sha(root/'contract.json'),'utc':now(),'runs':[],'complete':False}
    save(target/'receipt.json',data)
    for case,temp,cli in [('A',0.5,False),('B',2.0,False),('C',0.5,True)]:
        work=target/case
        work.mkdir()
        f=work/'input.toml'
        f.write_text('run_type = "sampling"\ndevice = "cpu"\njson_out_config = "resolved.json"\n'+
                     ('' if cli else 'seed = 123\n')+
                     '[parameters]\nmodel_file = "../../../reference.prior"\noutput_file = "output.csv"\nnum_smiles = 50\nunique_molecules = true\nrandomize_smiles = false\ntemperature = '+str(temp)+'\n')
        args=(['-s','123'] if cli else [])+['input.toml']
        record=dict(case=case,ok=False,start=now(),args=args,requested_seed=123,requested_temperature=temp,input_sha256=sha(f))
        data['runs'].append(record)
        try:
            with open(root/(day+'-'+case+'.log'),'wb') as log:
                result=subprocess.run([root/'venv/bin/reinvent',*args],cwd=work,timeout=240,stdout=log,stderr=subprocess.STDOUT,stdin=subprocess.DEVNULL)
            record['returncode']=result.returncode
            result.check_returncode()
            out=work/'output.csv'
            cfg=work/'resolved.json'
            resolved=json.loads(cfg.read_bytes())
            with out.open() as handle:values=[row['SMILES'] for row in csv.DictReader(handle)]
            if not values:raise ValueError('empty output')
            obs=read_run(out,config_path=cfg,model_file=root/'reference.prior',reinvent_version=c['version_host'])
            prepared=ReinventRunRecorder(submit=False).record(obs).prepared
            if len(values)!=prepared['molecules_returned']:raise ValueError('reader count mismatch')
            record.update(ok=True,rows=len(values),saved_seed=resolved.get('seed'),seed_field_present='seed' in resolved,
                          saved_temperature=resolved['parameters'].get('temperature'),csv_sha256=sha(out),config_sha256=sha(cfg),
                          ordered_sha256=hashlib.sha256(json.dumps(values,separators=(',',':')).encode()).hexdigest())
        except Exception as exc:
            record.update(ok=False,error=type(exc).__name__)
        record['end']=now()
        save(target/'receipt.json',data)
    a,b,c1=data['runs']
    data.update(complete=all(r['ok'] for r in data['runs']),temperature_comparison=compare(a,b),seed_comparison=compare(a,c1),finished=now())
    save(target/'receipt.json',data)
    print(day,[(r['case'],r['ok'],r.get('saved_seed')) for r in data['runs']],data['temperature_comparison'],data['seed_comparison'])
if __name__=='__main__':run()
