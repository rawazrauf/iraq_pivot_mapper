#!/usr/bin/env python3
"""Write the body of a monthly snapshot release.

Usage:
    python3 tools/release_notes.py OUT_DIR COMPARE_DIR PREVIOUS_NAME > notes.md
"""
import csv, json, os, sys

REPO = os.environ.get("GITHUB_REPOSITORY", "rawazrauf/iraq_pivot_mapper")


def main(out, cmp_dir, prev):
    m = json.load(open(os.path.join(out, "manifest.json")))
    rows = list(csv.reader(open(os.path.join(out, "iraq_pivots_governorates.csv"))))
    p = print
    p(f"Monthly snapshot of every `irrigation=pivot` way in Iraq in OpenStreetMap at `osm_base` {m['snapshot_osm_base']}.\n")
    p(f"**{m['ways']:,} pivots, {m['donums']:,} donums ({m['area_ha']:,} ha).**\n")
    p("| Governorate | Pivots | Donums |\n|---|---:|---:|")
    for r in rows[1:]:
        g = r[0].replace(" Governorate", "")
        g = {"Al-Anbar": "Anbar", "Saladin": "Salah ad-Din", "Al-Najaf": "Najaf", "Al-Qadisiyah": "Qadisiyah"}.get(g, g)
        cell = lambda x: f"**{x}**" if g == "Total" else x
        p(f"| {cell(g)} | {cell(f'{int(r[2]):,}')} | {cell(f'{int(r[4]):,}')} |")
    p(f"\n**Compared with `{prev}`**\n\n```\n{open(os.path.join(cmp_dir, 'summary.txt')).read().strip()}\n```\n")
    p("`compare_report.csv` lists every missing or changed way with the changeset behind it, and "
      "`restore_deleted.osc` re-creates missing ways in JOSM. See "
      f"[releases/README.md](https://github.com/{REPO}/blob/main/releases/README.md#restore-after-damage).\n")
    p("**Load in QGIS or GDAL directly** (these links always point to the newest snapshot):\n")
    for ext in ("fgb", "gpkg", "geojson", "parquet", "csv"):
        p(f"- `https://github.com/{REPO}/releases/latest/download/iraq_pivots.{ext}`")
    p("\nCheck a download with `sha256sum -c assets_sha256.txt`.\n")
    p("Data © OpenStreetMap contributors, ODbL 1.0. Built automatically by "
      f"[`.github/workflows/monthly-snapshot.yml`](https://github.com/{REPO}/blob/main/.github/workflows/monthly-snapshot.yml).")


if __name__ == "__main__":
    main(*sys.argv[1:4])
