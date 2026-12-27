"""Station: offline replay of policy reports and published execution receipts."""
import hashlib, importlib, json, sys, urllib.request
from pathlib import Path
from datetime import datetime, timezone

HERE=Path(__file__).resolve().parent
def sha(data):
    return hashlib.sha256(data).hexdigest()
def encode(x):
    return json.dumps(x,sort_keys=True,ensure_ascii=True,separators=(',',':')).encode()
def require(ok,reason):
    if not ok: raise ValueError(reason)
def read(root,path,expected):
    data=(root/path).read_bytes()
    require(sha(data)==expected,'source digest mismatch '+path)
    return data

def policy_report(root,s,path,dataset,allowed):
    src=root/'integrations'/s/'src'
    sys.path.insert(0,str(src))
    m=importlib.import_module(s.replace('-','_')+'_neomundi')
    require(Path(m.__file__).resolve().is_relative_to(src.resolve()),'unexpected module')
    kw=dict(classifier=m.AIdomainClassifier.from_default_list(),
            policy=m.AccessPolicy(allowed_domains=frozenset(allowed)))
    if dataset: kw['dataset']=dataset
    result=m.scan_once(str(root/path),**kw) if s=='squid' else m.scan_file(root/path,**kw)
    bad=len(result.tail.unparseable if s=='squid' else result.unparseable)
    def rows(items):
        return sorted([dict(vendor=x.vendor,domain=getattr(x,'domain',None),
                            count=x.app_count if s=='defender-cloud-apps' else x.event_count)
                       for x in items],key=encode)
    return dict(authorized=rows(result.report.authorized),
                outside=rows(result.report.unauthorized),unparseable=bad)

def shadow(root,c):
    out=[]
    for s,path,dataset in c['samples']:
        a,b=[policy_report(root,s,path,dataset,policy) for policy in c['policies']]
        require(a['unparseable']==b['unparseable'],'parse drift')
        require(not b['authorized'],'empty policy mismatch')
        out.append(dict(connector=s,sample=path,unit='apps' if s=='defender-cloud-apps' else 'events',
                        example=a,empty=b,changed=a!=b))
    return dict(samples=out,changed_reports=sum(x['changed'] for x in out),reports=len(out))

def molecular(raw):
    obj=json.loads(raw)
    records=obj['records']
    receipts={x['request_id']:x for x in obj['readback']}
    ids={x['request_id'] for x in records}
    require(obj['dry_run'] is False and len(ids)==len(records)==len(obj['readback'])==3 and ids==set(receipts),'receipt matching')
    items=[]
    for row in records:
        receipt=receipts[row['request_id']]
        require(row['submitted'] is True and receipt['http_status']==200 and receipt['persisted'] is True,'unconfirmed record')
        require('seed_recorded_by_reinvent' in row and len(bytes.fromhex(row['output_sha256']))==32,'missing field')
        items.append(dict(phase=row['phase'],receipt_sha256=sha(encode(receipt)),output_sha256=row['output_sha256'],
                          seed_recorded=row['seed_recorded_by_reinvent'] is not None))
    return dict(historical_records=items,receipts_matched=len(items),missing_seed=sum(not i['seed_recorded'] for i in items),
                distinct_output_hashes=len({i['output_sha256'] for i in items}),source_date=obj['started_utc'])

def measure(c,root,live=False):
    for path,digest in c['inputs'].items():read(root,path,digest)
    if c['id']=='shadow-01':return shadow(root,c)
    path,digest=next(iter(c['inputs'].items()))
    raw=read(root,path,digest)
    if live:
        with urllib.request.urlopen(c['public_source'],timeout=25) as r:
            raw=r.read(1000000)
        require(sha(raw)==digest,'public evidence changed')
    return molecular(raw)

def verify(c,root,ledger):
    require(ledger['campaign']==c['id'],'campaign mismatch')
    prev=None
    dates=set()
    expected=measure(c,root)
    for entry in ledger['entries']:
        item=entry.copy()
        digest=item.pop('sha256')
        require(sha(encode(item))==digest and item['previous']==prev,'broken chain')
        require(item['contract']==sha(encode(c)),'invalid contract')
        day=item['utc'][:10]
        require(c['start']<=day<=c['end'] and day not in dates,'unexpected day')
        if item['status']=='ok':
            require(item['result']==expected,'replay mismatch')
            dates.add(day)
        else:require(item['status']=='error' and item['result'] is None,'invalid failure')
        prev=digest
    return len(dates)

if __name__=='__main__':
    slug,folder,*args=sys.argv[1:]
    require(slug in ('shadow-01','molecular-01'),'unknown campaign')
    root=Path(folder).resolve()
    c=json.loads((HERE/slug/'contract.json').read_bytes())
    require(c['runner_sha256']==sha(Path(__file__).read_bytes()),'runner digest')
    if not args:print(encode(measure(c,root)).decode())
    elif args[0]=='verify':
        print(verify(c,root,json.loads(Path(args[1]).read_bytes())),'days verified')
    elif args[0]=='run':
        now=datetime.now(timezone.utc)
        path=Path(args[1])
        history=json.loads(path.read_bytes()) if path.exists() else {'campaign':slug,'entries':[]}
        day=now.date().isoformat()
        if not c['start']<=day<=c['end'] or now.strftime('%H:%M')<c['slot_utc']:sys.exit(0)
        rows=history['entries']
        if any(x['utc'][:10]==day and x['status']=='ok' for x in rows):sys.exit(0)
        if rows:
            for i,x in enumerate(rows):
                require(x['sha256']==sha(encode({k:v for k,v in x.items() if k!='sha256'})) and
                        x['contract']==sha(encode(c)) and x['previous']==(rows[i-1]['sha256'] if i else None),'invalid history')
        event=dict(contract=sha(encode(c)),previous=rows[-1]['sha256'] if rows else None,
                   utc=now.isoformat(),status='ok',result=None)
        try:event['result']=measure(c,root,True)
        except Exception as e:
            event.update(status='error',error=type(e).__name__)
            print(str(e),file=sys.stderr)
        event['sha256']=sha(encode(event))
        rows.append(event)
        tmp=path.with_suffix('.tmp')
        tmp.write_bytes(encode(history)+b'\n')
        tmp.chmod(0o644)
        tmp.replace(path)
        print(slug,day,event['status'],event['sha256'])
        sys.exit(0 if event['status']=='ok' else 1)
    else:raise ValueError('unknown action')
