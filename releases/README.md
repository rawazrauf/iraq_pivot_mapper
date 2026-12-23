# Frozen releases of Iraq's centre-pivot farmland

OpenStreetMap changes every minute. Each release here is a fixed snapshot of every `irrigation=pivot` way in Iraq, taken from one Overpass export at one moment. It never changes after publishing. Use it for two things:

- **Research.** Quote a release, not live OSM, when a number has to stay checkable. Cite the release name, its snapshot time and the SHA-256 of the file you used.
- **Repair.** If pivots are deleted, retagged or redrawn in OSM, compare OSM today with the release to find each damaged way and the changeset that changed it. Then restore it, see [Restore after damage](#restore-after-damage).

| Release | Snapshot (`osm_base`, UTC) | Pivots | Donums | Folder |
|---|---|---:|---:|---|
| [`pivots-2026-first-pass`](https://github.com/rawazrauf/iraq_pivot_mapper/releases/tag/pivots-2026-first-pass) | 2026-12-15T18:23:36Z | 9,580 | 777,349 | [`pivots-2026-first-pass/`](pivots-2026-first-pass/) |

## What a release contains

| File | Contents |
|---|---|
| `iraq_pivots_<stamp>.gpkg` | Polygons, EPSG:4326, layer `pivots`. Open in QGIS. |
| `iraq_pivots_<stamp>.geojson` | The same polygons as GeoJSON |
| `iraq_pivots_<stamp>.fgb`, `.parquet` | The same polygons as FlatGeobuf and GeoParquet (monthly snapshots only) |
| `iraq_pivots_<stamp>.csv` | One row per way, with centroid `lat`/`lon` instead of geometry |
| `iraq_pivots_<stamp>_governorates.csv` | Pivots, hectares and donums by governorate |
| `iraq_pivots_<stamp>_overpass.json.zip` | The Overpass export as downloaded, with node IDs, for restores |
| `manifest.json` | Snapshot time, counts and totals |
| `assets_sha256.txt` | SHA-256 of the five data files |

The fields in the GeoPackage, GeoJSON and CSV are:

| Field | Meaning |
|---|---|
| `osm_id`, `osm_version`, `changeset`, `timestamp`, `user` | The way's ID and its state at the snapshot |
| `governorate`, `iso3166_2` | The OSM governorate (admin_level 4) the way lies in. A way that touches two goes to the one whose geoBoundaries ADM1 polygon holds its centroid. |
| `governorates_all` | Every OSM governorate the way touches, separated by `;` |
| `landuse`, `irrigation` | Always `farmland` and `pivot` for this project's ways. Older ways by other mappers may differ. |
| `other_tags` | Any other tags on the way, as JSON. For example, some older ways have `crop=wheat`. |
| `nodes` | Distinct nodes in the outline. The tool draws 32, as iD's circularise does. |
| `area_m2`, `area_ha`, `donums` | Geodesic area on WGS84. 1 Iraqi donum = 2,500 m². |
| `radius_m` | Radius of a circle with the same area |
| `lat`, `lon` | Centroid |

Areas are the mapped 32-node outlines, about 0.6 % smaller than a true circle of the same radius.

## Make a release

1. Run this in [overpass-turbo.eu](https://overpass-turbo.eu) and use **Export → raw OSM data**. The result is about 35 MB.

   ```
   [out:json][timeout:900][maxsize:2000000000];
   area["ISO3166-1"="IQ"][admin_level=2]->.iq;
   area["ISO3166-2"~"^IQ-"][admin_level=4]->.govs;
   foreach.govs->.g(
     .g out tags;
     way["irrigation"="pivot"](area.g);
     out ids;
   );
   way["irrigation"="pivot"](area.iq);
   out meta geom;
   ```

   `boundaries.geojson` is the geoBoundaries ADM1 file from the Iraq Farms Health crop map release (field `name`). It only decides ways on governorate borders and can be left out.

   For each governorate, the query outputs the governorate's tags and then the IDs of the pivots inside it. After that it outputs every pivot in Iraq in full. A governorate without an `ISO3166-2` tag is not listed, and its ways come out as `unassigned`.

2. Build the files:

   ```bash
   python3 tools/ipm_release.py export.json releases/<name>/ boundaries.geojson
   ```

3. Commit the folder. The commit hash pins the files, and the SHA-256 list lets anyone check a copy.

4. Optionally, attach the five data files to a GitHub release with the same name, using the GitHub website: **Releases → Draft a new release**, create the tag, then drop in the files.

## Monthly snapshots

[`.github/workflows/monthly-snapshot.yml`](../.github/workflows/monthly-snapshot.yml) runs on the 1st of every month at 03:17 UTC, and also whenever you press **Run workflow** under *Actions → Monthly pivot snapshot*. It:

1. Downloads the export with [`tools/iraq_pivots.overpassql`](../tools/iraq_pivots.overpassql), the query above, trying three Overpass servers in turn. It stops if fewer than 100 pivots come back, so an outage can't publish an empty snapshot.
2. Builds the files with `ipm_release.py` and fixed names (`iraq_pivots.*`, adding FlatGeobuf and GeoParquet), so that `releases/latest/download/iraq_pivots.fgb` always works.
3. Compares the result with the previous release (or `pivots-2026-first-pass`, for the first run) using `ipm_compare.py --trusted Rawaz`.
4. Publishes a release named `pivots-YYYY-MM-DD` and marks it as latest. The release adds `compare_report.csv`, `restore_deleted.osc` and `missing_ways.overpassql` to the data files.
5. Opens a GitHub issue if any way is missing, or was changed by someone not listed in `TRUSTED_USERS` at the top of the workflow.

The monthly files are release assets, not commits, so the repository doesn't grow each month. The fixed release `pivots-2026-first-pass` and its folder here stay as they are.

## Check a download

Download the five files from the release page, or take them from the release folder in this repository. Then run this where they are, with that release's `assets_sha256.txt` beside them:

```bash
sha256sum -c assets_sha256.txt      # on macOS: shasum -a 256 -c assets_sha256.txt
```

Every line should end in `OK`.

## Restore after damage

1. Run the query from [Make a release](#make-a-release) again and save the export.
2. Compare it with the release:

   ```bash
   python3 tools/ipm_compare.py releases/<name>/iraq_pivots_<stamp>.geojson today.json compare_out/
   ```

3. Read `compare_out/summary.txt` and `report.csv`. Each way in the release ends up in one of these groups:
   - **missing:** the way was deleted, or it lost its pivot tags. Run `missing_ways.overpassql` to tell which.
   - **changed:** its tags or outline differ from the release. `report.csv` gives the changeset that did it.
   - **edited, same tags and outline:** a harmless edit, such as a node moved back into place.

   New ways added since the release are counted but not judged.
4. Undo the damage:
   - **Whole changesets of vandalism:** revert them with JOSM's Reverter plugin, or ask the Data Working Group. That keeps the original way IDs and history.
   - **Ways that were deleted and can't be reverted:** open `restore_deleted.osc` in JOSM. It re-creates them from the release with their tags and outlines, under new IDs. Check each one against EOX 2025 before uploading.
   - **Tags removed or changed:** fix them in iD or JOSM from the values in `report.csv`.

Use a changeset comment that names the release, for example `Restore centre pivots from Iraq Pivot Mapper release pivots-2026-first-pass after changeset 123456789 #IraqPivots`.

## Licence

The data come from OpenStreetMap and are © OpenStreetMap contributors, available under the [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/). If you publish a derived database, it must also be under the ODbL. Maps and figures made from it need the attribution "© OpenStreetMap contributors".
