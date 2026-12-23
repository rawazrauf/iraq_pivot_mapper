# Iraq Pivot Mapper

Maps full-circle centre-pivot irrigated farmland across Iraq to OpenStreetMap, one governorate at a time. Candidates come from the Iraq Farms Health 2025–26 crop map and are reviewed over EOxCloudless 2025, with duplicate checks against live OSM. #IraqPivots

**Tool:** https://rawazrauf.github.io/iraq_pivot_mapper/

![Iraq Pivot Mapper reviewing a candidate in Karbala over EOX 2025](docs/images/review-new-circle.jpg)

## Status

**First pass complete (15 Dec 2026):** all 19 governorates have been reviewed. The frozen release `pivots-2026-first-pass` holds 9,580 pivots covering 777,349 donums (194,337 ha).

| Governorate | Candidates | Detected | Mapped |
|---|---:|---|---|
| Karbala | 2,122 | 13 Dec 2026 | done 14 Dec 2026: 1,724 pivots in OSM. 427 not visible on EOX 2025 were left for EOX 2026 |
| Anbar | 3,756 | 14 Dec 2026 | done 14 Dec 2026: 3,366 pivots in OSM after removing 3 older duplicates. 132 not visible on EOX 2025 were left for EOX 2026 |
| Najaf | 1,629 | 14 Dec 2026 | done 14 Dec 2026: 951 pivots in OSM. 361 not visible on EOX 2025 were left for EOX 2026 |
| Muthanna | 1,097 | 14 Dec 2026 | done 15 Dec 2026: 764 pivots in OSM |
| Basra | 2 | 15 Dec 2026 | done 15 Dec 2026: 1 pivot in OSM. Basra has almost no winter-crop pivots on the crop map |
| Babil | 5 | 15 Dec 2026 | done 15 Dec 2026: 0 pivots. All 5 candidates rejected (orchards, plots and blobs, no pivots) |
| Qadisiyah | 53 | 15 Dec 2026 | done 15 Dec 2026: 21 pivots in OSM (18 from its candidates, 3 near the Najaf border from the Najaf list) |
| Dhi Qar | 3 | 15 Dec 2026 | done 15 Dec 2026: 0 pivots. All 3 candidates rejected (orchards, plots and blobs, no pivots) |
| Wasit | 11 | 15 Dec 2026 | done 15 Dec 2026: 0 pivots. All 11 candidates rejected (no pivot visible on EOX 2025) |
| Maysan | 5 | 15 Dec 2026 | done 15 Dec 2026: 1 pivot in OSM (MAY-00003, east of the Buzurgan oil field) |
| Salah ad-Din | 2,617 | 15 Dec 2026 | done 15 Dec 2026: 2,601 pivots in OSM after removing 27 older duplicates |
| Nineveh | 32 | 15 Dec 2026 | done 15 Dec 2026: 12 pivots in OSM, all south of Sinjar |
| Diyala | 30 | 15 Dec 2026 | done 15 Dec 2026: 13 pivots in OSM, in two groups: east of Al-Adhaim and west of Mandali |
| Kirkuk | 9 | 15 Dec 2026 | done 15 Dec 2026: 5 pivots in OSM (3 new, 2 from May 2026 near Altun Kupri) |
| Erbil | 6 | 15 Dec 2026 | done 15 Dec 2026: 1 pivot in OSM (ERB-00001, south-east of Erbil city) |
| Sulaymaniyah | 5 | 15 Dec 2026 | done 15 Dec 2026: 0 pivots. All 5 candidates rejected (eroded hill country and rainfed plots, no pivots) |
| Baghdad | 2 | 15 Dec 2026 | done 15 Dec 2026: 0 pivots. Both candidates rejected (orchards and plots, no pivots) |
| Duhok | 0 | 15 Dec 2026 | done 15 Dec 2026: 0 pivots (no candidates) |
| Halabja | 0 | 15 Dec 2026 | done 15 Dec 2026: 0 pivots (no candidates) |

### Area mapped

![Centre-pivot farms in Iraq on OpenStreetMap: pivots, donums, hectares and share of area by governorate, snapshot of 15 December 2026](docs/images/iraq-pivots-table.png)

These figures come from the frozen release [`pivots-2026-first-pass`](https://github.com/rawazrauf/iraq_pivot_mapper/releases/tag/pivots-2026-first-pass) (files and checksums also in [`releases/pivots-2026-first-pass/`](releases/pivots-2026-first-pass/)): every `irrigation=pivot` way in Iraq at 2026-12-15T18:23:36Z, with geodesic areas. 1 Iraqi donum = 2,500 m². They include pivots added after each governorate's own Overpass check and the few by other mappers, so some counts differ slightly from the status table.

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

Areas are the mapped 32-node outlines, about 0.6 % smaller than a true circle of the same radius.

### Pivots in OSM over time

Before 2026, OpenStreetMap had only 7 centre-pivot fields in all of Iraq, all in Salah ad-Din and all by one mapper (last edited in August 2018). During 2026 the count rose to 9,580: 1,529 from earlier mapping, then 8,044 new circles added by Iraq Pivot Mapper from 13 to 15 December. The December figure matches the frozen release `pivots-2026-first-pass` exactly. The chart shows the count on 1 January of each year, so the 2026 growth appears as a single jump. [Open the live chart on the ohsome dashboard](https://ohsome-dashboard.heigit.org/en/#backend=ohsomeApi&topic=custom-topic&topic-title=Centre-pivot+farms+in+Iraq&topic-filter=irrigation%3Dpivot+and+geometry%3Apolygon&measure=count&clip=false&start=2010-01-01T00%3A00&end=2026-12-16T00%3A00&interval=P1Y&adminids=-304934).

![Centre-pivot farms in Iraq on OpenStreetMap, 2010–2026: 7 before 2026, 9,580 in December 2026. Chart from the HeiGIT ohsome dashboard.](docs/images/ohsome-iraq-pivots.png)

### Download the data

A snapshot of every centre-pivot field in Iraq is published automatically on the 1st of each month, as a release named `pivots-YYYY-MM-DD`. These links always point to the newest one:

| Format | Link | Use |
|---|---|---|
| FlatGeobuf | [`iraq_pivots.fgb`](https://github.com/rawazrauf/iraq_pivot_mapper/releases/latest/download/iraq_pivots.fgb) | Cloud-native and spatially indexed. QGIS and GDAL can stream it over HTTP without downloading it first. |
| GeoPackage | [`iraq_pivots.gpkg`](https://github.com/rawazrauf/iraq_pivot_mapper/releases/latest/download/iraq_pivots.gpkg) | The usual desktop GIS format |
| GeoParquet | [`iraq_pivots.parquet`](https://github.com/rawazrauf/iraq_pivot_mapper/releases/latest/download/iraq_pivots.parquet) | Columnar, for DuckDB, GeoPandas and cloud analytics |
| GeoJSON | [`iraq_pivots.geojson`](https://github.com/rawazrauf/iraq_pivot_mapper/releases/latest/download/iraq_pivots.geojson) | For web maps and quick scripts |
| CSV | [`iraq_pivots.csv`](https://github.com/rawazrauf/iraq_pivot_mapper/releases/latest/download/iraq_pivots.csv) | One row per field, with centroid, area and governorate |

**In QGIS:** go to *Layer → Add Layer → Add Vector Layer*, set *Source type* to *Protocol: HTTP(S), cloud, etc.*, and paste the FlatGeobuf link. **In GDAL:** `ogrinfo -so /vsicurl/https://github.com/rawazrauf/iraq_pivot_mapper/releases/latest/download/iraq_pivots.fgb iraq_pivots`

Each release also holds a table by governorate, the raw Overpass export, SHA-256 checksums, and a comparison with the previous snapshot (`compare_report.csv` and `restore_deleted.osc`). If any pivots went missing, or were changed by someone other than the trusted mappers, the job opens a GitHub issue. The fixed baseline `pivots-2026-first-pass` stays unchanged. Data © OpenStreetMap contributors, ODbL.

### Frozen releases

Fixed snapshots of every pivot in Iraq, for research and for repairing vandalism, are in [`releases/`](releases/). Each one comes with a GeoPackage, GeoJSON and CSV, a table by governorate, the raw Overpass export and SHA-256 checksums. [`tools/ipm_compare.py`](tools/ipm_compare.py) compares OSM today with a release, finds deleted or altered pivots and writes a file to restore them.

## Screenshots

**All of Iraq after the first pass** (15 Dec 2026, 18:23 UTC): 9,580 `irrigation=pivot` ways, the snapshot frozen as release `pivots-2026-first-pass`.

![Overpass turbo: every centre-pivot way in Iraq, 9,580 polygons](docs/images/iraq-overpass-turbo.jpg)

**Karbala in the tool**, near the end of review. Green dots are uploaded circles, grey ones are not visible on EOX 2025, and magenta ones are still open. The crop-map overlay is switched on.

![Karbala overview in the review tool](docs/images/karbala-overview.jpg)

**A candidate already in OSM** is skipped automatically. The card links to the existing way and to iD.

![Duplicate candidate skipped automatically](docs/images/review-duplicate-skipped.jpg)

**Changesets stay compact** in the OSM history view: one per batch, at most about 7.5 × 9 km.

![Iraq Pivot Mapper changesets in the OSM history view](docs/images/karbala-changesets.jpg)

**On a phone (Anbar).** The map fills the screen and the controls sit in a bar at the bottom. Finished batches upload automatically, and a green banner confirms each changeset.

<table>
<tr>
<td width="33%"><img src="docs/images/phone-review-anbar.jpg" alt="Reviewing a candidate pivot in Anbar on a phone"></td>
<td width="33%"><img src="docs/images/phone-upload-banner.jpg" alt="Green banner confirming an uploaded changeset"></td>
<td width="33%"><img src="docs/images/phone-anbar-overview.jpg" alt="Anbar pivot belt south of the Euphrates: green dots uploaded, magenta still to review"></td>
</tr>
<tr>
<td>Reviewing a candidate</td>
<td>Upload confirmed</td>
<td>Anbar south of the Euphrates: green is uploaded, magenta is still open</td>
</tr>
<tr>
<td width="33%"><img src="docs/images/phone-existing-osm.jpg" alt="Pivots already in OSM outlined in cyan among new candidates"></td>
<td width="33%"><img src="docs/images/phone-crop-overlay.jpg" alt="Candidate with the 2025-26 crop map overlay switched on"></td>
<td width="33%"><img src="docs/images/phone-panel.jpg" alt="The panel open on a phone: login, governorate and Anbar progress"></td>
</tr>
<tr>
<td>Pivots already in OSM, outlined in cyan</td>
<td>With the 2025–26 crop-map overlay on</td>
<td>Panel open: login, governorate and progress</td>
</tr>
</table>

**Overpass turbo check after Karbala:** 1,724 `irrigation=pivot` ways, all closed and circular, none overlapping.

![Overpass turbo result for Karbala pivots](docs/images/karbala-overpass-turbo.jpg)

**Overpass turbo check after Anbar** (14 Dec 2026): 3,369 `irrigation=pivot` ways along the Euphrates, from Al-Qa'im to the Karbala border, all closed and circular. The 3 duplicate pairs it found, all from mapping in May 2026, were then removed, leaving 3,366.

![Overpass turbo result for Anbar pivots](docs/images/anbar-overpass-turbo.jpg)

**Overpass turbo check after Najaf** (14 Dec 2026): 951 `irrigation=pivot` ways, all with 32 nodes, closed and circular, none overlapping.

![Overpass turbo result for Najaf pivots](docs/images/najaf-overpass-turbo.jpg)

**Overpass turbo check after Muthanna** (15 Dec 2026): 764 `irrigation=pivot` ways, all closed and circular, none overlapping.

![Overpass turbo result for Muthanna pivots](docs/images/muthanna-overpass-turbo.jpg)

**Overpass turbo check after Basra** (15 Dec 2026): 1 `irrigation=pivot` way (BAS-00002, west of Zubair district).

![Overpass turbo result for Basra pivots](docs/images/basra-overpass-turbo.jpg)

**Overpass turbo check after Qadisiyah** (15 Dec 2026): 21 `irrigation=pivot` ways, all 32 nodes, no overlaps. Three of them (NAJ-01489, NAJ-01491, NAJ-01518) came from the Najaf candidate list, because geoBoundaries puts them in Najaf while OSM's boundary puts them in Qadisiyah.

![Overpass turbo result for Qadisiyah pivots](docs/images/qadisiyah-overpass-turbo.jpg)

**Overpass turbo check after Maysan** (15 Dec 2026): 1 `irrigation=pivot` way (MAY-00003, 32 nodes, about 318 m radius). This completes the south.

![Overpass turbo result for Maysan pivots](docs/images/maysan-overpass-turbo.jpg)

**Overpass turbo check after Nineveh** (15 Dec 2026): 12 `irrigation=pivot` ways, all 32 nodes, no overlaps, 8 changesets of at most 3 circles. They are grouped in the desert south of Sinjar.

![Overpass turbo result for Nineveh pivots](docs/images/nineveh-overpass-turbo.jpg)

**Overpass turbo check after Salah ad-Din** (15 Dec 2026): 2,601 `irrigation=pivot` ways, after deleting 27 duplicate outlines left over from May 2026 mapping. No duplicates remain; 11 neighbouring pivots touch with partial overlaps of 2–29 %.

![Overpass turbo result for Salah ad-Din pivots](docs/images/salah-ad-din-overpass-turbo.jpg)

**Overpass turbo check after Diyala** (15 Dec 2026): 13 `irrigation=pivot` ways, all 32 nodes, no overlaps, 5 changesets of at most 4 circles.

![Overpass turbo result for Diyala pivots](docs/images/diyala-overpass-turbo.jpg)

**Overpass turbo check after Kirkuk** (15 Dec 2026): 5 `irrigation=pivot` ways, no overlaps. 3 are new, with 32 nodes each. The other 2 near Altun Kupri were mapped in May 2026 and have about 40 nodes.

![Overpass turbo result for Kirkuk pivots](docs/images/kirkuk-overpass-turbo.jpg)

**Overpass turbo check after Erbil** (15 Dec 2026): 1 `irrigation=pivot` way, a small pivot of about 120 m radius with 32 nodes.

![Overpass turbo result for Erbil pivots](docs/images/erbil-overpass-turbo.jpg)

**Why the north has so few pivots.** Most candidates there were not pivots: a patchwork of rainfed plots in Diyala (DIY-00001), fields already mapped in OSM that happen to fill a round area in Erbil (ERB-00002), and eroded hill country in Sulaymaniyah (SUL-00003).

![Three rejected candidates in the north: Diyala, Erbil and Sulaymaniyah](docs/images/rejected-north-examples.jpg)

**The EOX check screens, the eye decides.** WAS-00009 in Wasit scored "visible (89 % of rim)" on blurry field texture with no pivot in it. MAY-00005 in Maysan was flagged because it lies inside the `natural=water` marsh area (way 24792484).

![WAS-00009: rated visible on EOX, but no pivot](docs/images/rejected-wasit-false-visible.jpg)

![MAY-00005: flagged inside an existing water area](docs/images/flagged-maysan-marsh.jpg)

**Skipped candidates come back.** After the last new candidate, Next ▶ brings back the ones skipped earlier, here 727 in Salah ad-Din, many of them existing pivots with a poor outline that can be replaced.

<img src="docs/images/phone-skipped-poor-outline.jpg" alt="Phone view: banner 'Showing the 727 you skipped' over a poor-outline candidate" width="300">

## Mapping rules

- **Full circles only.** Semi-circles, three-quarter circles and other partial pivots are not mapped.
- **Tags:** `landuse=farmland` + `irrigation=pivot`. Crop type is never tagged.
- **A pivot must show on both sources.** It's mapped only if the circle appears on the 2025–26 crop map *and* on EOxCloudless 2025, so anyone can check it against imagery they can open. Fields the crop map marks "no crop" are never candidates. Circles that don't show on EOX 2025 are set aside. (This replaced an earlier "the crop map wins" rule on 13 Dec 2026.)
- **Geometry:** the same vertex count as iD's circularise (iD 2.40 and later): segments of about 4 m, kept between 12 and 32 vertices. Every pivot-sized circle therefore gets 32 nodes (33 references in the closed way), not a dense polygon. The first few circles, uploaded with v0.2.x, have 20 nodes.
- **No duplicates:** every candidate is checked against existing OSM areas and pivot nodes, including circles that are slightly smaller or larger.
- **Small changesets:** each changeset covers at most about 7.5 × 9 km and holds at most 30 circles (about 1,000 elements). That keeps the history view in iD readable and keeps changesets under OSMCha's "possible import" flag.

## Sources

- **Candidates:** the Iraq Farms Health crop map 2025–26, release [`crops-2026-complete`](https://github.com/rawazrauf/iraq-farms-health/releases/tag/crops-2026-complete) (`iraq_crops_10m.tif`), CC BY 4.0. Credit: ESA WorldCereal system, run by Iraq Farms Health on Copernicus Data Space; contains modified Copernicus Sentinel data 2025–2026.
- **Review imagery:** EOxCloudless 2025 (EOxCloudless 2024 as a fallback). Credit: EOxCloudless https://cloudless.eox.at by EOX IT Services GmbH (Contains modified Copernicus Sentinel data 2025).

## Using the tool

1. Open the tool and log in to OSM.
2. Choose a governorate. The tool opens the first unfinished batch and checks it against OSM.
3. Decide each candidate. The tool skips duplicates and anything not visible on EOX 2025. Flagged candidates need **C** to create them anyway.
4. When you finish a batch, it is **uploaded automatically** as one changeset, after a re-check against live OSM, and the next batch opens. A green banner confirms each upload and links to the changeset. A red one means it failed, and your circles are kept. **U** uploads a batch early. **Upload all waiting** sends any accepted circles left in other batches, one changeset per batch.

Progress is saved in your browser for each server and governorate. **Export progress** backs it up or moves it to another browser.

**On a phone,** the panel folds away under the map and a bar at the bottom holds the controls: Reject / Skip / Accept, Undo, Upload, move (← ↑ ↓ →), size (− +), Prev / Next, and **Panel**, which opens the login, governorate and batch controls.

To test against the OSM dev server, open the tool with [`?dev`](https://rawazrauf.github.io/iraq_pivot_mapper/?dev). The dev login stays disabled until a dev-server client ID is added.

### Keys

| Key | Action |
|---|---|
| `A` / `Enter` | Accept |
| `X` | Reject |
| `S` | Skip for now |
| `C` | Create a flagged candidate anyway |
| `G` | Replace a poor existing outline with the circle |
| Arrow keys | Move the circle 5 m (`Shift`: 25 m) |
| `+` / `−` | Change the radius by 2 % |
| `Z` | Undo |
| `[` / `]` | Previous / next candidate |
| `B` | Open the unfinished batch nearest the map centre (pan there first) |
| `U` | Upload the batch |

### What the duplicate check does

When a batch opens, the tool makes one `/api/0.6/map` call for the batch area. Each candidate is checked against the areas it finds (`landuse`, `natural`, `irrigation` and `leisure`; ways and multipolygons) and against `irrigation=pivot` nodes:

| What's already in OSM | What the tool does |
|---|---|
| A pivot area that fits the new circle well (fit ≥ 85 %), or a pivot node | Skips it automatically as a duplicate |
| A round area with the same centre and size, no pivot tag, fit ≥ 85 % | **Add tags**: `irrigation=pivot` (and `landuse=farmland` if missing) on the existing area |
| The same field drawn as one simple closed way that fits poorly (fit < 85 %): too small, offset or coarse, pivot-tagged or not | **Existing outline is poor**: press **G** to replace the outline, or skip and fix it in iD |
| An existing area covering ≥ 90 % of the circle | Flags it ("inside an existing area") |
| An existing area covering 10–90 % of the circle | Flags it ("overlaps") |
| A farmland or pivot multipolygon that can't be read whole | Flags it |
| Nothing nearby | New circle |

**Fit** is the overlap of the existing outline and the new circle divided by their combined area (intersection over union). It's shown on the card.

**Replace outline (G).** The tool keeps the existing way, with its ID, history and tags. It gives the way the new 32-node circle, adds `irrigation=pivot` (and `landuse=farmland` if there's no landuse), and deletes the old nodes with `if-unused`. It refuses, and points you to iD, if any old node is shared with another way, belongs to a relation or carries tags, or if the way is a relation member. Any other existing tag, such as a different `landuse`, is left for you to judge in iD. Changesets that replace outlines say so in their comment.

**Open in iD** on every card opens iD on that spot (and on the existing way, if there is one) with EOX 2025 as the background.

Just before upload, the batch is checked again against live OSM. Candidates that have become duplicates are dropped, and ones that changed are sent back to the queue.

### EOX 2025 visibility check

The tool reads the same EOX 2025 tiles the map shows, at zoom 14. For each of 72 directions it compares a band just inside the circle (72–92 % of the radius) with a band just outside it (108–128 %), on brightness and greenness. The score is the share of directions with a clear difference:

| Share of the rim | Result |
|---|---|
| ≥ 60 % | Visible |
| 35–60 % | Faint: accept only if you can see the circle |
| < 35 % | Not visible: set aside automatically |

Set-aside candidates are grey on the map and still reachable with `[` / `]`. If you can see the circle, **Accept** still works on them. If the tiles can't be read, the tool says so and leaves the judgement to you.

### Changeset tags

| Tag | Value |
|---|---|
| `comment` | Add centre-pivot irrigated farmland (full circles) in &lt;Governorate&gt; Governorate, Iraq #IraqPivots |
| `hashtags` | `#IraqPivots` |
| `source` | `EOX Sentinel-2 Cloudless 2025;Iraq Farms Health crop map 2025-26` |
| `source:imagery` | `EOxCloudless https://cloudless.eox.at by EOX IT Services GmbH (Contains modified Copernicus Sentinel data 2025)` |
| `imagery_used` | `EOX Sentinel-2 Cloudless 2025` |
| `note` | Mapped only where the circle shows on both the 2025-26 crop map and EOxCloudless 2025 |
| `source:crop_map` | `https://iraqfarmshealth.com/crops/ (CC BY 4.0, release crops-2026-complete)` |
| `created_by` | `Iraq Pivot Mapper <version>` |
| `host` | the tool's URL |

## How candidates are found (`tools/ipm_detect.py`)

```
python3 tools/ipm_detect.py iraq_crops_10m.tif boundaries.geojson Karbala out.geojson
```

1. Mask every pixel with a 2025–26 crop, leaving out "no crop" (codes 24/124) and not-cropland. Fill small holes and run a distance transform.
2. Take one seed per disk, then split touching pivots with a watershed.
3. Cast 72 rays from each seed and fit a circle to where they hit the edge.
4. Keep a candidate only if all of these hold:
   - ≥ 85 % of the rays hit the edge within ±10 % of the radius
   - ≤ 5 % of the rays stop short (this catches a semi-circle, which is cut through the centre)
   - no gap of off-circle rays wider than 25° (this catches a missing or replaced sector)
   - the disk is ≥ 92 % filled
   - the radius is between 100 and 900 m

Karbala takes about 13 seconds on two CPU cores. Large governorates are processed in 6,000 × 6,000-pixel tiles with an overlap wider than any pivot. Each candidate belongs to the tile its centre falls in, so none are counted twice. Anbar (72 tiles) takes about 75 seconds.

The output goes into `candidates/<Governorate>.json` (`fields`: `id, lon, lat, r_m, score`) and is listed in `candidates/index.json`. The governorate dropdown reads that list, and governorates without a file show as "not detected yet".

## Setup notes

- **OSM login** is OAuth 2 with PKCE (a "public" app, no client secret), with scopes `read_prefs` and `write_api`.
  - The redirect URI is `https://rawazrauf.github.io/iraq_pivot_mapper/`.
  - The client IDs are set in `SERVERS` in `index.html`. A client ID is meant to be public.
  - For the dev server, register an app at https://master.apis.dev.openstreetmap.org/oauth2/applications with the same settings and put its ID in `SERVERS.dev.client`.
- **The crop-map overlay** streams from `data.iraqfarmshealth.com`, so it shows only if that bucket's CORS rules allow `https://rawazrauf.github.io`. Without that, the tool works as usual and the overlay switches itself off.

## Files

| Path | What it is |
|---|---|
| `index.html` | The review tool. A single page with no backend. The duplicate-check and changeset code sits between the `CORE` markers. |
| `candidates/` | Candidates for each governorate, plus `index.json` |
| `tools/ipm_detect.py` | The detector |
| `tools/test_core.js` | Tests for batching, the duplicate check and the changeset XML. Extract the `CORE` block of `index.html` to `tools/core.js` before running them. |
| `tools/ipm_release.py` | Builds a release (GeoPackage, GeoJSON, FlatGeobuf, GeoParquet, CSV, checksums) from one Overpass export |
| `tools/ipm_compare.py` | Compares OSM today with a release: missing and changed ways, the changesets behind them, and an `.osc` restore file |
| `tools/overpass_fetch.py`, `tools/iraq_pivots.overpassql` | The Iraq-wide query, and a downloader that tries several Overpass servers |
| `tools/release_notes.py` | Writes the text of each monthly release |
| `.github/workflows/monthly-snapshot.yml` | The monthly snapshot job |
| `releases/` | Frozen releases and how to use them |
| `data/iraq_adm1_geoboundaries.geojson` | geoBoundaries ADM1 (CC BY 4.0), used only for ways on governorate borders |

## Changelog

See [CHANGELOG.md](CHANGELOG.md) for each version from 0.1.0 on, and for mapping milestones.

## Licence

The code is MIT (see `LICENSE`). The candidate data comes from the Iraq Farms Health crop map (CC BY 4.0).
