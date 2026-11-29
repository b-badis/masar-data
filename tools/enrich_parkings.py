#!/usr/bin/env python3
"""Ajoute les tarifs officiels des parkings à un pack (Masar).

Sources (Licence Ouverte / ODbL) :
  - Base nationale des lieux de stationnement (BNLS, transport.data.gouv.fr), CSV séparé par « ; » ;
  - Ville de Paris, « stationnement-en-ouvrage » (opendata.paris.fr), export JSON, plus récent pour Paris.

Chaque parking officiel est rattaché au parking OpenStreetMap le plus proche (80 m au plus) ; sinon il est
ajouté au pack. Étiquettes ajoutées : price:1h, price:2h, price:24h (euros), fee, capacity, maxheight, website.

Usage : enrich_parkings.py <pack.json.gz> [bnls.csv] [paris.json]
"""
import csv
import gzip
import json
import math
import sys

MATCH_METERS = 80.0
CELL = 0.001  # ~110 m


def number(value):
    if value is None:
        return None
    text = str(value).strip().replace(",", ".").replace("€", "")
    if text in ("", "None", "null"):
        return None
    try:
        result = float(text)
    except ValueError:
        return None
    return result if 0 <= result < 1000 else None


def price(value):
    result = number(value)
    return None if result is None else f"{result:.2f}"


def official(row, lat_key, lon_key):
    lat, lon = number(row.get(lat_key)), number(row.get(lon_key))
    if lat is None or lon is None or not (-90 < lat < 90 and -180 < lon < 180):
        return None
    # Réservés aux abonnés : inutiles pour un visiteur.
    if str(row.get("type_usagers", "")).strip().lower() in ("abonnés", "abonnes"):
        return None
    tags = {}
    for hours in ("1h", "2h", "24h"):
        value = price(row.get(f"tarif_{hours}"))
        if value is not None:
            tags[f"price:{hours}"] = value
    free = str(row.get("gratuit", "")).strip().lower()
    if free in ("1", "true", "oui"):
        tags["fee"] = "no"
    elif free in ("0", "false", "non") and tags:
        tags["fee"] = "yes"
    places = number(row.get("nb_places"))
    if places:
        tags["capacity"] = str(int(places))
    height = number(row.get("hauteur_max"))
    if height and height > 100:  # centimètres
        tags["maxheight"] = f"{height / 100:.2f}"
    url = str(row.get("url") or "").strip()
    if url.startswith("http"):
        tags["website"] = url
    name = str(row.get("nom") or "").strip()
    if not tags:
        return None
    return lat, lon, name, tags


def distance(lat1, lon1, lat2, lon2):
    k = 111_320.0
    dx = (lon2 - lon1) * k * math.cos(math.radians(lat1))
    dy = (lat2 - lat1) * k
    return math.hypot(dx, dy)


def open_text(path, encoding):
    """Ouvre un fichier texte, compressé (gzip) ou non : certains serveurs renvoient le fichier compressé."""
    with open(path, "rb") as f:
        magic = f.read(2)
    if magic == b"\x1f\x8b":
        return gzip.open(path, "rt", encoding=encoding)
    return open(path, encoding=encoding)


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    path = sys.argv[1]
    pack = json.load(gzip.open(path, "rt", encoding="utf-8"))
    south, west, north, east = pack["bbox"]
    records = []
    if len(sys.argv) > 2:
        with open_text(sys.argv[2], "utf-8-sig") as f:
            records += [r for r in (official(row, "Ylat", "Xlong") for row in csv.DictReader(f, delimiter=";")) if r]
    paris = []
    if len(sys.argv) > 3:
        with open_text(sys.argv[3], "utf-8") as f:
            paris = [r for r in (official(row, "ylat", "xlong") for row in json.load(f)) if r]
    # Paris d'abord (plus récent) ; la base nationale complète.
    records = paris + records
    records = [r for r in records if south <= r[0] <= north and west <= r[1] <= east]

    grid = {}
    for index, poi in enumerate(pack["pois"]):
        if poi[0] == "PARKING":
            grid.setdefault((int(poi[1] // CELL), int(poi[2] // CELL)), []).append(index)

    matched = added = 0
    done = set()
    for lat, lon, name, tags in records:
        cell = (int(lat // CELL), int(lon // CELL))
        candidates = [i for dx in (-1, 0, 1) for dy in (-1, 0, 1) for i in grid.get((cell[0] + dx, cell[1] + dy), [])]
        best = min(candidates, key=lambda i: distance(lat, lon, pack["pois"][i][1], pack["pois"][i][2]), default=None)
        if best is not None and distance(lat, lon, pack["pois"][best][1], pack["pois"][best][2]) <= MATCH_METERS:
            if best in done:
                continue
            poi = pack["pois"][best]
            if len(poi) < 5:
                poi.extend([""] * (4 - len(poi)) + [{}])
            for key, value in tags.items():
                if key.startswith("price:") or key not in poi[4]:
                    poi[4][key] = value
            if not poi[3] and name:
                poi[3] = name
                poi[4].setdefault("name", name)
            done.add(best)
            matched += 1
        else:
            pack["pois"].append(["PARKING", round(lat, 5), round(lon, 5), name, dict(tags, name=name) if name else tags])
            added += 1
    with gzip.open(path, "wt", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, separators=(",", ":"))
    print(f"tarifs officiels : {len(records)} parkings, {matched} rattachés à OSM, {added} ajoutés")


if __name__ == "__main__":
    main()
