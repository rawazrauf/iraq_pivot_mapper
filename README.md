# Iraq Pivot Mapper

Maps full-circle centre-pivot irrigated farmland in Iraq to OpenStreetMap, one governorate at a time.

- **Candidates** come from the Iraq Farms Health 2025–26 crop map (release `crops-2026-complete`, `iraq_crops_10m.tif`). Only pixels with a crop count. "No crop" and not-cropland pixels are excluded, so when the two sources disagree the 2025–26 crop map decides.
- **Imagery for review:** EOxCloudless 2025 (EOX 2024 is available as a fallback).
- **Tags:** `landuse=farmland` + `irrigation=pivot`. No `crop=*`.
- **Geometry:** a 20-node circle, matching iD's circularise (no arc over 20°).

## Detection (`tools/ipm_detect.py`)

```
python3 tools/ipm_detect.py iraq_crops_10m.tif boundaries.geojson Karbala out.geojson
```

1. Make a mask of cropped pixels, fill small holes, and run a distance transform.
2. Take one seed point per disk, then split touching pivots with a watershed.
3. Cast 72 rays from each seed and fit a circle to where they hit the edge.
4. A candidate is kept only if all of these hold:
   - ≥ 85 % of the rays reach the edge within ±10 % of the radius
   - ≤ 5 % of the rays stop short (this catches a cut through the centre, i.e. a semi-circle)
   - no gap of off-circle rays wider than 25° (this catches a missing or replaced sector)
   - the disk is ≥ 92 % filled
   - the radius is between 100 and 900 m

Then convert to `candidates/<Governorate>.json` (fields `id, lon, lat, r_m, score`) and add it to `candidates/index.json`.

## Review tool (`index.html`)

**Batches.** Candidates are grouped on a 0.08° grid, and any cell with more than 100 candidates is split by quadtree. Each batch becomes one changeset, so a changeset covers at most about 7.5 × 9 km and holds at most 100 circles. That keeps changeset boxes small in the history view.

**Duplicate check.** When a batch opens, the tool makes one `/api/0.6/map` call. Each candidate is checked against the areas it finds (`landuse`, `natural`, `irrigation`, `leisure`; ways and multipolygons) and against `irrigation=pivot` nodes:

| What's already in OSM | What the tool does |
|---|---|
| Pivot area or node at the same place: centre within 25 % of the radius and size ratio 0.8–1.25, or ≥ 50 % overlap | Skips it automatically as a duplicate |
| A round area (roundness ≥ 0.85) with the same centre and size but no pivot tag | Adds `irrigation=pivot` (and `landuse=farmland` if missing) to the existing area |
| An existing area covering ≥ 90 % of the circle | Flags it ("inside an existing area") |
| An existing area covering 10–90 % of the circle | Flags it ("overlaps") |
| A farmland or pivot multipolygon that can't be read whole | Flags it |
| Nothing nearby | New circle |

Press **C** to create a flagged candidate anyway.

**Live re-check.** Just before upload, the tool re-checks the batch against live OSM. Candidates that have become duplicates are dropped, and ones that changed are sent back to the queue.

**Progress** is saved in the browser per server and governorate. Use **Export progress** to back it up or move it to another browser.

### Setup

1. Register an OAuth 2 application at https://www.openstreetmap.org/oauth2/applications:
   - redirect URI: the exact page URL
   - scopes: `read_prefs` and `write_api`
   - leave **Confidential** unticked
2. Paste the client ID into `SERVERS.live.client` in `index.html`.
3. For testing, do the same on https://master.apis.dev.openstreetmap.org, paste that ID into `SERVERS.dev.client`, and open the page with `?dev`.
4. Publish with GitHub Pages.
5. The crop-map overlay streams from `data.iraqfarmshealth.com`, so the R2 bucket's CORS rules must allow this page's origin. Alternatively, host the tool under `iraqfarmshealth.com/pivots/`.

### Keys

| Key | Action |
|---|---|
| `A` / `Enter` | Accept |
| `X` | Reject |
| `S` | Skip |
| `C` | Create anyway (flagged candidates) |
| Arrow keys | Move the circle 5 m (`Shift`: 25 m) |
| `+` / `−` | Change the radius by 2 % |
| `Z` | Undo |
| `[` / `]` | Previous / next candidate |
| `U` | Upload the batch |

## Changeset tags

| Tag | Value |
|---|---|
| `comment` | Add centre-pivot irrigated farmland (full circles) in &lt;Governorate&gt; Governorate, Iraq #IraqPivots |
| `hashtags` | `#IraqPivots` |
| `source` | `Iraq Farms Health crop map 2025-26;EOxCloudless 2025` |
| `imagery_used` | `EOxCloudless 2025` |
| `source:crop_map` | the release |
| `created_by` | the tool version |
