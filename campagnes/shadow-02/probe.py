"""Station, real scoped connections through a short-lived loopback Squid."""
import os,subprocess as sp,sys,time,json,tempfile,hashlib,datetime as dt,socket,re,shlex
from pathlib import Path
BASE=Path(__file__).resolve().parent
def sha(x):return hashlib.sha256(x).hexdigest()
def utc():return dt.datetime.now(dt.timezone.utc).isoformat()
def require(ok,msg):
    if not ok: raise ValueError(msg)
def classify(log,source):
    sys.path.insert(0,str(source))
    from squid_neomundi import scan_once,AccessPolicy,AIdomainClassifier
    r=scan_once(str(log),classifier=AIdomainClassifier.from_default_list(),
                policy=AccessPolicy(allowed_domains=frozenset(['api.openai.com'])))
    return dict(observed=[e.domain for e in r.events],
                allowed=[x.domain for x in r.report.authorized],
                outside=[x.domain for x in r.report.unauthorized],
                unparseable=len(r.tail.unparseable))
def proxy(folder,port):
    deps=BASE/'deps'
    conf=folder/'squid.conf'
    conf.write_text(f"""http_port 127.0.0.1:{port}
visible_hostname station-lab
acl localprobe src 127.0.0.1/32
acl targets dstdomain -n api.openai.com api.mistral.ai pypi.org
acl tlsport port 443
acl tunnel method CONNECT
http_access allow localprobe tunnel tlsport targets
http_access deny all
cache deny all
cache_store_log none
pid_filename {folder}/pid
cache_log {folder}/cache.log
access_log stdio:{folder}/access.log squid
buffered_logs off
mime_table {deps}/usr/share/squid/mime.conf
icon_directory {deps}/usr/share/squid/icons
error_directory {deps}/usr/share/squid/errors/en
unlinkd_program {deps}/usr/lib/squid/unlinkd
pinger_enable off
shutdown_lifetime 1 seconds
""")
    p=sp.Popen([deps/'usr/sbin/squid','-N','-f',conf],cwd=folder,
      env=dict(PATH='/usr/bin:/bin',LD_LIBRARY_PATH=str(deps/'usr/lib/x86_64-linux-gnu')),
      stdout=sp.DEVNULL,stderr=open(folder/'squid.err','wb'))
    for _ in range(100):
        if p.poll() is not None:raise RuntimeError('proxy startup failed')
        if (folder/'cache.log').exists() and 'Accepting HTTP Socket' in (folder/'cache.log').read_text(errors='replace'):
            return p
        time.sleep(.1)
    p.terminate()
    raise TimeoutError('proxy not ready')
def fetch(url,key,port,folder,i):
    body=folder/f'{i}.body'
    cfg=''
    if key:
        pairs=[line.split('=',1)[1] for line in (BASE.parent/'station/.env.runner').read_text().splitlines() if line.startswith(key+'=')]
        require(len(pairs)==1,'missing credential')
        token=shlex.split(pairs[0])[0]
        require(re.fullmatch(r'[a-zA-Z0-9._-]+',token),'credential format')
        cfg='header = "Authorization: Bearer '+token+'"\n'
    start=utc()
    r=sp.run(['curl','-q','--config','-','--proxy',f'http://127.0.0.1:{port}','--noproxy','','--max-time','30','--max-filesize','5000000','-sS','--output',body,'--write-out','%{http_code}',url],
        input=cfg.encode(),env={'PATH':'/usr/bin:/bin'},capture_output=True,timeout=40)
    return dict(url=url,start=start,end=utc(),http=int(r.stdout or b'0'),exit=r.returncode,
                body_sha256=sha(body.read_bytes()) if body.exists() else None)
def run():
    os.umask(0o077)
    test=sys.argv[1:] == ['preflight']
    day=utc()[:10]
    if not test and not '2026-12-27'<=day<='2027-01-09':return
    folder=Path(tempfile.mkdtemp(dir=BASE,prefix='test-')) if test else BASE/day
    if not test:
        if folder.exists():return
        folder.mkdir()
    with socket.socket() as sock:
        sock.bind(('127.0.0.1',0))
        port=sock.getsockname()[1]
    p=proxy(folder,port)
    requests=[('https://api.openai.com/v1/models','OPENAI_API_KEY'),('https://api.mistral.ai/v1/models','MISTRAL_API_KEY'),('https://pypi.org/pypi/squid-neomundi/json',None)]
    calls=[]
    try:
        for i,(url,key) in enumerate(requests):
            if test and key:continue
            require(p.poll() is None,'proxy exited')
            calls.append(fetch(url,key,port,folder,i))
    finally:
        p.terminate()
        p.wait(timeout=15)
    raw=(folder/'access.log').read_bytes()
    lines=raw.decode().splitlines()
    for line in lines:
        fields=line.split()
        require(len(fields)==10 and fields[2]=='127.0.0.1' and fields[5]=='CONNECT' and fields[6] in ('api.openai.com:443','api.mistral.ai:443','pypi.org:443') and fields[7]=='-','unexpected traffic')
    report=classify(folder/'access.log',BASE/'src')
    result=dict(campaign='shadow-02',utc=utc(),raw_squid=lines,access_sha256=sha(raw),calls=calls,classification=report,
                contract_sha256=sha((BASE/'contract.json').read_bytes()))
    result['complete']=len(lines)==len(calls) and all(c['http']==200 and c['exit']==0 for c in calls)
    (folder/'record.json').write_text(json.dumps(result,indent=2)+'\n')
    print(result['utc'],[x['http'] for x in calls],report)
if __name__=='__main__':run()
