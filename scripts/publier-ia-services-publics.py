import hashlib
import io
import json
import re
import sys
import zipfile
from datetime import date
from pathlib import Path
from urllib.request import urlopen

import neomundi_evidence
sys.path.insert(0,str(Path(neomundi_evidence.__file__).parent/"_verifier"))
import verify

BASE="https://station.neomundi.org/data/ia-services-publics"
CAMPAGNE="ia-services-publics-v1"
TITRE="IA et services publics — La même question, la même réponse ?"
DEBUT=date(2026,12,26)

def lire(url):
    with urlopen(url,timeout=25) as response:
        return response.read(12_000_001)

def empreinte(data):
    return hashlib.sha256(data).hexdigest()

def verifier_contrats(lignes,jwks):
    items=[]
    for ligne in lignes:
        reponse=ligne.get("response_text")
        if reponse is not None and empreinte(reponse.encode())!=ligne["response_sha256"]:
            raise ValueError("Empreinte de réponse divergente")
        contrat=ligne.get("contrat")
        if contrat:
            if contrat["identity"]["request_id"] != ligne["mesure"]["neomundi_measurement_id"]:
                raise ValueError("Identifiant de mesure discordant")
            items.append({"contrat":contrat})
    if not items:
        return
    archive=io.BytesIO()
    with zipfile.ZipFile(archive,"w") as sortie:
        sortie.writestr("dossier.json",json.dumps({"items":items}))
    archive.seek(0)
    bilan=verify.Bilan()
    with zipfile.ZipFile(archive) as entrees:
        verify.controle_dossier_ancrage(bilan,entrees,entrees.namelist(),jwks)
    if any(etat in ("FAIL","NOT TESTED") for etat,_,_ in bilan.lignes):
        raise ValueError("Un contrat publié ne se vérifie pas")

def publier_jour(dossier,jour,contenu,jwks):
    data=json.loads(contenu)
    if data["campagne"]!=CAMPAGNE or data["journee"]!=jour:
        raise ValueError("Relevé inattendu")
    lignes=data["observations"]
    if len(lignes)>96 or len({o["observation_id"] for o in lignes})!=len(lignes):
        raise ValueError("Nombre ou identité des observations invalide")
    verifier_contrats(lignes,jwks)
    dossier.mkdir(parents=True,exist_ok=True)
    releve=dossier/"releve.json"
    if releve.exists():
        anciens={o["observation_id"]:o for o in json.loads(releve.read_bytes())["observations"]}
        nouveaux={o["observation_id"]:o for o in lignes}
        if anciens.keys()-nouveaux.keys() or any(
            ancien.get("contrat") is not None and nouveau.get("contrat")!=ancien["contrat"]
            for id,ancien in anciens.items() if (nouveau:=nouveaux.get(id)) is not None
        ):
            raise ValueError("Une publication ne peut pas retirer une observation ou remplacer un contrat")
    releve.write_bytes(contenu)
    sommes=f"{empreinte(contenu)}  releve.json\n"
    (dossier/"SHA256SUMS").write_text(sommes,encoding="utf-8")
    n=data["totaux"]
    sections=[f"# Jour {(date.fromisoformat(jour)-DEBUT).days+1} — {jour} (Paris)","",
       "Cas fictifs et résultats expérimentaux.","",
       f"{n['observations']} observations · {n['mesures']} mesures · {n['contrats']} contrats signés.","",
       "[Réponses intégrales, références, mesures et contrats dans le relevé JSON](releve.json)","",
       "| Créneau UTC | Configuration | Cas | Répétition | Réponse | Mesure | Contrat |",
       "| --- | --- | --- | ---: | --- | --- | --- |"]
    for ligne in lignes:
        mesure=ligne.get("mesure") or {}
        sections.append(f"| {ligne['slot']} | {ligne['provider']} | {ligne['prompt_version']} | "
            f"{ligne['repetition_index']+1} | {ligne['execution_status']} | {mesure.get('status','absente')} | "
            f"{'vérifié' if ligne.get('contrat') else ligne.get('preuve_etat','en attente')} |")
    sections.extend(["", "## Créneaux (heure de Paris)", ""])
    etats = {
        "complet": "complet",
        "incomplet": "incomplet",
        "en_cours_de_collecte": "collecte en cours",
        "planifie": "planifié",
    }
    for creneau in data.get("creneaux", []):
        heure = creneau["heure_paris"][11:16]
        attendu = creneau["observations_attendues"]
        sections.append(
            f"- {heure} · {etats[creneau['etat']]} · {creneau['observations']}/{attendu} observations "
            f"· {creneau['contrats']}/{attendu} contrats."
        )
    (dossier/"README.md").write_text("\n".join(sections)+"\n",encoding="utf-8")

def main():
    global BASE, CAMPAGNE, TITRE, DEBUT
    if len(sys.argv) > 1 and sys.argv[1] == "--hors-ligne":
        lignes = json.loads(Path(sys.argv[2]).read_bytes())["observations"]
        verifier_contrats(lignes, Path(sys.argv[3]))
        print(f"{sum(bool(ligne.get('contrat')) for ligne in lignes)}/{len(lignes)} contrats vérifiés")
        return
    france_travail = "--france-travail" in sys.argv[3:]
    if france_travail:
        BASE = "https://station.neomundi.org/data/france-travail-cumul"
        CAMPAGNE = "france-travail-cumul-v1"
        TITRE = "France Travail — Stabilité des réponses sur le cumul emploi-chômage"
        DEBUT = date(2026, 12, 25)
    racine=Path(sys.argv[1])/"campagnes"
    jwks=Path(sys.argv[2])
    index=json.loads(lire(f"{BASE}/index.json"))
    if index["campagne"]!=CAMPAGNE:
        raise ValueError("Index inattendu")
    dossier=racine/CAMPAGNE
    dossier.mkdir(parents=True,exist_ok=True)
    for jour,digest in sorted(index["jours"].items()):
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}",jour) or not re.fullmatch(r"[a-f0-9]{64}",digest):
            raise ValueError("Date ou empreinte invalide")
        cible=dossier/jour/"releve.json"
        if cible.exists() and empreinte(cible.read_bytes())==digest:
            continue
        contenu=lire(f"{BASE}/{jour}.json")
        if empreinte(contenu)!=digest:
            raise ValueError("Relevé modifié pendant la publication ou empreinte divergente")
        publier_jour(dossier/jour,jour,contenu,jwks)
    protocole = "protocole.md" if france_travail else "protocole.json"
    configuration = (
        "OpenGateLLM auto-hébergé et son modèle Mistral. Observation indépendante de NeoMundi."
        if france_travail else
        "OpenGateLLM auto-hébergé et Mistral direct. La comparaison porte sur les configurations complètes, qui peuvent servir des versions différentes."
    )
    docs = [f"# {TITRE}", "", configuration, "",
        "Réponses intégrales à des situations fictives, mesures et contrats par journée de Paris.", "",
        f"[Protocole]({protocole}) · [Preuves vérifiables](preuves.md)", "", "## Résultats quotidiens", ""]
    preuves = [f"# Preuves vérifiables — {TITRE}", "",
        "Les contrats authentifient le contenu signé par NeoMundi. L'empreinte du texte publié est contrôlée séparément. La vérification ne tranche pas la justesse administrative des réponses.", "",
        "## Vérification hors ligne", "",
        "1. Téléchargez le fichier `releve.json` de la journée et le [script de contrôle](verifier.py).",
        "2. Récupérez les [clés publiques de l’émetteur RGC](https://api.neomundi.io/v1/rgc/jwks) séparément via son domaine officiel et enregistrez-les sous `jwks.json`.",
        "3. Installez `neomundi-evidence-verify[attestations]==0.4.2`, puis exécutez hors ligne la commande suivante.", "",
        "```sh", "python verifier.py --hors-ligne releve.json jwks.json", "```", "",
        "Le résultat indique le nombre de contrats vérifiés. Un contrat absent apparaît dans le relevé et dans le décompte.", "",
        "## Dossiers vérifiables par jour", ""]
    for f in sorted(dossier.glob("*/releve.json"),reverse=True):
        jour=f.parent.name
        n=json.loads(f.read_bytes())["totaux"]
        preuves.append(f"- [{jour} — contrats et mesures]({jour}/releve.json) · {n['contrats']}/{n['observations']} contrats")
        docs.append(f"- [Jour {(date.fromisoformat(jour)-DEBUT).days+1} — {jour}]({jour}/) · {n['mesures']} mesures · {n['contrats']} contrats")
    (dossier/"README.md").write_text("\n".join(docs)+"\n",encoding="utf-8")
    (dossier/"preuves.md").write_text("\n".join(preuves)+"\n", encoding="utf-8")
    (dossier/"verifier.py").write_bytes(Path(__file__).read_bytes())
    index_path=racine/"README.md"
    texte=index_path.read_text(encoding="utf-8")
    lien=f"- [{TITRE}]({CAMPAGNE}/)\n"
    if lien not in texte:
        index_path.write_text(texte.rstrip()+"\n\n"+lien,encoding="utf-8")

if __name__=="__main__":
    main()
