import json,csv,hashlib,sys
from pathlib import Path
from html.parser import HTMLParser
class Bundle(HTMLParser):
    def __init__(self):
        super().__init__();self.active=False;self.text=""
    def handle_starttag(self,tag,attrs):
        if tag=="script" and dict(attrs).get("id")=="bundle":self.active=True
    def handle_endtag(self,tag):
        if tag=="script":self.active=False
    def handle_data(self,value):
        if self.active:self.text+=value
def verify(root):
    count=0
    for m in json.loads((root/"inventaire.json").read_text(encoding="utf-8")):
        folder=root/m["campagne"]
        assert json.loads((folder/"manifeste.json").read_text(encoding="utf-8"))==m
        for file,digest in m["fichiers"].items():
            assert hashlib.sha256((folder/file).read_bytes()).hexdigest()==digest,file
        rows=[json.loads(line) for line in (folder/"observations.jsonl").read_text(encoding="utf-8").splitlines()]
        ids=[r["id"] for r in rows]
        assert len(set(ids))==len(ids)==m["fiches"]
        with (folder/"synthese.csv").open(encoding="utf-8-sig",newline="") as stream:
            assert [r["id"] for r in csv.DictReader(stream)]==ids
        assert m["textes"]==sum(bool(r["response"]) for r in rows)
        html=Bundle();html.feed((folder/"lire.html").read_text(encoding="utf-8"))
        assert json.loads(html.text)["rows"]==rows
        for r in rows:
            data=r["data"];obs=data.get("observation",data);p=obs.get("payload",obs)
            if r["response"] and p.get("response_sha256"):
                assert hashlib.sha256(r["response"].encode()).hexdigest()==p["response_sha256"],r["id"]
            for meas in r["measurement"] if isinstance(r["measurement"],list) else []:
                if isinstance(meas,dict) and meas.get("observation_id"):
                    assert meas["observation_id"]==r["id"]
        count+=len(rows)
    print(f"{root}: {count} fiches vérifiées")
if __name__=="__main__":
    verify(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent)
