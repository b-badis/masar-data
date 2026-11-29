# Masar · données hors ligne

Packs de lieux utilisés par l'application [Masar](https://github.com/b-badis/Masar) (Réglages → Données hors ligne) :
parkings, stations, grandes surfaces, boulangeries, pharmacies, hôpitaux, mosquées, bornes de recharge,
radars (servant uniquement à construire des zones radar, jamais affichés) et zones de stationnement payant.

- Fabriqués chaque lundi par GitHub Actions ([`data-packs.yml`](.github/workflows/data-packs.yml)) à partir des
  extraits OpenStreetMap de [Geofabrik](https://download.geofabrik.de/), avec [`tools/build_pack.py`](tools/build_pack.py).
- Publiés dans la release [`data`](../../releases/tag/data) : `packs.json` (catalogue) et `pack-<région>.json.gz`.
- Tarifs du stationnement en rue : [`tools/parking_tariffs.json`](tools/parking_tariffs.json), indicatifs.

Données © contributeurs OpenStreetMap, sous licence [ODbL](https://opendatacommons.org/licenses/odbl/).
Ce dépôt est public pour que l'application puisse télécharger les packs sans compte.
