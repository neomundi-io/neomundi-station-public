# Mesures SpecBridge du 26 décembre 2026

Sur 216 tentatives, 215 réponses ont été conservées. Les 71 réponses du premier créneau ont été mesurées directement. Une tentative n’a produit aucune réponse. Elle reste en échec. Deux tentatives rattachées à 15 h 30 ont démarré en avance (15 h 04 et 15 h 05 UTC).

À 18 h 30 et 21 h 30 UTC, les 144 réponses ont été reçues. Le service de mesure refusait leur contexte de 10 775 à 10 820 caractères pour une limite de 10 000. Les 144 mesures ont été réalisées après coup sur les réponses originales, sans nouvelle consultation de SpecBridge ni nouvelle génération. Les refus initiaux sont conservés.

Sur les 215 mesures, 212 comportent cinq signaux. Trois ne contiennent que la cohérence et le risque sémantique. Pour ces trois réponses, le contrôle des hallucinations a reçu un résultat mal formé de son évaluateur. Ces valeurs manquantes ne doivent pas être interprétées comme une absence d’hallucination.

## Ce qui a changé

Le contrat, les entrées envoyées au modèle, les sources et les réponses originales sont inchangés. Le runner Station (révision 0c2dfc0fccd26cebe35c7258c2c44bd90bbd3714) contrôle l’empreinte du texte original avant mesure. Au-delà de la limite, il enlève uniquement les espaces, tabulations et retours à la ligne hors des chaînes dans les objets et tableaux JSON des blocs de texte MCP. Il vérifie l’égalité des données décodées et refuse tout dépassement résiduel. Aucune troncature. Le contexte transmis à la mesure comptait alors 8 437 à 8 482 caractères.

Les empreintes et longueurs avant et après traitement sont conservées dans le registre privé. Le relevé publie l’empreinte de ce justificatif. Le moteur a déclaré la version 3.8.0. Une mesure enregistrée ne signifie pas que chaque signal est disponible. Une valeur nulle dans le JSON (null) indique une donnée indisponible.

**Pour comparer les scores**, séparer les formats de mesure (original et mcp-json-whitespace-v1). La mise en forme peut influencer la mesure. La date de mesure peut différer de celle de l’observation. Le champ reason distingue initiale et A_rejeu indépendamment du format. Une mesure compacte peut donc être initiale. Chaque observation compte une seule fois.

## Recompter les résultats publics

Avec Python 3, depuis ce répertoire, télécharger le [relevé actualisé](https://station.neomundi.org/specbridge/resultats.json) puis lancer le contrôle.

```sh
curl -fsS https://station.neomundi.org/specbridge/resultats.json -o resultats.json
python3 verifier_releve.py resultats.json
```

Le contrôle recalcule les totaux et vérifie la présence des références de preuve. Il ne valide pas les signatures ni le contenu privé. Pour vérifier le registre original avec une autorisation, suivre le [mode opératoire](README.md). Les données commerciales et les textes qui les reprennent ne sont pas redistribués.
