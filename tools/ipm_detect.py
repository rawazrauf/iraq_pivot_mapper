"""Iraq Pivot Mapper — full-circle pivot detection on the IFH 2025-26 crop map.
usage: python3 detect.py <crops.tif> <boundaries.geojson> <Governorate> <out.geojson>
"""
import sys, json, math
import numpy as np, cv2, rasterio, rasterio.errors
from rasterio.windows import from_bounds
from rasterio.features import rasterize
from shapely.geometry import shape, Point, mapping
from shapely import transform as _t
shp_tf=lambda f,g: _t(g, lambda c: np.c_[f(c[:,0],c[:,1])])
from pyproj import Transformer

tif, bnd, gov, out = sys.argv[1:5]
RMIN_M, RMAX_M = 100, 900          # pivot radius range on the ground (m)
N_ANG = 72
BG_MIN = float(__import__('os').environ.get('IPM_BG_MIN', '0'))

feat = [f for f in json.load(open(bnd))['features'] if f['properties']['name'] == gov][0]
to3857 = Transformer.from_crs(4326, 3857, always_xy=True).transform
to4326 = Transformer.from_crs(3857, 4326, always_xy=True).transform
poly = shp_tf(to3857, shape(feat['geometry']))

TILE, OVER = 6000, 260          # tile size and overlap in pixels (overlap > largest pivot diameter)
src = rasterio.open(tif)
full = from_bounds(*poly.bounds, transform=src.transform).round_offsets().round_lengths()
cands = []

def detect_tile(win, core):
    """detect full circles in one raster window; keep those whose centre lies in core (x0, y0, x1, y1 in EPSG:3857)"""
    a = src.read(1, window=win)
    T = src.window_transform(win)
    inside = rasterize([(poly, 1)], out_shape=a.shape, transform=T, dtype='uint8')
    # crop present in 2025-26: any class except "no crop" (24/124); not-cropland = 0
    mask = ((a > 0) & (a != 24) & (a != 124) & (inside == 1)).astype(np.uint8)
    if mask.sum() < 500:
        return None
    # fill pinholes (specks, odd pixels) so a pivot reads as one solid disk
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))

    lat0 = to4326(*(T * (a.shape[1] / 2, a.shape[0] / 2)))[1]
    px_m = T.a * math.cos(math.radians(lat0))     # ground metres per pixel
    rmin, rmax = RMIN_M / px_m, RMAX_M / px_m

    # fill small enclosed holes (fallow patches, specks) but never the gaps between pivots
    inv = (1 - mask).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(inv, connectivity=4)
    small = np.zeros(n, bool); small[1:] = st[1:, cv2.CC_STAT_AREA] < 0.15 * math.pi * (RMIN_M / 10) ** 2
    small[lab[0, 0]] = False
    mask[small[lab]] = 1
    del inv, lab
    dt = cv2.distanceTransform(mask, cv2.DIST_L2, 5)
    k = int(max(3, rmin)) | 1
    peaks = (dt == cv2.dilate(dt, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k)))) & (dt >= rmin * 0.8) & (dt <= rmax)
    ys, xs = np.nonzero(peaks)
    # split touching pivots: watershed from the distance-transform peaks
    from skimage.segmentation import watershed
    # one marker per disk: drop peaks lying inside the inscribed circle of a stronger peak
    from scipy.spatial import cKDTree
    o = np.argsort(-dt[ys, xs]); xs, ys = xs[o], ys[o]
    tree = cKDTree(np.c_[xs, ys]); dead = np.zeros(len(xs), bool)
    for i in range(len(xs)):
        if dead[i]:
            continue
        for j in tree.query_ball_point((xs[i], ys[i]), 0.75 * dt[ys[i], xs[i]]):
            if j > i:
                dead[j] = True
    xs, ys = xs[~dead], ys[~dead]
    markers = np.zeros(mask.shape, np.int32)
    markers[ys, xs] = np.arange(1, len(xs) + 1)
    markers = cv2.dilate(markers.astype(np.float32), np.ones((3, 3))).astype(np.int32)
    seg = watershed(-dt, markers, mask=mask.astype(bool))
    order = np.arange(len(xs))
    H, W = mask.shape
    angs = np.linspace(0, 2 * np.pi, N_ANG, endpoint=False)
    ca, sa = np.cos(angs), np.sin(angs)

    def edge_radii(cx, cy, rlim, own):
        """distance from (cx,cy) to first non-crop pixel along each ray (nan if none within rlim)"""
        steps = np.arange(1, rlim, 0.5)
        X = (cx + np.outer(ca, steps)).round().astype(int); Y = (cy + np.outer(sa, steps)).round().astype(int)
        ok = (X >= 0) & (X < W) & (Y >= 0) & (Y < H)
        v = np.zeros_like(X, dtype=np.uint8); v[ok] = (seg[Y[ok], X[ok]] == own)
        first0 = np.argmax(v == 0, axis=1)
        hit = v[np.arange(N_ANG), first0] == 0
        r = steps[first0].astype(float); r[~hit] = np.nan
        return r

    def fit_circle(x, y):
        A = np.c_[2 * x, 2 * y, np.ones_like(x)]
        c, *_ = np.linalg.lstsq(A, x**2 + y**2, rcond=None)
        return c[0], c[1], math.sqrt(c[2] + c[0]**2 + c[1]**2)

    taken = []
    for i in order:
        cx, cy = float(xs[i]), float(ys[i])
        if any((cx - tx)**2 + (cy - ty)**2 < tr**2 for tx, ty, tr in taken):
            continue
        r0 = dt[int(cy), int(cx)]
        own = seg[int(cy), int(cx)]
        if own == 0:
            continue
        ok = False
        for _ in range(3):                      # refine centre/radius from edge points
            re = edge_radii(cx, cy, r0 * 1.6, own)
            good = ~np.isnan(re)
            if good.sum() < N_ANG * 0.6:
                break
            med = np.nanmedian(re)
            inl = good & (np.abs(re - med) <= 0.12 * med)
            if inl.sum() < 8:
                break
            cx2, cy2, r2 = fit_circle(cx + ca[inl] * re[inl], cy + sa[inl] * re[inl])
            if not (0 <= cx2 < W and 0 <= cy2 < H):
                break
            cx, cy, r0 = cx2, cy2, r2
            ok = True
        if not ok or not (rmin <= r0 <= rmax):
            continue
        re = edge_radii(cx, cy, r0 * 1.6, own)
        good = ~np.isnan(re)
        frac_on = float(np.mean(good & (np.abs(re - r0) <= 0.10 * r0)))   # edge sits on the circle
        frac_short = float(np.mean(good & (re < 0.85 * r0)))              # bites / straight cuts (semi-circles)
        # outside ring: how much crop sits just beyond the edge (low = isolated circle)
        rr = np.arange(1.15, 1.35, 0.05) * r0
        X = (cx + np.outer(ca, rr)).round().astype(int); Y = (cy + np.outer(sa, rr)).round().astype(int)
        okk = (X >= 0) & (X < W) & (Y >= 0) & (Y < H)
        ring = mask[Y[okk], X[okk]].mean() if okk.any() else 1.0
        # disk fill
        yy, xx = np.ogrid[-int(r0):int(r0) + 1, -int(r0):int(r0) + 1]
        disk = xx**2 + yy**2 <= (r0 * 0.95)**2
        y0, x0 = int(cy) - int(r0), int(cx) - int(r0)
        if y0 < 0 or x0 < 0 or y0 + disk.shape[0] > H or x0 + disk.shape[1] > W:
            continue
        fill = float(mask[y0:y0 + disk.shape[0], x0:x0 + disk.shape[1]][disk].mean())
        on = good & (np.abs(re - r0) <= 0.10 * r0)
        off = np.r_[~on, ~on]                    # circular run of off-circle rays
        run = best = 0
        for v in off:
            run = run + 1 if v else 0; best = max(best, run)
        max_gap_deg = min(best, N_ANG) * 360 / N_ANG
        # necks to touching neighbours are narrow; a missing or replaced sector is a wide arc
        # the rim must mostly border non-crop ground: in a solid field mosaic, watershed lines can fake a round edge
        rb = np.arange(1.04, 1.13, 0.03) * r0
        Xb = (cx + np.outer(ca, rb)).round().astype(int); Yb = (cy + np.outer(sa, rb)).round().astype(int)
        okb = (Xb >= 0) & (Xb < W) & (Yb >= 0) & (Yb < H)
        vb = np.ones_like(Xb, dtype=np.uint8); vb[okb] = mask[Yb[okb], Xb[okb]]
        bg = float(np.mean((vb == 0).any(axis=1)))
        full = frac_on >= 0.85 and frac_short <= 0.05 and max_gap_deg <= 25 and fill >= 0.92 and ring <= 0.85 and bg >= BG_MIN
        if not full:
            continue
        taken.append((cx, cy, r0 * 1.1))
        X3857, Y3857 = T * (cx + 0.5, cy + 0.5)
        lon, lat = to4326(X3857, Y3857)
        if not poly.contains(Point(X3857, Y3857)):
            continue
        if not (core[0] <= X3857 < core[2] and core[1] <= Y3857 < core[3]):   # belongs to a neighbouring tile
            continue
        r_m = r0 * px_m
        # dominant class inside (for QA only; never written to OSM)
        sub = a[y0:y0 + disk.shape[0], x0:x0 + disk.shape[1]][disk]
        score = round(min(1, (frac_on - 0.85) / 0.15) * 0.6 + (fill - 0.92) / 0.08 * 0.4, 3)
        cands.append(dict(bg=round(bg, 3), gap_deg=max_gap_deg, lon=round(lon, 6), lat=round(lat, 6), r_m=round(r_m, 1), edge_on=round(frac_on, 3),
                          fill=round(fill, 3), ring=round(float(ring), 3), score=score))


    return px_m

px_m = 10.0
c0, r0_, W0, H0 = int(full.col_off), int(full.row_off), int(full.width), int(full.height)
tiles = [(x, y) for y in range(r0_, r0_ + H0, TILE) for x in range(c0, c0 + W0, TILE)]
for k, (x, y) in enumerate(tiles):
    w = min(TILE, c0 + W0 - x); h = min(TILE, r0_ + H0 - y)
    try:
        win = rasterio.windows.Window(x - OVER, y - OVER, w + 2 * OVER, h + 2 * OVER).intersection(rasterio.windows.Window(0, 0, src.width, src.height))
    except rasterio.errors.WindowError:     # tile lies outside the crop map (e.g. past Iraq's southern edge)
        continue
    X0, Y1 = src.transform * (x, y); X1, Y0 = src.transform * (x + w, y + h)
    if not poly.intersects(__import__('shapely').geometry.box(X0, Y0, X1, Y1)):
        continue
    n0 = len(cands)
    px_m = detect_tile(win, (X0, Y0, X1, Y1)) or px_m
    print(f"tile {k + 1}/{len(tiles)}: +{len(cands) - n0}", flush=True)

features = [dict(type='Feature', geometry=dict(type='Point', coordinates=[c['lon'], c['lat']]),
                 properties={**{k: v for k, v in c.items() if k not in ('lon', 'lat')}, 'id': f"{gov[:3].upper()}-{i+1:05d}", 'governorate': gov})
            for i, c in enumerate(sorted(cands, key=lambda c: (-c['lat'], c['lon'])))]
json.dump(dict(type='FeatureCollection', features=features,
               metadata=dict(source='Iraq Farms Health crop map 2025-26, release crops-2026-complete (iraq_crops_10m.tif)',
                             licence='CC BY 4.0', px_m=round(px_m, 2))), open(out, 'w'))
print(f"{gov}: {len(features)} full-circle candidates; window {H0}x{W0} in {len(tiles)} tiles; px {px_m:.2f} m")
