# Masar · données hors ligne

Packs de lieux (France métropolitaine entière, région par région, et Tunisie) utilisés par l'application [Masar](https://github.com/b-badis/Masar) (Réglages → Données hors ligne) :
parkings, stations, grandes surfaces, boulangeries, pharmacies, hôpitaux, mosquées, bornes de recharge,
points servant à construire des zones de danger (jamais affichés) et zones de stationnement payant.

- Fabriqués chaque lundi par GitHub Actions ([`data-packs.yml`](.github/workflows/data-packs.yml)) à partir des
  extraits OpenStreetMap de [Geofabrik](https://download.geofabrik.de/), avec [`tools/build_pack.py`](tools/build_pack.py).
- Publiés dans la release [`data`](../../releases/tag/data) : `packs.json` (catalogue) et `pack-<région>.json.gz`.
- Tarifs du stationnement en rue : [`tools/parking_tariffs.json`](tools/parking_tariffs.json), indicatifs.

Données © contributeurs OpenStreetMap, sous licence [ODbL](https://opendatacommons.org/licenses/odbl/).
- Tarifs des parkings : Base nationale des lieux de stationnement (transport.data.gouv.fr) et parkings de la
  Ville de Paris (opendata.paris.fr), rattachés aux parkings OpenStreetMap ([`tools/enrich_parkings.py`](tools/enrich_parkings.py)).

- Fond de carte hors ligne : extraits Protomaps (PMTiles, jusqu'au zoom 14) pour les 13 régions de France
  métropolitaine et la Tunisie, avec polices Noto et icônes,
  publiés chaque mois dans la release [`basemap`](../../releases/tag/basemap) ([`basemap.yml`](.github/workflows/basemap.yml)).

Ce dépôt est public pour que l'application puisse télécharger les packs sans compte.

## Licences
- **Données** : voir [DATA-LICENSE.md](DATA-LICENSE.md). Les packs et cartes dérivés d'OpenStreetMap sont sous
  **ODbL 1.0** (© contributeurs OpenStreetMap) ; ils doivent rester sous ODbL et citer OpenStreetMap en cas de réutilisation.
- **Scripts** (`tools/`, `.github/`) : [GPL-3.0](LICENSE).
