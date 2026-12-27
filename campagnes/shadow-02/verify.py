"""Verify a native Squid acquisition against NeoMundi's offline classification."""
import sys,json,hashlib
from pathlib import Path
from probe import classify,require,sha
base=Path(__file__).parent
record=json.loads(Path(sys.argv[1]).read_bytes())
log=Path(sys.argv[2])
source=Path(sys.argv[3]).resolve()
contract=(base/'contract.json').read_bytes()
require(record['contract_sha256']==sha(contract),'contract mismatch')
require(sha((base/'probe.py').read_bytes())==json.loads(contract)['probe_sha256'],'reader mismatch')
require(sha(log.read_bytes())==record['access_sha256'],'raw log mismatch')
require(log.read_text().splitlines()==record['raw_squid'],'log lines mismatch')
require([c['url'] for c in record['calls']]==json.loads(contract)['calls'],'unexpected calls')
require(classify(log,source)==record['classification'],'classification mismatch')
print('OK',record['utc'],record['classification'])
