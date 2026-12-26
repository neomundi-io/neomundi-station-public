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
    docs=[f"# {TITRE}","",
        "Questions fondées sur des situations fictives, réponses intégrales et références. Les signatures des contrats RGC et les empreintes des réponses sont contrôlées avant publication. Journées en heure de Paris.","",
        "OpenGateLLM auto-hébergé et Mistral direct. Les deux configurations peuvent servir des versions différentes. Albert API est hors périmètre.","",
        "[Protocole](protocole.json) · [Clés publiques RGC](https://api.neomundi.io/v1/rgc/jwks)",""]
    for f in sorted(dossier.glob("*/releve.json"),reverse=True):
        jour=f.parent.name
        n=json.loads(f.read_bytes())["totaux"]
        docs.append(f"- [Jour {(date.fromisoformat(jour)-DEBUT).days+1} — {jour}]({jour}/) · {n['mesures']} mesures · {n['contrats']} contrats")
    (dossier/"README.md").write_text("\n".join(docs)+"\n",encoding="utf-8")
    index_path=racine/"README.md"
    texte=index_path.read_text(encoding="utf-8")
    lien=f"- [{TITRE}]({CAMPAGNE}/)\n"
    if lien not in texte:
        index_path.write_text(texte.rstrip()+"\n\n"+lien,encoding="utf-8")

if __name__=="__main__":
    main()
