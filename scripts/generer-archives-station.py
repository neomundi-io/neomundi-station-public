import json
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
import sys

preuve = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
age = datetime.now(UTC) - datetime.fromisoformat(preuve["genere_le"])
if not -timedelta(minutes=5) <= age <= timedelta(days=1):
    raise ValueError("Le relevé Station est périmé")
source = preuve["campagnes"]
racine = Path(sys.argv[2]) / "campagnes"
titres = {
    "barometre-metier-v1": "Baromètre métier",
    "octopus-obs-1": "Octopus",
    "support-inc-042-v1": "Support informatique — INC-042",
}
fenetres = {
    "barometre-metier-v1": (date(2026, 11, 18), date(2026, 12, 14)),
    "octopus-obs-1": (date(2026, 11, 24), date(2027, 5, 24)),
    "support-inc-042-v1": (date(2026, 12, 22), date(2027, 3, 21)),
}
series_attendues = {
    "octopus-obs-1": {"anthropic", "google", "mistral", "openai"},
    "support-inc-042-v1": {"anthropic", "mistral", "openai", "ovhcloud"},
}
jours_semaine = ("lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche")

def ecrire_json(chemin, data):
    chemin.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

index = ["# Archives quotidiennes des campagnes Station", ""]
for campagne, jours in source.items():
    if campagne not in titres or not jours:
        continue
    dossier = racine / campagne
    dossier.mkdir(parents=True, exist_ok=True)
    index.append(f"- [{titres[campagne]}]({campagne}/)")
    entete = ["# " + titres[campagne], "", "Journées en UTC. Les chiffres proviennent des manifestes d’archives.", "",
              "| Jour | Observations archivées | Mesures archivées | État |", "| --- | ---: | ---: | --- |"]
    debut, fin = fenetres[campagne]
    dernier_jour_clos = datetime.fromisoformat(preuve["genere_le"]).date() - timedelta(days=1)
    jour = min(fin, dernier_jour_clos)
    while jour >= debut:
        iso = jour.isoformat()
        numero = (jour - debut).days + 1
        libelle = f"Jour {numero} — {jours_semaine[jour.weekday()]} {jour:%d/%m/%Y}"
        series = jours.get(iso)
        if series is None:
            entete.append(f"| {libelle} | — | — | Archive indisponible |")
        else:
            journal = dossier / iso
            journal.mkdir(exist_ok=True)
            totaux = {champ: sum(compteurs[champ] for compteurs in series.values()) for champ in ("observations", "mesures")}
            series_absentes = sorted(series_attendues.get(campagne, set()) - series.keys())
            incomplet = bool(series_absentes) or any(
                data["attendues"] is not None and data["mesures"] < data["attendues"]
                for data in series.values()
            )
            etat = "Incomplet" if incomplet else "Archivé"
            ecrire_json(journal / "manifeste.json", {
                "campagne": campagne, "journee": iso, "jour_de_campagne": numero, "fuseau": "UTC", "etat": etat,
                "series_absentes": series_absentes,
                "totaux": totaux, "series": series,
            })
            lignes = [f"# {titres[campagne]} — {libelle}", "", f"État : **{etat}**.",
                      "", "| Série | Attendues | Observations | Mesures |", "| --- | ---: | ---: | ---: |"]
            for nom, stats in sorted(series.items()):
                attendues = stats["attendues"] if stats["attendues"] is not None else "—"
                lignes.append(f"| {nom} | {attendues} | {stats['observations']} | {stats['mesures']} |")
            lignes += ["", "[Manifeste JSON](manifeste.json)", ""]
            (journal / "README.md").write_text("\n".join(lignes), encoding="utf-8")
            entete.append(f"| [{libelle}]({iso}/) | {totaux['observations']} | {totaux['mesures']} | {etat} |")
        jour -= timedelta(days=1)
    (dossier / "README.md").write_text("\n".join(entete) + "\n", encoding="utf-8")
index += ["", "Chaque dossier daté détaille les observations et mesures archivées par série. Les fichiers contiennent uniquement des compteurs. Une archive indisponible ne permet pas de conclure à l’absence de collecte.", ""]
if (racine / "ia-services-publics-v1" / "README.md").is_file():
    index.append("- [IA et services publics — La même question, la même réponse ?](ia-services-publics-v1/)")

if (racine / "france-travail-cumul-v1" / "README.md").is_file():
    index.append("- [France Travail — Stabilité des réponses sur le cumul emploi-chômage](france-travail-cumul-v1/)")

(racine / "README.md").write_text("\n".join(index), encoding="utf-8")
