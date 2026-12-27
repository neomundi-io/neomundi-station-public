# Bulletins de l’Observatoire NeoMundi

[Station](https://station.neomundi.org/) · [Index des numéros publiés](index.json) · [Règles éditoriales](REGLES.md)

Une question par campagne, les chiffres de la journée, ce qu’on peut en dire et le lien vers la preuve. Les relevés d’origine restent dans les [archives publiques](https://github.com/neomundi-io/neomundi-station-public/tree/archives-publiques-quotidiennes/campagnes).

**Publication automatique, relecture a posteriori.** Le générateur prépare les relevés bilingues. L’index reste vide jusqu’au premier numéro publié. La mise en ligne, les découvertes de l’analyste et la diffusion vers Station et Discord relèvent du raccordement du service OVH.

## Préparer une journée

Python 3.11 ou plus récent, Git et une copie du dépôt public avec son historique. Depuis la racine, choisir la date civile close et la révision des archives indiquée par l’analyste dans `provenance.commit_archives`. Exemple de reproduction dans un dossier de travail vide :

```sh
git fetch origin refs/heads/archives-publiques-quotidiennes:refs/remotes/origin/archives-publiques-quotidiennes
python -B bulletins/test_daily.py
python -B bulletins/daily.py 2026-12-26 fea1a5b378bd559668fd19f47f2c5c0a3a9b83b2 --out ../apercu
```

Le programme lit la révision indiquée, contrôle les compteurs et, pour les relevés individuels, vérifie les empreintes des fichiers et l’unicité des identifiants. Il n’atteste ni la validité des réponses ni l’authenticité des signatures. Une date close peut encore avoir des archives incomplètes.

## Contrat de publication v1

- Une journée possède un chemin stable `daily/AAAA/MM/AAAA-MM-JJ/`. Les fichiers `README.md`, `EN.md` et `bulletin.json` sont produits ensemble. La date de publication du rapport privé peut différer du jour observé.
- Le JSON porte `version`, `day`, `archive_commit`, `campaigns` et `no_archive`. Chaque campagne conserve son fuseau, ses deux compteurs, le drapeau d’incomplétude, le nombre éventuel de séries attendues sans observation, l’URL source et le SHA-256 du fichier. `previous` contient le relevé précédent ou null.
- L’index est reconstruit dans la destination, par date décroissante. Pour préparer une publication, utiliser une branche dédiée à jour du dépôt public et `--out bulletins`. Ne jamais remplacer l’index public par celui d’un aperçu isolé.
- Une seconde exécution identique ne crée aucun doublon. Une modification d’un numéro existant provoque un arrêt. Reproduire la nouvelle version à part, documenter la correction dans une PR avec la date, le motif et les deux révisions. Conserver l’historique Git.
- Le service ne doit pousser que les fichiers du numéro et son index. Contrôler automatiquement le diff, les sources et les liens. Respecter les protections du dépôt. Après publication, relire la version distante avant de notifier Discord. Aucune validation humaine préalable du contenu quotidien. Aucune écriture sur la branche des archives. Un seul processus de publication à la fois.

## Périmètre

La liste explicite dans [daily.py](daily.py) couvre les archives quotidiennes des services publics, de France Travail, du support informatique, d’Octopus et du baromètre métier. Les autres campagnes nécessitent une source publique vérifiée et un adaptateur testé avant inclusion. Aucune extrapolation à l’ensemble de Station.

**English.** The daily reader builds French and English summaries from pinned public records only. Dates refer to the source day, in the time zone shown for each campaign. Missing records are not zeros. Eligible findings are published automatically after technical checks. Editorial review follows publication.
