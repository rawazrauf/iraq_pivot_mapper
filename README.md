# Iraq Pivot Mapper

Maps full-circle centre-pivot irrigated farmland across Iraq to OpenStreetMap, one governorate at a time. Candidates come from the Iraq Farms Health 2025–26 crop map and are reviewed over EOxCloudless 2025, with duplicate checks against live OSM. #IraqPivots

**Tool:** https://rawazrauf.github.io/iraq_pivot_mapper/

## Status

| Governorate | Candidates | Detected | Mapped |
|---|---:|---|---|
| Karbala | 2,122 | 13 Dec 2026 | in progress |
| The other 18 | — | not yet | — |

## Mapping rules

- **Full circles only.** Semi-circles, three-quarter circles and other partial pivots are not mapped.
- **Tags:** `landuse=farmland` + `irrigation=pivot`. Crop type is never tagged.
- **When the sources disagree, the 2025–26 crop map wins.** A circle the crop map shows is mapped even if EOX 2025 looks different. A field the crop map marks "no crop" is skipped.
- **Geometry:** a 20-node circle, as iD's circularise makes it (no arc over 20°), not a dense polygon.
- **No duplicates:** every candidate is checked against existing OSM areas and pivot nodes, including circles that are slightly smaller or larger.
- **Small changesets:** each changeset covers at most about 7.5 × 9 km and holds at most 100 circles, so it doesn't swamp the history view in iD.

## Sources

- **Candidates:** the Iraq Farms Health crop map 2025–26, release [`crops-2026-complete`](https://github.com/rawazrauf/iraq-farms-health/releases/tag/crops-2026-complete) (`iraq_crops_10m.tif`), CC BY 4.0. Credit: ESA WorldCereal system, run by Iraq Farms Health on Copernicus Data Space; contains modified Copernicus Sentinel data 2025–2026.
- **Review imagery:** EOxCloudless 2025 (EOxCloudless 2024 as a fallback). Credit: EOxCloudless https://cloudless.eox.at by EOX IT Services GmbH (Contains modified Copernicus Sentinel data 2025).

## Using the tool

1. Open the tool and log in to OSM.
2. Choose a governorate. The tool opens the first unfinished batch and checks it against OSM.
3. Decide each candidate. Duplicates are skipped for you, and flagged ones need **C** to create them anyway.
4. Press **U** to upload the batch as one changeset. The tool re-checks against live OSM first, then moves to the next batch.

Progress is saved in your browser for each server and governorate. **Export progress** backs it up or moves it to another browser.

To test against the OSM dev server, open the tool with [`?dev`](https://rawazrauf.github.io/iraq_pivot_mapper/?dev). The dev login stays disabled until a dev-server client ID is added.

### Keys

| Key | Action |
|---|---|
| `A` / `Enter` | Accept |
| `X` | Reject |
| `S` | Skip for now |
| `C` | Create a flagged candidate anyway |
| Arrow keys | Move the circle 5 m (`Shift`: 25 m) |
| `+` / `−` | Change the radius by 2 % |
| `Z` | Undo |
| `[` / `]` | Previous / next candidate |
| `U` | Upload the batch |

### What the duplicate check does

When a batch opens, the tool makes one `/api/0.6/map` call for the batch area. Each candidate is checked against the areas it finds (`landuse`, `natural`, `irrigation` and `leisure`; ways and multipolygons) and against `irrigation=pivot` nodes:

| What's already in OSM | What the tool does |
|---|---|
| Pivot area or node at the same place: centre within 25 % of the radius and size ratio 0.8–1.25, or ≥ 50 % overlap | Skips it automatically as a duplicate |
| A round area (roundness ≥ 0.85) with the same centre and size but no pivot tag | Adds `irrigation=pivot` (and `landuse=farmland` if missing) to the existing area |
| An existing area covering ≥ 90 % of the circle | Flags it ("inside an existing area") |
| An existing area covering 10–90 % of the circle | Flags it ("overlaps") |
| A farmland or pivot multipolygon that can't be read whole | Flags it |
| Nothing nearby | New circle |

Just before upload, the batch is checked again against live OSM. Candidates that have become duplicates are dropped, and ones that changed are sent back to the queue.

### Changeset tags

| Tag | Value |
|---|---|
| `comment` | Add centre-pivot irrigated farmland (full circles) in &lt;Governorate&gt; Governorate, Iraq #IraqPivots |
| `hashtags` | `#IraqPivots` |
| `source` | `Iraq Farms Health crop map 2025-26;EOxCloudless 2025` |
| `imagery_used` | `EOxCloudless 2025` |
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

Karbala takes about 13 seconds on two CPU cores. The large western and southern governorates (Anbar, Muthanna, Najaf) will be processed in chunks.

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

## Licence

The code is MIT (see `LICENSE`). The candidate data comes from the Iraq Farms Health crop map (CC BY 4.0).
