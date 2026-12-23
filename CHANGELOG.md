# Changelog

All notable changes to Iraq Pivot Mapper. Newest first. Dates are UTC.
The tool's version shows in the panel header and in each changeset's `created_by` tag.

## 0.7.3 · 2026-12-15

### Changed
- The governorate list shows "0 candidates" for governorates where detection found nothing (Duhok, Halabja), instead of "not detected yet".

## 0.7.2 · 2026-12-14

### Fixed
- When no new candidates are left, **Next ▶** brings back the candidates you skipped, with a banner saying how many. Before, it said "every candidate has a decision" even though skipped ones still counted as not done (Najaf: 1,412 / 1,629 done with 217 skipped).

## 0.7.1 · 2026-12-14

### Fixed
- **Next ▶ at the end of a finished batch** jumps to the next batch that still has undecided candidates, wrapping round to the start of the governorate. Before, it did nothing.
- A batch whose remaining candidates all turn out to be already in OSM or not visible on EOX 2025 is passed over automatically.

## 0.7.0 · 2026-12-14

### Changed
- **Finished batches upload automatically.** When the last candidate of a batch is decided, the batch is re-checked against live OSM, uploaded as one changeset, and the next batch opens.
- The upload button counts **every accepted circle waiting in the governorate**, not just the batch on screen. On a phone it reads "Upload (n waiting)".

### Added
- An **upload banner**: "Uploading…", then a green "✓ Uploaded … · changeset …" with a link to the changeset, or a red failure message. On failure, the accepted circles are kept.
- **Upload all waiting**: uploads every batch that has accepted circles, one changeset per batch.

### Fixed
- In v0.6.2 the counter dropped to 0 when a batch changed, so it looked as if circles had been uploaded when they were still waiting. 242 circles waiting this way in Anbar were uploaded with **Upload all waiting** (45 changesets).

## 0.6.3 · 2026-12-14

### Fixed
- **OSM login on iPhone Safari.** The login now starts as soon as the page loads (it no longer waits for the map), and a login completed in one tab is picked up by every other open tab of the tool.

### Added
- The version number shows in the panel header.

## 0.6.2 · 2026-12-14

### Fixed
- A fully reviewed batch no longer blocks review: the tool moves on to the next unreviewed batch even when accepted circles are waiting. (This introduced the counter problem fixed in 0.7.0.)

### Added
- On a phone, the bottom bar shows the login status, and its orange button becomes **Log in to OSM** when logged out.
- Clearer login errors: "OSM did not accept the login" and "Could not reach OSM".

## 0.6.1 · 2026-12-14

### Fixed
- The login handshake (PKCE verifier and state) is kept in `localStorage`, so it survives Safari returning from OSM in another tab.

## 0.6.0 · 2026-12-14

### Added
- **Phone layout.** The map fills the screen, and a fixed bottom bar holds Reject / Skip / Accept, Undo, Upload, move (← ↑ ↓ →), size (− +), Prev / Next and **Panel**, which opens login, the governorate list and batch controls. Desktop and iPad layouts are unchanged.

## 0.5.1 · 2026-12-14

### Added
- **Anbar candidates:** 3,756 full circles.
- **Batch here (B):** opens the unfinished batch nearest the map centre.
- **Tiled detection** for large governorates: 6,000 × 6,000-pixel tiles with an overlap wider than any pivot, and each candidate kept only by the tile its centre falls in. Re-running Karbala gave 2,121 candidates against the original 2,122.

## 0.5.0 · 2026-12-14

### Changed
- **Batches are capped at 30 circles** (was 100). At 33 elements per circle that's about 990 elements per changeset, under the 1,000 created elements at which OSMCha flags a changeset as a "possible import".

## 0.4.0 · 2026-12-14

### Added
- A **fit score** on each card: the overlap of the existing outline and the new circle divided by their combined area.
- **"Existing outline is poor"**: the same field already drawn as one simple way with a fit under 85 %, whether it's pivot-tagged or not. Accept is disabled, so no duplicate gets drawn on top.
- **Replace outline (G).** The tool keeps the way's ID, history and tags, gives it the new circle, adds `irrigation=pivot` (and `landuse=farmland` if there's no landuse), and deletes the old nodes with `if-unused`. It refuses, and sends you to iD, if an old node is shared with another way, belongs to a relation or carries tags, or if the way is a relation member. Changeset comments mention redrawn outlines.
- An **Open in iD** link on every card, with EOX 2025 set as the custom background.

### Changed
- A pivot-tagged area is skipped as a duplicate only when it fits well (85 % or more). One that's 15 % larger or smaller now appears as a poor outline.

## 0.3.0 · 2026-12-13

### Changed
- **Circles use iD's circularise vertex count** (iD 2.40 and later): segments of about 4 m, kept between 12 and 32 vertices. Every pivot-sized circle gets 32 nodes, which shows as 33 references because the closed way repeats its first node. 0.1–0.2 used 20 nodes.

## 0.2.3 · 2026-12-13

### Changed
- **EOX is credited first in every changeset:** `source=EOX Sentinel-2 Cloudless 2025;Iraq Farms Health crop map 2025-26` and `imagery_used=EOX Sentinel-2 Cloudless 2025`.

### Added
- `source:imagery` with EOX's full attribution: "EOxCloudless https://cloudless.eox.at by EOX IT Services GmbH (Contains modified Copernicus Sentinel data 2025)".

## 0.2.2 · 2026-12-13

### Fixed
- A failed login no longer stops the page loading.

## 0.2.1 · 2026-12-13

### Added
- **◀ Batch / Batch ▶** navigation.
- On load, the tool reopens the batch that still has accepted circles.
- The panel says when accepted circles are waiting in another batch.
- OSM login errors are shown on screen.

## 0.2.0 · 2026-12-13

### Changed
- **A pivot must show on both sources.** It's mapped only if the circle appears on the Iraq Farms Health 2025–26 crop map *and* on EOX Sentinel-2 Cloudless 2025, so anyone can check it against imagery they can open. This replaced the first rule, under which the crop map alone decided.

### Added
- An **EOX 2025 visibility check** in the browser. It reads the EOX zoom-14 tiles and compares bands just inside and just outside the circle in 72 directions. Under 35 % of the rim is "not visible" (set aside automatically), 35–60 % is "faint", 60 % and over is "visible".
- A `note` changeset tag stating the both-sources rule.

## 0.1.0 · 2026-12-13

### Added
- **Review tool** (`index.html`, a single page with no backend, published on GitHub Pages):
  - governorate dropdown;
  - EOX 2025 and 2024 imagery, an optional crop-map overlay, and existing OSM areas;
  - keyboard review (accept, reject, skip, undo, move, resize);
  - progress saved in the browser, with export and import;
  - OSM OAuth 2 login with PKCE, using a public client and no secret.
- **Duplicate check against live OSM:** one `/api/0.6/map` call per batch, and again just before upload.
  - Pivots already mapped are skipped automatically.
  - An existing round area without the pivot tag gets the tag added.
  - Circles inside or overlapping other landuse are flagged; **C** creates one anyway.
- **Spatial batches:** one changeset each, at most about 7.5 × 9 km and 100 circles.
- **Changeset tags:** `#IraqPivots`, `source`, `imagery_used`, `source:crop_map`, `created_by`, `host`.
- **Detector** (`tools/ipm_detect.py`): full circles on the 2025–26 crop map.
  - Candidates come from a crop mask (excluding "no crop") with distance-transform seeds and watershed splitting of touching pivots.
  - A circle is fitted to 72 edge rays per candidate.
  - Semi-circles and other partial pivots are rejected by a short-ray test and a gap test.
- **Karbala candidates:** 2,122.
- README and MIT licence.

## Mapping progress

| Date | Milestone |
|---|---|
| 2026-12-13 | First uploads (Karbala), using v0.2.x |
| 2026-12-14 | **Karbala done:** 1,724 `irrigation=pivot` ways in OSM, checked with Overpass (all closed and circular, none overlapping). 427 candidates that don't show on EOX 2025 are left for EOX 2026. |
| 2026-12-14 | OSM diary entry published: <https://www.openstreetmap.org/user/Rawaz/diary/409817> |
| 2026-12-14 | Anbar mapping started (iPad, then iPhone) |
| 2026-12-14 | **Anbar done:** every one of the 3,756 candidates has a decision. Overpass check: 3,369 `irrigation=pivot` ways, all closed and circular. 3 duplicate pairs from mapping in May 2026 were removed, leaving 3,366. Tool changesets: 356, at most 28 circles each, with boxes up to 8.0 × 9.3 km. 132 candidates that don't show on EOX 2025 are left for EOX 2026. |
| 2026-12-14 | Najaf candidates published: 1,629 full circles (25 tiles, 28 s) |
| 2026-12-14 | **Najaf done:** Overpass check found 951 `irrigation=pivot` ways, all created with the tool (32 nodes, closed, circular), with no overlaps. 119 changesets, at most 23 circles each, with boxes up to 7.9 × 9.2 km. 950 of the 1,629 candidates are covered. 361 that don't show on EOX 2025 are left for EOX 2026, and the rest were rejected. |
| 2026-12-14 | Muthanna candidates published: 1,097 full circles (25 tiles, 36 s) |
| 2026-12-15 | **Muthanna done:** Overpass check found 764 `irrigation=pivot` ways, all closed and circular, with no overlaps (760 with 32 nodes). 117 changesets, at most 24 circles each, with boxes up to 7.6 × 8.6 km. 764 of the 1,097 candidates are covered. The rest are rejected or don't show on EOX 2025. |
| 2026-12-15 | Basra candidates published: only 2. Under 2 % of Basra carries a 2025–26 crop on the crop map, and the crop map stops at 29.54°N, south of which there's no data. The detector now skips tiles that fall outside the crop map. |
| 2026-12-15 | **Basra done:** 1 `irrigation=pivot` way (BAS-00002, 32 nodes, changeset 193316250). A second, patchy barley circle near 30.527°N 46.913°E shows on both sources but was missed by the detector, and is left for manual mapping. |
| 2026-12-15 | Babil (5), Qadisiyah (53) and Dhi Qar (3) candidates published. These are river-valley governorates with few winter-crop pivots on the crop map. |
| 2026-12-15 | **Babil and Dhi Qar done: 0 pivots.** All 8 candidates were rejected on EOX 2025: blocks of orchard and small plots that happen to look round on the crop map (for example BAB-00005 inside an orchard, and DHI-00003 with no field edge), not centre pivots. |
| 2026-12-15 | **Qadisiyah done:** 21 `irrigation=pivot` ways in OSM's Qadisiyah, all 32 nodes, no overlaps, 6 changesets (largest 11 circles). 18 come from the 53 Qadisiyah candidates; the other 35 were rejected. The remaining 3 (NAJ-01489, NAJ-01491, NAJ-01518) were mapped from the Najaf list, since geoBoundaries and OSM draw the Najaf–Qadisiyah border differently. |
| 2026-12-15 | Wasit (11) and Maysan (5) candidates published, completing the south. |
| 2026-12-15 | **Wasit done: 0 pivots.** None of the 11 candidates shows a pivot on EOX 2025. Blurry fields like WAS-00009 can still score as "visible" on the EOX rim check, so that check only screens out the obvious cases; the final call is made by eye. |
| 2026-12-15 | **Maysan done:** 1 `irrigation=pivot` way (MAY-00003, way 1594558134, 32 nodes, changeset 193317640), east of the Buzurgan oil field. The other 4 were rejected, including MAY-00005 inside the `natural=water` marsh area (way 24792484). **All of southern Iraq is now done:** Karbala, Anbar, Najaf, Muthanna, Basra, Babil, Qadisiyah, Dhi Qar, Wasit and Maysan. |
| 2026-12-15 | Salah ad-Din candidates published: 2,617, the first governorate north of Anbar. |
| 2026-12-15 | README: new "Area mapped" table in Iraqi donums by governorate. The 10 southern governorates total 6,828 pivots covering 603,656 donums (about 151,000 ha). |
| 2026-12-15 | Candidates published for the last 8 governorates: Nineveh 32, Diyala 30, Kirkuk 9, Erbil 6, Sulaymaniyah 5, Baghdad 2, Duhok 0, Halabja 0. Every governorate has now been through detection. In the north most land is cropped (Kirkuk 60 %, Nineveh 42 % on the crop map), so a pivot seldom stands out against the fields around it. The detector needs that contrast, so these low counts may undercount real pivots. |
| 2026-12-15 | **Nineveh done:** 12 `irrigation=pivot` ways (NIN-00007, 10–13, 15–17, 21, 23–25), all 32 nodes, no overlaps, 1,011 donums. They are grouped south of Sinjar. The other 20 candidates were rejected or skipped. |
| 2026-12-15 | **Salah ad-Din done:** 2,601 `irrigation=pivot` ways covering 162,219 donums. About 1,645 were added today; the rest were already in OSM from earlier work (May and October 2026) or from other mappers. The audit found 27 duplicate outlines stacked in 23 places, all from May 2026, and they were deleted. 198 May ways still carry `crop=wheat`. Salah ad-Din's pivots are smaller than the south's: 62 donums on average against 88. |
| 2026-12-15 | **Diyala done:** 13 `irrigation=pivot` ways covering 1,523 donums, all 32 nodes, no overlaps. 10 are east of Al-Adhaim and 3 west of Mandali. These are large pivots, about 117 donums each. The other 17 candidates were rejected or skipped, most of them patchworks of rainfed plots. |
| 2026-12-15 | **Kirkuk done:** 5 `irrigation=pivot` ways covering 299 donums, with no overlaps. 3 are new (KIR-00003, KIR-00008, KIR-00009, all 32 nodes). The other 2 near Altun Kupri date from May 2026 and also carry `area=yes` and `irrigated=yes`. The remaining 6 candidates were rejected or skipped. |
| 2026-12-15 | **Erbil done:** 1 `irrigation=pivot` way (ERB-00001, way 1594686850, 32 nodes), a small pivot of 18 donums south-east of Erbil city. The other 5 candidates were rejected or skipped. Most were rainfed plots already mapped in OSM that happen to fill a round area, such as ERB-00002. |
| 2026-12-15 | **Sulaymaniyah done: 0 pivots.** None of the 5 candidates is a pivot on EOX 2025. They are eroded hill country and rainfed plots that look round on the crop map, such as SUL-00003. |
| 2026-12-15 | **Baghdad done: 0 pivots.** Both candidates were orchards and plots, such as BAG-00001. Duhok and Halabja had no candidates. |
| 2026-12-15 | **First pass complete:** all 19 governorates reviewed. 9,460 `irrigation=pivot` ways are in OSM, covering 768,726 donums (about 192,000 ha). |
| 2026-12-15 | Frozen releases: `releases/README.md`, `tools/ipm_release.py` (one Overpass export → GeoPackage, GeoJSON, CSV, table by governorate, checksums) and `tools/ipm_compare.py` (OSM today against a release → missing and changed ways, the changesets behind them, and an `.osc` to re-create deleted ways). |
| 2026-12-15 | **Release `pivots-2026-first-pass`:** OSM snapshot at 2026-12-15T18:23:36Z, 9,580 pivots, 777,349 donums (194,337 ha). It contains no duplicates and no unclosed ways. In `releases/pivots-2026-first-pass/`, with SHA-256 checksums. |
| 2026-12-15 | GitHub release [`pivots-2026-first-pass`](https://github.com/rawazrauf/iraq_pivot_mapper/releases/tag/pivots-2026-first-pass) published, with the tag on `2a65a95`. The SHA-256 GitHub reports for each of the five attached files matches `assets_sha256.txt`. |
| 2026-12-15 | README: summary table image (`docs/images/iraq-pivots-table.png`) at the top of "Area mapped". The pivots cover about 1,943 km², 0.44 % of Iraq's land. |
| 2026-12-16 | README: "Pivots in OSM over time", an annotated ohsome (HeiGIT) chart with a link to the live chart. Iraq had 7 pivots in OSM before 2026 and 9,580 in December 2026, which matches the release. |
| 2026-12-23 | Monthly snapshots: a GitHub Actions workflow (`monthly-snapshot.yml`) publishes `pivots-YYYY-MM-DD` releases with stable `releases/latest/download/iraq_pivots.*` links, adds FlatGeobuf and GeoParquet, compares each month with the previous one, and opens an issue when pivots go missing or are changed by others. New files: `tools/overpass_fetch.py`, `tools/iraq_pivots.overpassql`, `tools/release_notes.py`, and `data/iraq_adm1_geoboundaries.geojson` (geoBoundaries ADM1, CC BY 4.0, for ways on governorate borders). |
