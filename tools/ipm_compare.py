#!/usr/bin/env python3
"""Compare OpenStreetMap today with a frozen pivot release, to find damage and undo it.

Usage:
    python3 tools/ipm_compare.py RELEASE.geojson CURRENT_EXPORT.json OUT_DIR [--trusted USER[,USER...]]

With --trusted, a way counts as "flagged" when it is missing, or when it changed and its last
editor is not one of the trusted users. flagged.txt holds that count (0 = nothing to check).

RELEASE.geojson is the GeoJSON of a release (iraq_pivots_<stamp>.geojson).
CURRENT_EXPORT.json is a fresh Overpass export of the same query (or any export with
`out meta geom` of irrigation=pivot ways). Only ways in the release are judged; new ways
are listed but not judged.

Writes to OUT_DIR:
    report.csv          one row per way that is missing or changed, with the changeset to look at
    missing_ways.overpassql  query for the missing IDs: it tells a deleted way (no result)
                        from one whose pivot tags were removed (result without them)
    restore_deleted.osc osmChange that re-creates the missing ways from the release
                        (new IDs, same tags and outline); open in JOSM, check, upload
    summary.txt         counts
"""
import csv, json, os, sys
from xml.sax.saxutils import quoteattr

from shapely.geometry import Polygon, shape

IOU_OK = 0.95          # below this the outline counts as changed


def load_release(path):
    out = {}
    for f in json.load(open(path))["features"]:
        p = f["properties"]
        tags = {"landuse": p.get("landuse"), "irrigation": p.get("irrigation")}
        ot = p.get("other_tags")
        if ot:
            tags.update(ot if isinstance(ot, dict) else json.loads(ot))
        out[int(p["osm_id"])] = dict(p=p, tags={k: v for k, v in tags.items() if v}, geom=shape(f["geometry"]))
    return out


def load_current(path):
    d = json.load(open(path))
    cur = {}
    for e in d["elements"]:
        if e["type"] == "way" and "geometry" in e:
            ll = [(q["lon"], q["lat"]) for q in e["geometry"]]
            g = Polygon(ll) if len(ll) >= 4 and e["nodes"][0] == e["nodes"][-1] else None
            cur[e["id"]] = dict(e=e, geom=g)
    return d.get("osm3s", {}).get("timestamp_osm_base"), cur


def iou(a, b):
    if a is None or b is None or not a.is_valid or not b.is_valid:
        return 0.0
    u = a.union(b).area
    return a.intersection(b).area / u if u else 0.0


def osc_create(missing, rel):
    nid, lines = -1, ['<osmChange version="0.6" generator="Iraq Pivot Mapper restore">', "<create>"]
    ways = []
    for wid in missing:
        ring = list(rel[wid]["geom"].exterior.coords)[:-1]
        refs = []
        for lon, lat in ring:
            lines.append(f'  <node id="{nid}" lat="{lat:.7f}" lon="{lon:.7f}" version="0"/>')
            refs.append(nid); nid -= 1
        ways.append((refs, rel[wid]["tags"]))
    for refs, tags in ways:
        lines.append(f'  <way id="{nid}" version="0">'); nid -= 1
        lines += [f'    <nd ref="{r}"/>' for r in refs + refs[:1]]
        lines += [f"    <tag k={quoteattr(k)} v={quoteattr(str(v))}/>" for k, v in sorted(tags.items())]
        lines.append("  </way>")
    lines += ["</create>", "</osmChange>"]
    return "\n".join(lines) + "\n"


def main(rel_path, cur_path, out, trusted=()):
    os.makedirs(out, exist_ok=True)
    rel = load_release(rel_path)
    base, cur = load_current(cur_path)
    rows, missing = [], []
    for wid, r in sorted(rel.items()):
        c = cur.get(wid)
        if c is None:
            missing.append(wid)
            rows.append(dict(osm_id=wid, status="missing", detail="deleted, or pivot tags removed: run missing_ways.overpassql",
                             release_version=r["p"]["osm_version"], current_version="", last_changeset="",
                             last_user="", governorate=r["p"]["governorate"]))
            continue
        e = c["e"]
        if e["version"] == r["p"]["osm_version"]:
            continue
        t = e.get("tags", {})
        changes = []
        lost = {k: v for k, v in r["tags"].items() if t.get(k) != v}
        added = {k: v for k, v in t.items() if k not in r["tags"]}
        if lost:
            changes.append("tags changed: " + ", ".join(f"{k}={v}→{t.get(k, '(none)')}" for k, v in lost.items()))
        if added:
            changes.append("tags added: " + ", ".join(f"{k}={v}" for k, v in added.items()))
        j = iou(r["geom"], c["geom"])
        if j < IOU_OK:
            changes.append(f"outline changed (overlap with release {j:.0%})")
        rows.append(dict(osm_id=wid, status="changed" if changes else "edited, same tags and outline",
                         detail="; ".join(changes), release_version=r["p"]["osm_version"],
                         current_version=e["version"], last_changeset=e.get("changeset"),
                         last_user=e.get("user", ""), governorate=r["p"]["governorate"]))
    new = sorted(set(cur) - set(rel))

    with open(os.path.join(out, "report.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["osm_id", "status", "detail", "release_version", "current_version",
                                          "last_changeset", "last_user", "governorate"])
        w.writeheader(); w.writerows(rows)
    with open(os.path.join(out, "missing_ways.overpassql"), "w") as f:
        ids = ",".join(map(str, missing)) or "0"
        f.write(f"[out:json][timeout:180];\nway(id:{ids});\nout meta tags;\n")
    with open(os.path.join(out, "restore_deleted.osc"), "w") as f:
        f.write(osc_create(missing, rel))

    n = lambda s: sum(r["status"] == s for r in rows)
    cs = sorted({r["last_changeset"] for r in rows if r["status"] == "changed" and r["last_changeset"]})
    summary = (f"release ways: {len(rel)}\ncurrent export (osm_base {base}): {len(cur)} pivot ways\n"
               f"missing: {len(missing)}\nchanged: {n('changed')}\n"
               f"edited without change to tags or outline: {n('edited, same tags and outline')}\n"
               f"new since the release (not judged): {len(new)}\n"
               f"changesets behind the changes: {', '.join(map(str, cs)) or 'none'}\n")
    flagged = [r for r in rows if r["status"] == "missing" or (r["status"] == "changed" and r["last_user"] not in trusted)]
    summary += f"flagged for checking (missing, or changed by someone not trusted): {len(flagged)}\n"
    open(os.path.join(out, "flagged.txt"), "w").write(str(len(flagged)))
    open(os.path.join(out, "summary.txt"), "w").write(summary)
    print(summary, end="")


if __name__ == "__main__":
    args = sys.argv[1:]
    trusted = ()
    if "--trusted" in args:
        i = args.index("--trusted"); trusted = tuple(args[i + 1].split(",")); del args[i:i + 2]
    main(*args[:3], trusted=trusted)
