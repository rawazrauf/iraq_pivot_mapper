# Release text for `pivots-2026-first-pass`

- **Tag:** `pivots-2026-first-pass`, on commit `2a65a95`, the commit that adds this folder
- **Title:** Centre-pivot farmland in Iraq, first pass (OSM snapshot of 15 Dec 2026, 18:23 UTC)
- **Files to attach:** the five data files listed in `assets_sha256.txt`
- **Not a pre-release**; mark as latest
- **Published 15 Dec 2026, 18:42 UTC:** https://github.com/rawazrauf/iraq_pivot_mapper/releases/tag/pivots-2026-first-pass
- **Checked 15 Dec 2026:** the SHA-256 that GitHub reports for each of the five attached files matches `assets_sha256.txt`, and the tag points at `2a65a95`

Everything below the line is the release body.

---

Frozen copy of every `irrigation=pivot` way in Iraq in OpenStreetMap at `osm_base` 2026-12-15T18:23:36Z, taken from one Overpass export just after Iraq Pivot Mapper's first pass of all 19 governorates. Live OSM keeps changing; this copy does not.

**9,580 pivots, 777,349 donums (194,337 ha).**

| Governorate | Pivots | Donums | Hectares | Average (donums) |
|---|---:|---:|---:|---:|
| Anbar | 3,474 | 291,417 | 72,854 | 84 |
| Salah ad-Din | 2,600 | 162,138 | 40,535 | 62 |
| Karbala | 1,730 | 151,291 | 37,823 | 88 |
| Najaf | 955 | 88,571 | 22,143 | 93 |
| Muthanna | 764 | 78,717 | 19,679 | 103 |
| Qadisiyah | 21 | 1,943 | 486 | 92 |
| Diyala | 13 | 1,523 | 381 | 117 |
| Nineveh | 15 | 1,226 | 306 | 82 |
| Kirkuk | 5 | 299 | 75 | 60 |
| Maysan | 1 | 126 | 31 | 126 |
| Basra | 1 | 80 | 20 | 80 |
| Erbil | 1 | 18 | 5 | 18 |
| Babil, Baghdad, Dhi Qar, Duhok, Halabja, Sulaymaniyah, Wasit | 0 | 0 | 0 | — |
| **Total** | **9,580** | **777,349** | **194,337** | **81** |

**Files**

- `iraq_pivots_20261215_1823.gpkg` (8.5 MB): polygons, EPSG:4326, layer `pivots`
- `iraq_pivots_20261215_1823.geojson` (13.7 MB): the same polygons
- `iraq_pivots_20261215_1823.csv` (1.7 MB): one row per way, with centroid
- `iraq_pivots_20261215_1823_governorates.csv`: totals by governorate
- `iraq_pivots_20261215_1823_overpass.json.zip` (3.5 MB): the export as downloaded, with node IDs, for restores

**What is in it**

- All 9,580 ways are closed and tagged `landuse=farmland`. No two overlap by more than 80 %. 14 pairs of neighbours overlap by 2–80 %.
- 9,573 ways were last edited by Rawaz and 7 by one other mapper (2018). By date of last edit: 8,355 in December 2026, 1,000 in October 2026, 218 in May 2026 and 7 in August 2018.
- 9,257 ways have the 32 nodes the tool draws. The rest are older outlines with 19–41 nodes.
- 1,245 ways carry tags beyond `landuse` and `irrigation`, such as `irrigated=yes`, `area=yes` and, on 171 older ways, `crop=wheat`. They are kept as they were, in `other_tags`.
- Governorates come from OSM's admin_level 4 areas. 75 ways touch two governorates (Anbar with Karbala, Salah ad-Din or Najaf). Each is counted once, in the governorate whose geoBoundaries ADM1 polygon holds its centroid.
- Areas are geodesic on WGS84, measured on the mapped outlines. 1 Iraqi donum = 2,500 m².

**Not a full census.** The first pass maps pivots that show on both the Iraq Farms Health 2025–26 crop map and EOX Sentinel-2 Cloudless 2025. Pivots not visible on EOX 2025 (about 900) wait for EOX 2026. In the north, the detector misses pivots set among other cropped fields. See the [README](https://github.com/rawazrauf/iraq_pivot_mapper#readme).

**Check a download:** `sha256sum -c assets_sha256.txt`

| File | SHA-256 |
|---|---|
| `iraq_pivots_20261215_1823.gpkg` | `c96bc5c210d5249b59d25b4d3a9503ef0245f1ef5b85d793b84d4c2f4869e581` |
| `iraq_pivots_20261215_1823.geojson` | `c3d1fc87be17d29b7d80beb84b744017ad027c5ec6e86b8db5549ca84b6f273d` |
| `iraq_pivots_20261215_1823.csv` | `e673a68b7aaac0c6270835fe9c2512fd070f82b18acfde9c72352567e6b7528b` |
| `iraq_pivots_20261215_1823_governorates.csv` | `13a7629a858b44b37669d576f541fe711def4cb756e4080598be39ace04d4806` |
| `iraq_pivots_20261215_1823_overpass.json.zip` | `b6254021fc0e86e5d26374c5131b9ee7bc5af49610e6e75bb116b6dc4cadd1bf` |

**Licence:** ODbL 1.0. © OpenStreetMap contributors. Imagery used for mapping: EOX Sentinel-2 Cloudless 2025 (contains modified Copernicus Sentinel data 2025). Candidate detection: Iraq Farms Health crop map 2025–26, release `crops-2026-complete`.
