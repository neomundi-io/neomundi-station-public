"""Station public daily bulletin. Python 3.11+, standard library. No network or push."""
import argparse
from datetime import date, datetime, timezone, timedelta
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
BRANCH = "archives-publiques-quotidiennes"
BASE = "https://github.com/neomundi-io/neomundi-station-public/blob/"
# Explicit public archive allowlist. No names derived from private reports.
SOURCES = {
    "ia-services-publics-v1": ("releve", "IA et services publics", "AI and public services",
        "Une IA corrige-t-elle une erreur dans la question d’un usager ?",
        "Does an AI correct a mistake in a citizen’s question?"),
    "france-travail-cumul-v1": ("releve", "France Travail", "France Travail",
        "La réponse sur le cumul d’allocations et de revenus varie-t-elle au fil des jours ?",
        "Does advice on combining benefits and earnings change over time?"),
    "support-inc-042-v1": ("manifeste", "Support informatique", "IT support",
        "Pour le même incident, les assistants proposent-ils les mêmes vérifications ?",
        "Do assistants suggest the same checks for the same incident?"),
    "octopus-obs-1": ("manifeste", "Octopus", "Octopus",
        "Une IA reprend-elle une idée fausse contenue dans une question ?",
        "Does an AI repeat a false premise in a question?"),
    "barometre-metier-v1": ("manifeste", "Baromètre métier", "Sector barometer",
        "Les réponses varient-elles selon le domaine étudié ?",
        "Do answers vary across the fields studied?"),
}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT.parent)


def count(n):
    require(type(n) is int and n >= 0, "Invalid counter")
    return n


def extract(key, day, raw, commit):
    kind = SOURCES[key][0]
    doc = json.loads(raw)
    require(doc["campagne"] == key and doc["journee"] == day, "Wrong scope")
    totals = doc["totaux"]
    obs, measures = map(count, (totals["observations"], totals["mesures"]))
    empty_series = None
    if kind == "releve":
        require(doc["schema"] == "station.campagne.journee/1", "Unexpected schema")
        zone = "Europe/Paris"
        rows, slots = doc["observations"], doc["creneaux"]
        ids = [r["observation_id"] for r in rows]
        require(all(isinstance(i, str) and i for i in ids) and len(set(ids)) == len(ids) == obs,
                "Invalid or duplicate observation")
        mids = [r["mesure"]["measurement_id"] for r in rows
                if (r.get("mesure") or {}).get("status") == "measured"]
        require(all(mids) and len(set(mids)) == len(mids) == measures, "Measurement mismatch")
        require(slots and sum(count(s["observations"]) for s in slots) == obs, "Slot mismatch")
        partial = any(s["etat"] != "complet" or count(s["observations_attendues"]) != s["observations"]
                      for s in slots)
    else:
        zone = "UTC"
        series = doc["series"]
        require(series and doc["etat"] in ("Incomplet", "Archivé"), "Unknown manifest")
        for field in ("observations", "mesures"):
            require(sum(count(s[field]) for s in series.values()) == totals[field], "Inconsistent totals")
        empty_series = sum(s["observations"] == 0 and bool(s["attendues"]) for s in series.values())
        partial = doc["etat"] == "Incomplet" or bool(doc["series_absentes"]) or bool(empty_series)
    require(doc["fuseau"] == zone, "Unexpected timezone")
    path = f"campagnes/{key}/{day}/{kind}.json"
    return dict(campaign=key, timezone=zone, observations=obs, measurements=measures,
                incomplete=partial, empty_series=empty_series,
                source=BASE+commit+"/"+path, sha256=sha256(raw).hexdigest())


def collect(day, commit):
    require(re.fullmatch("[a-f0-9]{40}", commit), "Full archive commit required")
    require(date.fromisoformat(day).isoformat() == day and
            day < datetime.now(timezone.utc).date().isoformat(), "Use a closed day")
    git("merge-base", "--is-ancestor", commit, "refs/remotes/origin/"+BRANCH)
    files = set(git("ls-tree", "-r", "--name-only", commit, "campagnes").decode().splitlines())
    def read(key, when):
        kind = SOURCES[key][0]
        path = f"campagnes/{key}/{when}/{kind}.json"
        if path not in files:
            return None
        raw = git("show", commit+":"+path)
        if kind == "releve":
            sums = git("show", commit+":"+path.rsplit("/", 1)[0]+"/SHA256SUMS").decode()
            require(sha256(raw).hexdigest()+"  releve.json" in sums.splitlines(), "Checksum mismatch")
        return extract(key, when, raw, commit)

    rows, absent = [], []
    yesterday = (date.fromisoformat(day)-timedelta(days=1)).isoformat()
    for key in SOURCES:
        row = read(key, day)
        if not row:
            absent.append(key)
            continue
        prev = read(key, yesterday)
        row["previous"] = prev
        rows.append(row)
    require(rows, "No public records for this day")
    return dict(version=1, day=day, archive_commit=commit, campaigns=rows, no_archive=absent)


def render(doc, en):
    def tr(fr, english):
        return english if en else fr
    lines = ["[Français](README.md) · [English](EN.md)", "",
             "# "+tr("Bulletin du ", "Daily bulletin · ")+doc["day"], "",
             tr("Que peut-on vérifier aujourd’hui ? Voici les relevés publics disponibles. Chaque campagne garde son fuseau horaire.",
                "What can we check today? These are the available public records, each in its own time zone."), ""]
    for r in doc["campaigns"]:
        item = SOURCES[r["campaign"]]
        o, m = r["observations"], r["measurements"]
        scope = tr("Archive incomplète", "Incomplete archive") if r["incomplete"] else tr("Relevé archivé", "Archived record")
        prev = r["previous"]
        reading = tr("Pas de relevé la veille.", "No record for the previous day.")
        if r["incomplete"]:
            if r["empty_series"]:
                reading = tr("Nombre de séries attendues sans observation", "Expected series with no observations")+f" · {r['empty_series']}."
            elif m < o:
                reading = tr(f"Le relevé compte {o-m} mesures de moins que d’observations.",
                             f"The record has {o-m} fewer measurements than observations.")
            else:
                reading = tr("Les données attendues manquent en partie.", "Some expected data is missing.")
        elif prev and prev["incomplete"]:
            reading = tr("Relevé incomplet la veille.", "The previous day’s record was incomplete.")
        elif prev:
            reading = (tr("La veille", "Previous day")+f" · {prev['observations']} observations, "
                       +str(prev['measurements'])+tr(" mesures.", " measurements."))
        refs = "["+tr("Vérifier la source", "Check the source")+"]("+r["source"]+")"
        if prev:
            refs += " · ["+tr("Veille", "Previous day")+"]("+prev["source"]+")"
        lines.extend(["## "+item[1+en], "", "- "+item[3+en],
                      f"- {o} observations · {m} "+tr("mesures", "measurements")+f" ({r['timezone']})",
                      f"- **{scope}.** {reading}",
                      "- "+refs, ""])
    if doc["no_archive"]:
        lines.extend([tr("**Sans archive à cette date dans le périmètre suivi**", "**No archive for this date in the tracked set**"),
                      ", ".join(SOURCES[k][1+en] for k in doc["no_archive"])+".",
                      tr("Cela ne permet pas de déduire une panne ou une absence de collecte.",
                         "This does not establish an outage or a lack of collection."), ""])
    return "\n".join(lines)+"\n"+tr("[Données du bulletin]", "[Bulletin data]")+"(bulletin.json)\n"


def index(root):
    entries = []
    for path in sorted(root.glob("daily/*/*/*/bulletin.json"), reverse=True):
        obj = json.loads(path.read_bytes())
        day = date.fromisoformat(obj["day"]).isoformat()
        rel = f"daily/{day[:4]}/{day[5:7]}/{day}"
        require(path.parent == root/rel, "Unexpected path")
        entries.append(dict(day=day, archive_commit=obj["archive_commit"],
                            fr=rel+"/README.md", en=rel+"/EN.md", data=rel+"/bulletin.json"))
    with TemporaryDirectory(dir=root) as tmp:
        path = Path(tmp)/"index.json"
        path.write_bytes((json.dumps(dict(version=1, issues=entries), indent=2)+"\n").encode())
        path.replace(root/"index.json")


def write(doc, root):
    day = doc["day"]
    folder = root/"daily"/day[:4]/day[5:7]/day
    files = {"README.md":render(doc, False), "EN.md":render(doc, True),
             "bulletin.json":json.dumps(doc, ensure_ascii=False, indent=2)+"\n"}
    if folder.exists():
        for name, body in files.items():
            require((folder/name).read_text("utf8") == body, "Existing issue differs. Review a correction in a PR.")
        return
    folder.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=folder.parent) as tmp:
        stage = Path(tmp)/"issue"
        stage.mkdir()
        for name, body in files.items():
            (stage/name).write_bytes(body.encode())
        stage.rename(folder)


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("day")
    cli.add_argument("archive_commit")
    cli.add_argument("--out", type=Path, required=True)
    args = cli.parse_args()
    write(collect(args.day, args.archive_commit), args.out)
    index(args.out)
