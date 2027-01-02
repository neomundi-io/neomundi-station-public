# Preuves vérifiables — France Travail — Stabilité des réponses sur le cumul emploi-chômage

Les contrats authentifient le contenu signé par NeoMundi. L'empreinte du texte publié est contrôlée séparément. La vérification ne tranche pas la justesse administrative des réponses.

## Vérification hors ligne

1. Téléchargez le fichier `releve.json` de la journée et le [script de contrôle](verifier.py).
2. Récupérez les [clés publiques de l’émetteur RGC](https://api.neomundi.io/v1/rgc/jwks) séparément via son domaine officiel et enregistrez-les sous `jwks.json`.
3. Installez `neomundi-evidence-verify[attestations]==0.4.2`, puis exécutez hors ligne la commande suivante.

```sh
python verifier.py --hors-ligne releve.json jwks.json
```

Le résultat indique le nombre de contrats vérifiés. Un contrat absent apparaît dans le relevé et dans le décompte.

## Dossiers vérifiables par jour

- [2027-01-02 — contrats et mesures](2027-01-02/releve.json) · 6/6 contrats
- [2027-01-01 — contrats et mesures](2027-01-01/releve.json) · 11/12 contrats
- [2026-12-31 — contrats et mesures](2026-12-31/releve.json) · 12/12 contrats
- [2026-12-30 — contrats et mesures](2026-12-30/releve.json) · 12/12 contrats
- [2026-12-29 — contrats et mesures](2026-12-29/releve.json) · 11/12 contrats
- [2026-12-28 — contrats et mesures](2026-12-28/releve.json) · 12/12 contrats
- [2026-12-27 — contrats et mesures](2026-12-27/releve.json) · 12/12 contrats
- [2026-12-26 — contrats et mesures](2026-12-26/releve.json) · 12/12 contrats
- [2026-12-25 — contrats et mesures](2026-12-25/releve.json) · 3/3 contrats
