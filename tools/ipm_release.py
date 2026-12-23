#!/usr/bin/env python3
"""Build a frozen release of every centre-pivot way in Iraq from one Overpass export.

Usage:
    python3 tools/ipm_release.py EXPORT.json OUT_DIR [BOUNDARIES.geojson] [--stem NAME]

--stem NAME gives the files a fixed name (e.g. iraq_pivots) instead of one with the
snapshot time, so that links such as releases/latest/download/iraq_pivots.fgb never change.

EXPORT.json is the output of the query in releases/README.md: for each governorate an
`area` element with its tags, then the IDs of the pivot ways inside it, then every
pivot way in Iraq with `out meta geom`. Ways that sit in no governorate area are kept
with governorate "unassigned". A way that touches two governorate areas goes to the one
whose polygon in BOUNDARIES.geojson (field `name`, e.g. "Anbar") holds its centroid; without
that file, to the first area listed. Every governorate it touches is kept in `governorates_all`.

Writes to OUT_DIR:
    iraq_pivots_<stamp>.gpkg            polygons, EPSG:4326, layer "pivots"
    iraq_pivots_<stamp>.geojson         the same polygons
    iraq_pivots_<stamp>.fgb             the same polygons as FlatGeobuf (cloud-native, spatial index)
    iraq_pivots_<stamp>.parquet         the same polygons as GeoParquet
    iraq_pivots_<stamp>.csv             one row per way, centroid instead of geometry
    iraq_pivots_<stamp>_governorates.csv  count and area by governorate
    iraq_pivots_<stamp>_overpass.json.zip the export as downloaded (node IDs, for restores)
    manifest.json                       snapshot time, counts, totals
    assets_sha256.txt                   SHA-256 of the files above
"""
import csv, hashlib, json, math, os, sys, zipfile
from collections import OrderedDict, defaultdict

import geopandas as gpd
from pyproj import Geod
from shapely.geometry import Polygon

GEOD = Geod(ellps="WGS84")
DONUM_M2 = 2500.0


def read_export(path):
    d = json.load(open(path))
    base = d.get("osm3s", {}).get("timestamp_osm_base")
    gov_of, gov_tags, ways = defaultdict(list), {}, OrderedDict()
    cur = None
    for e in d["elements"]:
        if e["type"] == "area":
            t = e.get("tags", {})
            cur = t.get("name:en") or t.get("name") or str(e["id"])
            gov_tags[cur] = t.get("ISO3166-2", "")
        elif e["type"] == "way" and "geometry" not in e:
            if cur is not None and cur not in gov_of[e["id"]]:
                gov_of[e["id"]].append(cur)
        elif e["type"] == "way":
            ways[e["id"]] = e
    return base, gov_of, gov_tags, ways


def norm(name):
    n = name.lower().replace("governorate", "").replace("al-", "").replace("al ", "").strip()
    return {"saladin": "salah ad-din"}.get(n, n)


def pick(govs, centroid, bnd):
    if len(govs) == 1 or not bnd or centroid is None:
        return govs[0]
    for g in govs:
        poly = bnd.get(norm(g))
        if poly is not None and poly.contains(centroid):
            return g
    return govs[0]


def describe(w, gov, iso):
    lonlat = [(p["lon"], p["lat"]) for p in w["geometry"]]
    closed = w["nodes"][0] == w["nodes"][-1] and len(lonlat) >= 4
    poly = Polygon(lonlat) if closed else None
    area = abs(GEOD.geometry_area_perimeter(poly)[0]) if poly is not None and poly.is_valid else float("nan")
    c = poly.centroid if poly is not None else None
    t = w.get("tags", {})
    return dict(
        osm_id=w["id"], osm_version=w["version"], changeset=w.get("changeset"),
        timestamp=w.get("timestamp"), user=w.get("user"),
        governorate=gov, iso3166_2=iso,
        landuse=t.get("landuse"), irrigation=t.get("irrigation"),
        other_tags=json.dumps({k: v for k, v in t.items() if k not in ("landuse", "irrigation")},
                              ensure_ascii=False, sort_keys=True) if len(t) > 2 else "",
        nodes=len(set(w["nodes"])), closed=closed,
        area_m2=round(area, 1), area_ha=round(area / 1e4, 3), donums=round(area / DONUM_M2, 2),
        radius_m=round(math.sqrt(area / math.pi), 1) if area == area else float("nan"),
        lat=round(c.y, 7) if c else None, lon=round(c.x, 7) if c else None,
    ), poly


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def main(src, out, bnd_path=None, stem=None):
    os.makedirs(out, exist_ok=True)
    bnd = {}
    if bnd_path:
        from shapely.geometry import shape
        for f in json.load(open(bnd_path))["features"]:
            bnd[norm(f["properties"]["name"])] = shape(f["geometry"])
    base, gov_of, gov_tags, ways = read_export(src)
    if not ways:
        sys.exit("no pivot ways with geometry in the export")
    stamp = (base or "unknown").replace("-", "").replace(":", "")[:13].replace("T", "_")  # 20261215_1830
    stem = stem or f"iraq_pivots_{stamp}"

    rows, geoms = [], []
    for wid, w in ways.items():
        govs = gov_of.get(wid) or ["unassigned"]
        r, g = describe(w, govs[0], "")
        gov = pick(govs, g.centroid if g is not None else None, bnd)
        r["governorate"], r["iso3166_2"] = gov, gov_tags.get(gov, "")
        r["governorates_all"] = ";".join(govs)
        rows.append(r); geoms.append(g)
    gdf = gpd.GeoDataFrame(rows, geometry=geoms, crs="EPSG:4326").sort_values("osm_id")

    gpkg, gj, fgb, pq, cs = (os.path.join(out, stem + x) for x in (".gpkg", ".geojson", ".fgb", ".parquet", ".csv"))
    for p in (gpkg, gj, fgb, pq):
        if os.path.exists(p):
            os.remove(p)
    gdf.to_file(gpkg, layer="pivots", driver="GPKG")
    gdf.to_file(gj, driver="GeoJSON", COORDINATE_PRECISION=7)
    gdf.to_file(fgb, driver="FlatGeobuf", SPATIAL_INDEX="YES")
    gdf.to_parquet(pq, index=False)
    gdf.drop(columns="geometry").to_csv(cs, index=False)

    by = defaultdict(lambda: [0, 0.0])
    for r in rows:
        by[r["governorate"]][0] += 1
        by[r["governorate"]][1] += r["area_m2"] if r["area_m2"] == r["area_m2"] else 0
    gcsv = os.path.join(out, stem + "_governorates.csv")
    with open(gcsv, "w", newline="") as f:
        wr = csv.writer(f)
        wr.writerow(["governorate", "iso3166_2", "pivots", "area_ha", "donums", "mean_donums"])
        for g, (n, a) in sorted(by.items(), key=lambda kv: -kv[1][1]):
            wr.writerow([g, gov_tags.get(g, ""), n, round(a / 1e4), round(a / DONUM_M2), round(a / DONUM_M2 / n, 1)])
        tot_n = sum(v[0] for v in by.values()); tot_a = sum(v[1] for v in by.values())
        wr.writerow(["Total", "IQ", tot_n, round(tot_a / 1e4), round(tot_a / DONUM_M2), round(tot_a / DONUM_M2 / tot_n, 1)])

    raw = os.path.join(out, stem + "_overpass.json.zip")
    with zipfile.ZipFile(raw, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        z.write(src, stem + "_overpass.json")

    assets = [gpkg, gj, fgb, pq, cs, gcsv, raw]
    manifest = dict(
        snapshot_osm_base=base, ways=len(rows), donums=round(tot_a / DONUM_M2), area_ha=round(tot_a / 1e4),
        governorates={g: dict(pivots=n, donums=round(a / DONUM_M2)) for g, (n, a) in by.items()},
        not_closed=[r["osm_id"] for r in rows if not r["closed"]],
        unassigned=[r["osm_id"] for r in rows if r["governorate"] == "unassigned"],
        on_borders=len([r for r in rows if ";" in r["governorates_all"]]),
        border_rule="centroid in BOUNDARIES.geojson" if bnd else "first governorate area listed",
        query="releases/README.md", licence="ODbL 1.0, © OpenStreetMap contributors",
        files={os.path.basename(p): os.path.getsize(p) for p in assets},
    )
    json.dump(manifest, open(os.path.join(out, "manifest.json"), "w"), indent=1, ensure_ascii=False)
    with open(os.path.join(out, "assets_sha256.txt"), "w") as f:
        for p in assets:
            f.write(f"{sha256(p)}  {os.path.basename(p)}\n")
    print(json.dumps({k: manifest[k] for k in ("snapshot_osm_base", "ways", "donums", "area_ha")}),
          "| unassigned", len(manifest["unassigned"]), "| not closed", len(manifest["not_closed"]))


if __name__ == "__main__":
    args = sys.argv[1:]
    stem = None
    if "--stem" in args:
        i = args.index("--stem"); stem = args[i + 1]; del args[i:i + 2]
    main(*args[:3], stem=stem)
