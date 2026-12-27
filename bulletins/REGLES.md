# Règles de rédaction et de conservation

## Le bulletin quotidien

La date du titre est le jour étudié. Pour chaque campagne suivie, répondre en quatre lignes, sans langage commercial, dans les deux langues.

1. Quelle question concrète cherche-t-on à éclairer ?
2. Combien d’observations et de mesures ont été archivées, dans quel fuseau ?
3. Qu’est-ce qui a changé depuis la veille ? Si la comparaison est fragile, indiquer pourquoi. Une variation de volume ne démontre aucune dérive.
4. Où vérifier le relevé, sa date et la version exacte utilisée ?

Si la source manque, écrire « sans archive disponible ». Une campagne terminée, une journée vide et une panne sont trois situations distinctes. Ne jamais additionner des fenêtres, séries ou échantillons qui pourraient se recouvrir. Ne pas compter les campagnes à partir du nombre de dossiers.

## Un encadré facultatif par découverte

Une journée sans découverte mérite son bulletin. Le générateur v1 ne publie aucune interprétation automatiquement. Une découverte est une pièce éditoriale distincte relue avant publication, liée au numéro par son identifiant et conservée sous `discoveries/AAAA/identifiant/` avec ses versions FR et EN.

**Gabarit**

- **Question** — Que voulait-on savoir ?
- **Constat** — Quel indicateur a changé, dans quel sens, sur combien de cas et sur quelle période ?
- **Utilité** — Quelle décision ou quelle vérification ce signal justifie-t-il ?
- **Limite** — Quelle autre explication reste possible ? Quelles données manquent ?
- **Vérification** — Lien vers les sources publiques, le protocole et le calcul reproductible, avec versions.
- **Suivi** — Identifiant permanent, statut, date, observation précédente et condition de réexamen.

Un score de cohérence ne mesure pas à lui seul la vérité d’une réponse. Si modèle et hébergeur varient ensemble, décrire les services observés sans attribuer l’écart à l’un des deux facteurs. Documenter les tailles d’effet, incertitudes, dépendances entre répétitions et corrections des comparaisons multiples dans la note technique.

## Comment faire évoluer une découverte

| Statut | Condition à documenter |
| --- | --- |
| Signal émergent | Constat traçable, méthode explicitée, limites et plan de vérification. |
| Observation consolidée | Critères du protocole satisfaits sur des observations supplémentaires comparables. |
| Résultat reproduit | Nouvelle exécution documentée sur un autre échantillon ou environnement. Dire qui l’a réalisée et préciser son indépendance. |
| Hypothèse non confirmée | Critère annoncé non atteint après vérification. Conserver le signal initial et le résultat contradictoire. |

Aucun passage automatique d’un statut à l’autre par simple ancienneté. Les conclusions sensibles et les mentions de tiers nécessitent une relecture humaine.

## Mémoire transversale

- `weekly/AAAA/AAAA-Wnn/` — semaine ISO close, faits saillants, contradictions et questions à retester.
- `monthly/AAAA/AAAA-MM/` — périodes comparables, ruptures de protocole et évolutions sur la durée.
- Chaque synthèse renvoie aux bulletins datés et aux fiches de découverte. Ne pas recopier les données brutes. Distinguer une répétition du même échantillon d’une réplication.
- Les documents privés, rapports internes, textes des visiteurs, secrets, identifiants individuels et données sous restriction restent hors du dépôt public. L’accès à une donnée n’autorise pas sa redistribution.
- Git conserve les versions. Prévoir un miroir indépendant et tester sa restauration avant de qualifier le dispositif de sauvegarde pérenne. Ne publier sur une archive externe qu’après vérification des droits.
