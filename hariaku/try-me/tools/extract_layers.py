#!/usr/bin/env python3
"""Build Try Me layers from the approved Magnific outputs (local, zero-credit).

  python -I tools/extract_layers.py SRC_DIR [WORK_DIR]

SRC_DIR holds master.png, hijab-01.png, hijab-02.png, top-01.png, top-02.png, bottom-01.png, bottom-02.png
(1696x2528, all generated from the same master; measured drift < 1 px, so no warp is applied).
Needs: numpy, opencv-python-headless, pillow, rembg (person silhouette, runs locally).

How a garment mask is made (reviewed per garment, see ASSET_MANIFEST.md):
  1. dE   = Lab colour difference between edit and master (blurred).  Re-render noise is dE < ~9.
  2. core = dE > T, minus "shadow" pixels (darker but same chroma), inside the category's region.
  3. clean: open/close, keep the main connected mass, fill small holes inside the person silhouette.
  4. explicit exclusions from master landmarks: both hands (base layer shows through), the face
     opening (hijab), the visible shoes (bottoms).
  5. outer edges follow the edit's person matte (rembg isnet), inner edges get a 1 px feather.
  6. the darkening the garment casts nearby (hijab on the top, top hem on the trousers, skirt on the
     floor) is kept as a separate soft black shadow with alpha = 1 - (edit/master luminance).
Output canvas: crop x 5..1690 (1685x2528, exact 2:3) then resize to 1360x2040, premultiplied.
"""
import os, re, sys
import cv2
import numpy as np
from PIL import Image

W0, H0 = 1696, 2528
CROP_X = (5, 1690)
OUT = (1360, 2040)

# Landmarks measured on the approved master v3 (s7hckn2l8e), full-res pixels.
HANDS = [(480, 1290, 600, 1525), (1095, 1290, 1220, 1515)]   # x0, y0, x1, y1
FACE = ((852, 348), (104, 128))                               # ellipse centre, semi-axes
HEAD_BOX = (680, 140, 1020, 470)   # crown to chin only; shoulders are judged by colour change
NECK_BOX = (765, 430, 940, 600)    # under the chin: the hijab edit decides (sand pashmina ~ sand ciput in colour)
FEET_BOX = (660, 2190, 1040, 2400)
REGIONS = {  # y-range where each category may live
    'hijab': (140, 1700),
    'top': (420, 1520),
    'bottom': (985, 2420),
}
T_CHANGED = 14.0       # strong change (seed)
T_WEAK = 6.0           # weak change, kept only when connected to a strong seed (hysteresis)
SHADOW_REACH = {'hijab': 45, 'top': 45, 'bottom': 110}
HOLE_MAX = {'hijab': 1500, 'top': 80000, 'bottom': 120000}   # hijab: gaps between drape ends are real (the top shows)
WAIST_Y = 990          # just above the master waistband; always hidden under a top's hem
FLOOR_Y = 2150         # bottoms may cast shadow on the floor below this line
NECK_Y = 500           # tops own everything of the person from here down to the waist
HEAD_KEEP_Y = 655      # base keeps the head (face + ciput incl. its neck panel) above this line
ARM_Y1 = 1325          # master sleeves end around here


def k(r):
    return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))


def lab(im):
    return cv2.cvtColor(cv2.GaussianBlur(im, (0, 0), 2.0), cv2.COLOR_BGR2LAB).astype(np.float32)


def person_matte(path, cache):
    if os.path.exists(cache):
        return cv2.imread(cache, 0)
    from rembg import new_session, remove
    m = remove(Image.open(path), session=new_session('isnet-general-use'), only_mask=True)
    m.save(cache)
    return np.array(m)


def fill_small_holes(mask, inside, max_area):
    inv = (~mask.astype(bool)).astype(np.uint8)
    n, lbl, st, _ = cv2.connectedComponentsWithStats(inv, connectivity=8)
    out = mask.copy()
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if x == 0 or y == 0 or x + w >= mask.shape[1] or y + h >= mask.shape[0]:
            continue  # touches the border: real background
        if a <= max_area:
            out[(lbl == i) & inside] = 1
    return out


def main_mass(mask, min_area=1500):
    n, lbl, st, _ = cv2.connectedComponentsWithStats(mask.astype(np.uint8), 8)
    keep = np.zeros_like(mask)
    for i in range(1, n):
        if st[i, 4] >= min_area:
            keep[lbl == i] = 1
    return keep


def masks_from_master(master):
    H, W = master.shape[:2]
    ycc = cv2.cvtColor(master, cv2.COLOR_BGR2YCrCb)
    hands = np.zeros((H, W), np.uint8)
    for x0, y0, x1, y1 in HANDS:
        sub = ycc[y0:y1, x0:x1]
        skin = (sub[..., 1] > 138) & (sub[..., 2] < 128)
        hands[y0:y1, x0:x1] = skin
    # no closing: the gaps between fingers are NOT hand (they show whatever is behind the hand)
    hands = cv2.morphologyEx(hands, cv2.MORPH_OPEN, k(1))
    hands = main_mass(hands, 3000)
    hands = fill_small_holes(hands, np.ones_like(hands, bool), 60)   # nail highlights only
    face = np.zeros((H, W), np.uint8)
    cv2.ellipse(face, FACE[0], FACE[1], 0, 0, 360, 1, -1)
    return hands, face


def shoes_from_master(master, pm):
    # tan flats below the trouser hem (y >= 2220): a* clearly warmer than greige trousers and the backdrop
    a = cv2.cvtColor(master, cv2.COLOR_BGR2LAB)[..., 1].astype(int)
    fx0, fy0, fx1, fy1 = FEET_BOX
    shoes = np.zeros(pm.shape, np.uint8)
    sub = (pm[2220:fy1, fx0:fx1] > 128) & (a[2220:fy1, fx0:fx1] >= 141)
    shoes[2220:fy1, fx0:fx1] = sub
    shoes = cv2.morphologyEx(shoes, cv2.MORPH_OPEN, k(2))
    return main_mass(cv2.morphologyEx(shoes, cv2.MORPH_CLOSE, k(5)), 3000)


def arms_from_master(master, pm, hands):
    # arm zone below the waist line = master person pixels that are not the greige trousers
    lab = cv2.cvtColor(cv2.GaussianBlur(master, (0, 0), 1.5), cv2.COLOR_BGR2LAB).astype(int)
    L, A, B = lab[..., 0], lab[..., 1], lab[..., 2]
    trousers = ((pm > 128) & (L > 110) & (L < 192) & (abs(A - 135) < 5) & (abs(B - 140) < 6)).astype(np.uint8)
    trousers = cv2.morphologyEx(trousers, cv2.MORPH_CLOSE, k(6))
    trousers = main_mass(cv2.morphologyEx(trousers, cv2.MORPH_OPEN, k(3)), 20000)
    arms = ((pm > 128) & ~trousers.astype(bool) & ~hands.astype(bool)).astype(np.uint8)
    arms[:WAIST_Y] = 0; arms[ARM_Y1:] = 0
    return cv2.dilate(arms, k(3)) & ~hands.astype(bool)


def clean_plate(master, pm):
    # Replace only the master's clothing with studio backdrop; every real background pixel is kept,
    # so the gaps around hands and arms show the true backdrop (no brighter interpolated halo).
    H, W = pm.shape
    region = cv2.dilate((pm > 40).astype(np.uint8), k(3))
    sc = 0.25
    small = cv2.resize(master, None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA)
    msmall = cv2.resize(region, (small.shape[1], small.shape[0]), interpolation=cv2.INTER_NEAREST)
    msmall = cv2.dilate(msmall, k(1))
    filled = cv2.inpaint(small, msmall, 12, cv2.INPAINT_TELEA)
    plate = cv2.resize(cv2.GaussianBlur(filled, (0, 0), 2), (W, H), interpolation=cv2.INTER_CUBIC)
    a = cv2.GaussianBlur(region.astype(np.float32), (0, 0), 1.5)[..., None]
    return (master.astype(np.float32) * (1 - a) + plate.astype(np.float32) * a).astype(np.uint8)


# Silhouettes traced on the approved front drapes in a 75% view of the
# source crop starting at x=550. GrabCut resolves the edge between anchors.
DRAPE_OUTLINES = {
    'hijab-01': [
        (150,350),(289,350),(289,358),(300,377),(324,390),(328,398),
        (337,397),(369,416),(345,434),(357,474),(370,551),(373,630),
        (376,733),(380,800),(388,885),(350,888),(320,882),(285,879),
        (251,881),(213,886),(209,852),(208,778),(209,670),(212,569),
        (218,498),(223,465),(187,461),(159,454),(137,442),(126,428),
        (122,405),(126,397),(138,383),(147,377)
    ],
    'hijab-02': [
        (153,350),(287,350),(296,370),(309,389),(312,401),(324,420),
        (335,461),(345,520),(351,580),(354,674),(360,752),(364,816),
        (363,894),(337,895),(302,891),(264,892),(239,886),(218,889),
        (218,833),(220,754),(224,649),(228,573),(236,508),(246,434),
        (222,436),(199,435),(176,428),(182,477),(191,546),(196,645),
        (199,748),(201,854),(198,903),(146,902),(82,903),(86,818),
        (91,728),(93,629),(96,548),(98,471),(102,428),(111,407),
        (137,385),(152,370)
    ],
}


def refine_drape(core, edit, outline):
    # Work in native pixels and retain the head/face mask above the neck.
    x, y = 620, 450
    crop = edit[y:1240, x:1120]
    points = np.rint(np.asarray(outline) / .75 + [550-x, -y]).astype(np.int32)
    shape = np.zeros(crop.shape[:2], np.uint8)
    cv2.fillPoly(shape, [points], 1)
    boundary = k(10)
    labels = np.where(shape, cv2.GC_PR_FGD, cv2.GC_PR_BGD).astype(np.uint8)
    labels[cv2.erode(shape, boundary) > 0] = cv2.GC_FGD
    labels[cv2.dilate(shape, boundary) == 0] = cv2.GC_BGD
    cv2.grabCut(crop, labels, None, None, None, 5, cv2.GC_INIT_WITH_MASK)
    # The outer mauve panel crosses nearly identical taupe trousers here.
    # Follow its traced seam where the colour classifier follows the trouser edge.
    if outline is DRAPE_OUTLINES['hijab-02']:
        rows = np.arange(950, 1188)
        seam = np.interp(rows, [950, 1015, 1070, 1130, 1187],
                         [1020, 1023, 1025, 1029, 1034])
        labels[rows-y] = np.where(np.arange(crop.shape[1])+x > seam[:, None],
                                  cv2.GC_BGD, labels[rows-y])
    start = 490
    core[start:] = 0
    core[start:1240, x:1120] = labels[start-y:] % 2


def sand_drape_edges(alpha):
    """Trace the sewn hem and hanging panel, excluding their shadow on the ivory shirt."""
    x0, y0, x1, y1 = 690, 515, 1100, 1200
    # Cubic control points in original PNG coordinates. Separate tangents at
    # the hem/panel junction preserve the actual corner between two folds.
    start = np.array([732.5, 515.])
    segments = [
        [(730,522),(727,524),(724,525)],
        [(718,527),(714,532),(714,539)],
        [(710.8,562),(725,582),(748,592.8)],
        [(777,606),(813,619.8),(849,619.5)],
        [(846,646),(840,697),(837.6,720)],
        [(835.1,755),(833.8,806),(833,840)],
        [(833,905),(828.6,990),(828.6,1042)],
        [(827.4,1092),(828.2,1138),(832,1175)],
        # Bottom edge: the short returns expose the reverse of the folded hem.
        [(832.3,1178),(832.5,1180.5),(833.4,1181.6)],
        [(846,1180.9),(859,1179.1),(869,1178.7)],
        [(875,1179.4),(880.5,1180.4),(885.7,1181.1)],
        [(885.8,1179.4),(885.4,1176.5),(885.5,1175.3)],
        [(900,1170.6),(918.2,1171.7),(932.2,1172.2)],
        [(933.1,1172),(932.8,1170.4),(932.8,1169.6)],
        [(942,1170.6),(954.6,1171.5),(963.7,1172.3)],
        [(964.5,1173),(964,1175.2),(964.3,1176.2)],
        [(980.2,1176.4),(999,1180.1),(1018,1181.1)],
        [(1018.8,1182.3),(1018.3,1184),(1018.5,1184.6)],
        [(1030,1182.6),(1049.8,1183.1),(1061.7,1182.8)],
        [(1063.6,1182.4),(1063.2,1180.2),(1062.9,1178.5)],
        # The trouser silhouette diverges from the scarf near the right tip.
        [(1062.1,1165),(1062,1150),(1061.1,1140)],
        [(1058.7,1101),(1056.1,1064),(1054.9,1040)],
        [(1050.9,973),(1047.5,898),(1045.8,840)],
        [(1044.4,800),(1043.5,762),(1041.8,733)],
        [(1039.8,689),(1031.6,633),(1011,580)],
        [(1008.4,573),(1005,565),(1000,558)],
    ]
    points = [start]
    t = np.linspace(0, 1, 90)[1:, None]
    for handles in segments:
        b, c, end = np.asarray(handles)
        points.extend((1-t)**3*start + 3*(1-t)**2*t*b + 3*(1-t)*t**2*c + t**3*end)
        start = end
    points.append((1000, y0))
    scale = 8
    hi = np.zeros(((y1-y0)*scale, (x1-x0)*scale), np.uint8)
    polygon = np.rint((np.asarray(points)-[x0, y0]+.5)*scale).astype(np.int32)
    cv2.fillPoly(hi, [polygon], 255)
    traced = cv2.resize(hi, (x1-x0, y1-y0), interpolation=cv2.INTER_AREA) / 255.
    traced = cv2.GaussianBlur(traced, (0, 0), .65)
    ys, xs = np.ogrid[y0:y1, x0:x1]
    weight = np.clip(np.minimum(ys-y0, y1-ys)/8, 0, 1)
    # Across the collar join, only replace the silhouette on its left.
    weight = weight * np.maximum(np.clip((885-xs)/12, 0, 1),
                                 np.clip((ys-580)/12, 0, 1))
    region = alpha[y0:y1, x0:x1]
    region += weight * (traced-region)


def short_collar_alpha(edit):
    # All three short collars meet the ivory shirt in this crop. Estimate
    # edge opacity from the local green-channel contrast across that seam.
    green = edit[465:680, 630:1090, 1].astype(np.float32)
    inside = (green < 166).astype(np.uint8)
    def local_level(samples):
        weights = cv2.GaussianBlur(samples, (0, 0), 4)
        values = cv2.GaussianBlur(green * samples, (0, 0), 4)
        return values / np.maximum(weights, 1e-6)
    dark = local_level(cv2.erode(inside, k(2)).astype(np.float32))
    light = local_level(cv2.erode(1-inside, k(2)).astype(np.float32))
    boundary = cv2.dilate(inside, k(3)) != cv2.erode(inside, k(3))
    fraction = np.clip((light-green) / np.maximum(light-dark, 1), 0, 1)
    return np.where(boundary, fraction, inside)


def mauve_panel_edges(alpha, edit):
    # Follow the four fabric boundaries separately. The gap between the
    # panels contains a soft cast shadow which belongs to the original shirt.
    from scipy.interpolate import PchipInterpolator
    rows = [577, 600, 620, 680, 740, 800, 860, 920, 980, 1040, 1100, 1160, 1208]
    guides = [
        [684,681,680,679,678,678,677,676,673,669,665,662,658],
        [782,786,790,797,804,809,810,810,813,817,818,816,812],
        [875,873,870,862,855,851,849,848,846,843,841,842,844],
        [989,996,999,1009,1013,1015,1016,1018,1020,1023,1025,1030,1034],
    ]
    yy = np.arange(577, 1218)
    xx = np.arange(630, 1060)
    lab_image = lab(edit)[577:1218, 630:1060]
    grad = np.linalg.norm(np.gradient(cv2.GaussianBlur(lab_image, (0, 0), 1.3), axis=1), axis=2)
    edges = []
    for guide in guides:
        prior = PchipInterpolator(rows, guide)(yy)
        offset = np.arange(-5, 6)
        indices = np.rint(prior[:, None]).astype(int) - xx[0] + offset
        strengths = np.take_along_axis(grad, indices, axis=1)
        weights = strengths**2 * np.exp(-.5*(offset/3)**2)
        delta = (weights*offset).sum(1) / np.maximum(weights.sum(1), 1e-6)
        smooth = cv2.GaussianBlur(delta[:, None], (1, 0), 0, sigmaY=8).ravel()
        edges.append(prior + smooth)
    # Native-coordinate traces of both hems, including their folded returns.
    hems = [
        [(658,1204),(662,1206),(706,1207),(729,1211),(731,1202),
         (740,1202),(741,1196),(757,1196),(770,1197),(771,1199),
         (798,1200),(811,1204),(814,1206)],
        [(840,1185),(844,1186),(863,1182),(890,1183),(892,1187),
         (903,1187),(927,1184),(955,1184),(960,1192),(964,1190),
         (971,1187),(1008,1188),(1028,1187),(1034,1185)],
    ]
    traced = np.zeros((len(yy), len(xx)), np.float32)
    for left, right, hem in zip(edges[::2], edges[1::2], hems):
        hx, hy = np.asarray(hem).T
        bottom = PchipInterpolator(hx, hy)(np.clip(xx, hx[0], hx[-1]))
        distance = np.minimum(xx-left[:, None], right[:, None]-xx)
        traced = np.maximum(traced, np.clip(np.minimum(distance, bottom-yy[:, None])+.5, 0, 1))
    weight = np.clip((yy-577)/12, 0, 1)[:, None]
    region = alpha[577:1218, 630:1060]
    region += weight * (cv2.GaussianBlur(traced, (0, 0), .65)-region)


def shirt_hem(edit, name):
    # Anchors along the sewn edge, in a native-resolution crop at (450,1270).
    if name == 'top-01':
        anchors = [(148,34),(152,38),(173,49),(202,60),(242,73),(281,81),
                   (322,84),(350,82),(384,77),(420,76),(427,74),(450,79),
                   (488,82),(530,81),(566,74),(601,58),(640,38),(644,34)]
    else:
        anchors = [(153,61),(161,56),(170,61),(179,69),(193,70),(207,63),
                   (223,59),(229,48),(242,39),(250,33),(259,37),(277,42),
                   (284,40),(294,49),(315,53),(329,50),(342,41),(355,43),
                   (369,35),(388,32),(398,25),(403,29),(434,25),(442,25),
                   (448,30),(456,30),(471,44),(479,42),(496,51),(508,48),
                   (516,43),(527,43),(538,36),(552,32),(568,26),(577,33),
                   (588,44),(598,55),(601,70),(610,75),(621,68),(632,65),
                   (638,60),(644,56)]
    x, y = np.asarray(anchors).T
    cols = np.arange(590, 1103)
    prior = np.interp(cols-450, x, y) + 1270
    # Snap to the colour step from fabric into trousers. A local weighted
    # centroid retains subpixel lace scallops and avoids picking the cast shadow.
    image = cv2.GaussianBlur(edit[1240:1380, 590:1103].astype(np.float32), (0,0), 1)
    grad = np.linalg.norm(np.gradient(image, axis=0), axis=2)
    delta = np.arange(-6, 7)[:, None]
    scores = grad[np.rint(prior).astype(int)-1240+delta, np.arange(len(cols))]**3
    scores *= np.exp(-.5*(delta/3.5)**2)
    return prior + (scores*delta).sum(0) / np.maximum(scores.sum(0), 1e-5)


def shirt_with_hands(alpha, color, edit, name, pe):
    from pymatting import estimate_alpha_cf, estimate_foreground_ml
    # Each sleeve and its hand come from one exposure. Remove studio pixels
    # between fingers using the aligned plain backdrop at either side.
    y0, y1, x0, x1 = 1180, 1530, 445, 1250
    yy, xx = np.ogrid[y0:y1, x0:x1]
    photo = edit[y0:y1, x0:x1].astype(np.float32)
    bg = np.where((xx < 850)[..., None],
                  np.median(photo[:, :14], axis=1)[:,None,:],
                  np.median(photo[:, -14:], axis=1)[:,None,:])
    contrast = np.linalg.norm(photo-bg, axis=2)
    # A pale slit between the shirt and sleeve can be enclosed in the
    # person matte. Keep it open even when the arms nearly touch the torso.
    silhouette = (contrast > 20) & (pe[y0:y1, x0:x1] > 60)
    hem = np.interp(xx.ravel(), np.arange(590,1103), shirt_hem(edit, name))[None,:]
    central = (xx >= 597) & (xx <= 1106)
    fabric = np.where(central, np.clip(hem-yy+.5, 0, 1), 1.)
    a = (silhouette * fabric).astype(np.float32)
    foreground = photo.copy()
    for xstart, xend in [(462, 650), (1040, 1230)]:
        side = np.s_[:, xstart-x0:xend-x0]
        rgb = photo[side].astype(np.float64)/255
        binary = (a[side] > .5).astype(np.uint8)
        if name == 'top-01':
            # The teal cuff and hem have greater blue than red, unlike the
            # taupe trouser or studio colour in the narrow opening.
            upper = (yy < 1311) | (central[:, xstart-x0:xend-x0] & (yy<1360))
            binary[upper & (rgb[...,0] < rgb[...,2])] = 0
        inner = cv2.erode(binary, k(3))
        outer = cv2.dilate(binary, k(4))
        trimap = (inner.astype(np.float64) + outer)/2
        # Seed the interior of pale finger gaps, including openings narrower
        # than the uncertainty band. Fine embroidery stays with the cuff.
        trimap[(yy>1365) & (contrast[side]<13)] = 0
        if name == 'top-01':
            trimap[(yy<1311) & (contrast[side]<16)] = 0
        edge = np.clip(estimate_alpha_cf(rgb, trimap), 0, 1)
        clean = estimate_foreground_ml(rgb, edge)
        a[side] = edge
        foreground[side] = clean*255
    # A small contact shadow follows the actual hem, including each scallop.
    shadow = .13*np.exp(-np.maximum(yy-hem,0)/6) * central * (yy>hem) * (xx>611) * (xx<1087)
    mix = np.clip((yy-y0)/15,0,1)
    region = np.s_[y0:y1,x0:x1]
    alpha[region] += mix * (a+(1-a)*shadow-alpha[region])
    color[region] += mix[...,None] * (foreground*a[...,None]-color[region])


def bottom_sides(alpha, color, edit, name):
    from scipy.interpolate import PchipInterpolator
    # Source silhouettes measured on both sides of the hips. The skirt meets
    # the fingertips; continue its seam behind them so any top can own the hands.
    rows = [1100,1140,1180,1220,1260,1300,1340,1380,1420,1460,1500,1540]
    if name == 'bottom-01':
        left = [638,627,620,615,613,608,606,605,606,608,609,611]
        right = [1055,1067,1075,1081,1084,1090,1092,1092,1090,1088,1087,1085]
    else:
        left = [633,619,608,599,592,587,582,578,575,572,569,567]
        right = [1061,1074,1085,1095,1101,1106,1110,1115,1118,1121,1125,1128]
    yy, xx = np.ogrid[1100:1541, 460:1240]
    lo = PchipInterpolator(rows,left)(yy)
    hi = PchipInterpolator(rows,right)(yy)
    # Change only the side edges; preserve the natural gap between trouser legs.
    mix = np.clip(np.minimum(yy-1100,1540-yy)/30,0,1) * np.clip((np.abs(xx-850)-145)/25,0,1)
    a = np.clip(np.minimum(xx-lo,hi-xx)+.5,0,1)
    photo = edit[1100:1541,460:1240].copy()
    if name == 'bottom-02':
        # Skin overlapping the skirt's narrow outer edge is replaced with
        # neighbouring fabric from the same row, preserving its vertical folds.
        cr = cv2.cvtColor(photo,cv2.COLOR_BGR2YCrCb)[:,:,1]
        contact = (yy>1320) & (cr>148) & ((xx-lo<17)|(hi-xx<17))
        ys, xs = np.where(contact & (a>0))
        src = np.where(xx.ravel()[xs]<850,lo.ravel()[ys]+20,hi.ravel()[ys]-20)
        photo[ys,xs] = photo[ys,np.rint(src).astype(int)-460]
    if name == 'bottom-02':
        # The skirt source includes a contact shadow from its own fingertips.
        # Extend the adjacent taupe fold to the seam below the cuffs, keeping
        # the source hand and its pale antialiasing out of the skirt layer.
        distance = np.minimum(xx-lo, hi-xx)
        inward = np.where(xx<850, 1, -1)
        weight = np.clip((18-distance)/16, 0, 1)*np.clip((yy-1300)/30, 0, 1)
        sample = np.clip(np.rint(xx+inward*np.maximum(18-distance,0)).astype(int)-460, 0, photo.shape[1]-1)
        sample_color = photo[np.arange(photo.shape[0])[:,None], sample]
        photo = photo + weight[...,None]*(sample_color.astype(float)-photo)
    region = np.s_[1100:1541,460:1240]
    alpha[region] += mix*(a-alpha[region])
    color[region] += mix[...,None]*(photo*a[...,None]-color[region])
    # Use the aligned floor and shoes of this particular bottom at its hem.
    yy, xx = np.ogrid[2090:2440,450:1250]
    mix = np.clip(np.minimum(yy-2090,2440-yy)/50,0,1)*np.clip(np.minimum(xx-450,1250-xx)/60,0,1)
    region = np.s_[2090:2440,450:1250]
    alpha[region] += mix*(1-alpha[region])
    color[region] += mix[...,None]*(edit[region]-color[region])


def extract(cat, master, edit, pm, pe, hands, face, arms, shoes, bottoms_union, name=None):
    H, W = master.shape[:2]
    mL, eL = lab(master), lab(edit)
    d = eL - mL
    dE = np.sqrt((d ** 2).sum(2))
    dC = np.sqrt(d[..., 1] ** 2 + d[..., 2] ** 2)
    gE = cv2.cvtColor(cv2.GaussianBlur(edit, (0, 0), 3), cv2.COLOR_BGR2GRAY).astype(np.float32)
    gM = cv2.cvtColor(cv2.GaussianBlur(master, (0, 0), 3), cv2.COLOR_BGR2GRAY).astype(np.float32)
    ratio = (gE + 1) / (gM + 1)
    # a soft studio shadow darkens by at most ~22% and keeps the chroma; darker = a new dark fabric
    shadowish = (d[..., 0] < 0) & (dC < 6) & (ratio > 0.78)
    person = pe > 128
    deep_shadow = np.zeros(person.shape, bool)
    y0, y1 = REGIONS[cat]
    roi = np.zeros((H, W), bool); roi[y0:y1] = True

    if cat == 'bottom':
        # everything of the person below the waist is the new bottom, except hands, arms and visible shoes
        # (taupe vs greige is darker with the same chroma, so a colour test would read it as shadow)
        core = (person & roi).astype(np.uint8); core[:WAIST_Y] = 0
        core[arms.astype(bool) & (dE < T_CHANGED)] = 0   # the arm is still there: keep it out of the bottom
    elif cat == 'top':
        # above the waist every person pixel is the top (the base no longer has a torso);
        # below the waist only the hem, attached to the upper body: a pixel counts when it matches the
        # garment's own palette (k-means on the chest) better than it matches what the master had there.
        # Trouser shading tinted by the fabric, or a fly re-rendered under the hem, does not match.
        upper = person.copy(); upper[:NECK_Y] = False; upper[WAIST_Y:] = False
        chest = upper.copy(); chest[:650] = False; chest[960:] = False; chest[:, :640] = False; chest[:, 1060:] = False
        samples = eL[chest][::7].astype(np.float32)
        _, _, palette = cv2.kmeans(samples, 5, None, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_MAX_ITER, 30, 0.5),
                                   3, cv2.KMEANS_PP_CENTERS)
        to_pal = np.min(np.stack([np.sqrt(((eL - c) ** 2).sum(2)) for c in palette]), axis=0)
        fabric = roi & person & (to_pal < 16) & (to_pal < dE)
        cand = (upper | fabric).astype(np.uint8)
        n, lbl = cv2.connectedComponents(cand, connectivity=8)
        seeded = np.unique(lbl[upper & (lbl > 0)])
        core = np.isin(lbl, seeded).astype(np.uint8)
        core = cv2.morphologyEx(core, cv2.MORPH_OPEN, k(2))
        core = cv2.morphologyEx(core, cv2.MORPH_CLOSE, k(8))
        # narrow tongues hanging below the hem (e.g. a trouser fly re-rendered in the top edit) are not
        # part of the top: a horizontal opening keeps sleeves, cuffs and scallops, drops < 45 px strips
        # (only when they also do not match the garment's palette: narrow hem bits near the sleeves stay)
        low = core[WAIST_Y:].copy()
        opened = cv2.morphologyEx(low, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (45, 1)))
        dropped = (low > 0) & (opened == 0) & (to_pal[WAIST_Y:] > 10)
        low[dropped] = 0
        core[WAIST_Y:] = low
        # hem line: below the lowest confidently-garment pixel of each column (with a little tolerance for
        # scallops) nothing is the top: trousers tinted by the fabric's bounce light stay out
        conf_t = core.astype(bool) & (to_pal < 8) & (dE > T_CHANGED) & ((dC > 6) | (d[..., 0] > 25))
        conf_t[:WAIST_Y] = False
        y_hem = np.where(conf_t.any(0), H - 1 - np.argmax(conf_t[::-1], axis=0), WAIST_Y).astype(np.int32)
        y_hem = np.maximum.reduce([np.roll(y_hem, s_) for s_ in range(-16, 17)])
        under = np.arange(H)[:, None] > (y_hem[None, :] + 6)
        under[:WAIST_Y] = False
        core[under] = 0
        core = main_mass(core, 4000)
    else:  # hijab
        x0, hy0, x1, hy1 = HEAD_BOX
        # pashmina colour, sampled from the head wrap around the face opening
        ring = np.zeros((H, W), bool); ring[hy0:hy1, x0:x1] = True
        ring &= person & ~cv2.dilate(face, k(25)).astype(bool) & (dE > T_CHANGED)
        ab_p = np.median(eL[ring][:, 1:], axis=0)
        to_p = np.sqrt(((eL[..., 1:] - ab_p) ** 2).sum(2))
        to_m = np.sqrt(((eL[..., 1:] - mL[..., 1:]) ** 2).sum(2))
        # Material classification (Gaussian per material in Lab, learned from this very image):
        # the hijab is what looks most like the pashmina, not merely "what changed". Where a drape
        # moved the inner cap's neck panel, the edit shows the ivory top: that must stay the top.
        samples = {}
        samples['hijab'] = eL[ring]
        core_drape = ((dE > 25) & person & roi & (to_p < 8)).astype(np.uint8)
        core_drape = cv2.erode(core_drape, k(4)).astype(bool)
        if core_drape.sum() > 500:
            samples['hijab'] = np.vstack([samples['hijab'], eL[core_drape][::3]])
        same = dE < 6
        torso = np.zeros((H, W), bool); torso[560:1000] = True
        legs = np.zeros((H, W), bool); legs[1050:2150] = True
        samples['top'] = eL[same & person & torso & ~hands.astype(bool)][::5]
        samples['trousers'] = eL[same & person & legs & ~hands.astype(bool)][::7]
        samples['skin'] = eL[same & (hands.astype(bool) | (face.astype(bool) & ~ring))][::3]
        samples['backdrop'] = eL[(pe < 10) & roi][::40]
        names = [n_ for n_ in samples if len(samples[n_]) > 50]
        cand_y = roi & person
        X = eL[cand_y].astype(np.float64)
        best = np.full(len(X), np.inf); second = np.full(len(X), np.inf); label = np.full(len(X), -1)
        for i, n_ in enumerate(names):
            S = samples[n_].astype(np.float64)
            mu = S.mean(0); C = np.cov(S.T) + np.eye(3) * 4.0
            Ci = np.linalg.inv(C); dX = X - mu
            dist = np.einsum('ij,jk,ik->i', dX, Ci, dX) + np.log(np.linalg.det(C))
            better = dist < best
            second = np.where(better, best, np.minimum(second, dist))
            best[better] = dist[better]; label[better] = i
        hid = names.index('hijab')
        is_h = np.zeros((H, W), bool); is_h[cand_y] = label == hid
        is_h &= ~shadowish | (dE > T_CHANGED)
        # below the chin the drape must also match the pashmina's chroma tightly: the ivory top or the
        # trousers in the drape's shadow can match its lightness, but not its a*/b*
        below = np.zeros((H, W), bool); below[470:] = True
        Sab = samples['hijab'][:, 1:].astype(np.float64)
        mu_ab = Sab.mean(0); Ci_ab = np.linalg.inv(np.cov(Sab.T) + np.eye(2) * 0.5)
        dab = eL[..., 1:] - mu_ab
        m2 = np.einsum('...i,ij,...j->...', dab, Ci_ab, dab)
        is_h &= ~below | (m2 < 3.2 ** 2)
        # and below the chin nothing that is unchanged from the master can be hijab (that is the top or
        # the trousers showing through, e.g. under the hem of a mauve drape whose chroma ~ greige)
        is_h &= ~below | (dE > T_WEAK)
        is_h = cv2.morphologyEx(is_h.astype(np.uint8), cv2.MORPH_OPEN, k(2)).astype(bool)   # drop salt pixels
        n, lbl = cv2.connectedComponents(is_h.astype(np.uint8), connectivity=8)
        head_ids = np.unique(lbl[hy0:hy1, x0:x1][lbl[hy0:hy1, x0:x1] > 0])
        seed = np.isin(lbl, head_ids)
        # below the chest, keep in the seed only pixels whose chroma moved away from the master's
        # (shaded trousers/top keep their chroma; mauve ~ greige in a*/b* otherwise fools the classes)
        chest_down = np.zeros((H, W), bool); chest_down[700:] = True
        seed &= ~(chest_down & (dC < 3.2))
        seed = cv2.morphologyEx(seed.astype(np.uint8), cv2.MORPH_OPEN, k(3)).astype(bool)

        # GrabCut refines the classification against the real image edges (hem lines, fold edges):
        # sure hijab = eroded seed; sure not-hijab = face, hands, backdrop and other materials that are
        # unchanged from the master; everything near the seed is left for GrabCut to decide. Around the
        # neck (sand pashmina over a sand inner cap) the seed is incomplete, so that zone is "probably hijab".
        gc = np.full((H, W), cv2.GC_BGD, np.uint8)
        near = cv2.dilate(seed.astype(np.uint8), k(30)).astype(bool) & person
        gc[near] = cv2.GC_PR_BGD
        gc[seed] = cv2.GC_PR_FGD
        neck = np.zeros((H, W), bool); neck[hy1 - 40:620, 700:1000] = True
        gc[neck & person & ~(face.astype(bool) & (dE < 10))] = cv2.GC_PR_FGD
        sure_fg = cv2.erode(seed.astype(np.uint8), k(6)).astype(bool)
        gc[sure_fg] = cv2.GC_FGD
        head = np.zeros((H, W), bool); head[hy0:hy1, x0:x1] = True
        gc[head & person & ~cv2.dilate(face, k(6)).astype(bool)] = cv2.GC_FGD
        other = np.zeros((H, W), bool); other[cand_y] = label != hid
        sure_bg = (other & (dE < T_WEAK) & below) | (pe < 20) | (face.astype(bool) & (dE < 10)) | hands.astype(bool)
        # top or trousers whose chroma is clearly not the pashmina's
        sure_bg |= other & below & (m2 > 4.0 ** 2)
        # deep shadow cast by the drape (between the two ends, under the hem): darker, same chroma as the
        # master there. It is a shadow on the body, not fabric (it is re-added below as a soft shadow).
        deep_shadow = below & person & (d[..., 0] < -8) & (dC < 4.0) & ~sure_fg
        deep_shadow[:700] = False   # neck folds of a sand wrap over the sand inner cap are fabric, not shadow
        sure_bg |= deep_shadow
        # below the chest the pashmina always moves the chroma away from what the master had there;
        # the top or trousers merely shaded by the drape keep their chroma
        same_chroma = below & person & (dC < 3.2) & ~sure_fg
        same_chroma[:700] = False
        sure_bg |= same_chroma
        # hem line: below the lowest confidently-pashmina pixel of each column nothing is hijab
        conf = seed & (m2 < 2.5 ** 2) & (dE > T_CHANGED) & below & (dC > 4.5)
        has = conf.any(0)
        y_hem = np.where(has, H - 1 - np.argmax(conf[::-1], axis=0), 0).astype(np.float32)
        y_hem = np.maximum.reduce([np.roll(y_hem, s_) for s_ in range(-12, 13)])   # tolerate ragged hems
        under = (np.arange(H)[:, None] > (y_hem[None, :] + 4)) & below
        under_hem = under & ~cv2.dilate(sure_fg.astype(np.uint8), k(2)).astype(bool)
        sure_bg |= under_hem
        sure_bg = cv2.erode(sure_bg.astype(np.uint8), k(2)).astype(bool) & ~sure_fg
        gc[sure_bg] = cv2.GC_BGD
        ys, xs = np.where(gc != cv2.GC_BGD)
        Y0, Y1, X0, X1 = max(0, ys.min() - 20), min(H, ys.max() + 20), max(0, xs.min() - 20), min(W, xs.max() + 20)
        sc = 0.5
        im_s = cv2.resize(edit[Y0:Y1, X0:X1], None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA)
        gc_s = cv2.resize(gc[Y0:Y1, X0:X1], (im_s.shape[1], im_s.shape[0]), interpolation=cv2.INTER_NEAREST)
        bgd, fgd = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
        cv2.grabCut(im_s, gc_s, None, bgd, fgd, 5, cv2.GC_INIT_WITH_MASK)
        fg_s = ((gc_s == cv2.GC_FGD) | (gc_s == cv2.GC_PR_FGD)).astype(np.float32)
        fg = np.zeros((H, W), np.float32)
        fg[Y0:Y1, X0:X1] = cv2.resize(fg_s, (X1 - X0, Y1 - Y0), interpolation=cv2.INTER_LINEAR)
        fg = (fg > 0.5) & ~sure_bg
        n, lbl = cv2.connectedComponents(fg.astype(np.uint8), connectivity=8)
        head_ids = np.unique(lbl[hy0:hy1, x0:x1][lbl[hy0:hy1, x0:x1] > 0])
        core = np.isin(lbl, head_ids).astype(np.uint8)   # only what is attached to the head wrap
        core = cv2.morphologyEx(core, cv2.MORPH_OPEN, k(2))
        core = cv2.morphologyEx(core, cv2.MORPH_CLOSE, k(4))
    if cat == 'hijab':
        x0, hy0, x1, hy1 = HEAD_BOX
        head = np.zeros((H, W), np.uint8); head[hy0:hy1, x0:x1] = 1
        face_open = face.astype(bool) & (dE < 10)          # the unchanged face inside the opening
        core = (core.astype(bool) | (head.astype(bool) & person)) & ~face_open
        core = core.astype(np.uint8)
    core = main_mass(core, 4000)
    if cat == 'hijab':  # drop islands that the cleanup separated from the head wrap
        n, lbl = cv2.connectedComponents(core, connectivity=8)
        ids = np.unique(lbl[HEAD_BOX[1]:HEAD_BOX[3], HEAD_BOX[0]:HEAD_BOX[2]]); ids = ids[ids > 0]
        core = np.isin(lbl, ids).astype(np.uint8)
    core = fill_small_holes(core, person, HOLE_MAX[cat])

    if cat == 'hijab':
        # Edge snapping, full resolution: the half-scale pass lands up to ~20 px inside the real fabric
        # edge and wobbles. Re-run GrabCut at full resolution in a +-35 px band around that cut so the
        # boundary locks onto the actual edge (colour step + the thin shadow line along a drape edge).
        fgm = cv2.erode(core, k(14)).astype(bool) | (head.astype(bool) & person & ~cv2.dilate(face, k(6)).astype(bool))
        band_out = cv2.dilate(core, k(35)).astype(bool)
        gc2 = np.full((H, W), cv2.GC_BGD, np.uint8)
        gc2[band_out] = cv2.GC_PR_BGD
        gc2[core.astype(bool)] = cv2.GC_PR_FGD
        gc2[fgm] = cv2.GC_FGD
        # hard background only where it is certain; colour rules near the edge are left to GrabCut
        # (a drape edge in its own shadow, or a sand wrap over the sand inner cap, fail those rules)
        hard_bg = face_open | hands.astype(bool) | (pe < 20) | deep_shadow | under_hem
        gc2[hard_bg & ~fgm] = cv2.GC_BGD
        ys, xs = np.where(gc2 != cv2.GC_BGD)
        Y0, Y1, X0, X1 = max(0, ys.min() - 8), min(H, ys.max() + 8), max(0, xs.min() - 8), min(W, xs.max() + 8)
        sub = gc2[Y0:Y1, X0:X1].copy()
        bgd, fgd = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
        cv2.grabCut(edit[Y0:Y1, X0:X1], sub, None, bgd, fgd, 4, cv2.GC_INIT_WITH_MASK)
        res = np.zeros((H, W), np.float32)
        res[Y0:Y1, X0:X1] = ((sub == cv2.GC_FGD) | (sub == cv2.GC_PR_FGD)).astype(np.float32)
        res = cv2.GaussianBlur(res, (0, 0), 2.5) > 0.5          # fabric edges are smooth curves
        res &= ~face_open
        n, lbl = cv2.connectedComponents(res.astype(np.uint8), connectivity=8)
        ids = np.unique(lbl[HEAD_BOX[1]:HEAD_BOX[3], HEAD_BOX[0]:HEAD_BOX[2]]); ids = ids[ids > 0]
        core = np.isin(lbl, ids).astype(np.uint8)
        core = fill_small_holes(core, person, HOLE_MAX[cat])

    if name in DRAPE_OUTLINES:
        refine_drape(core, edit, DRAPE_OUTLINES[name])

    excl = cv2.erode(hands, k(1)).astype(bool)        # garments overlap the hand edge by 1 px: no seam
    if cat == 'bottom':
        excl |= shoes.astype(bool) & (dE < 10)             # shoes still visible in the edit stay from the base
    if cat == 'hijab':
        excl |= face.astype(bool) & (dE < 10)
    mask = core.astype(bool) & ~excl
    mask = main_mass(mask.astype(np.uint8), 4000)
    if cat == 'bottom':   # one garment, one mass
        n, lbl, st, _ = cv2.connectedComponentsWithStats(mask, 8)
        if n > 2:
            mask = (lbl == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8)
        # behind the arm: the bottom edit shows the arm there, but another top may hold the arm a little
        # differently. Paint plausible bottom fabric into the arm zone inside the garment's hull so the
        # backdrop never shows through at the hip.
        hull = np.zeros_like(mask)
        cnts, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        cv2.drawContours(hull, [cv2.convexHull(np.vstack(cnts))], -1, 1, -1)
        behind = (arms.astype(bool) & (dE < T_CHANGED) & hull.astype(bool) & ~cv2.dilate(hands, k(4)).astype(bool))
        behind[ARM_Y1:] = False
        if behind.any():
            edit = edit.copy()
            filled = cv2.inpaint(edit, behind.astype(np.uint8), 9, cv2.INPAINT_TELEA)
            edit[behind] = filled[behind]
            mask = (mask.astype(bool) | behind).astype(np.uint8)
            person = person | behind
            pe = np.maximum(pe, behind.astype(np.uint8) * 255)

    # alpha: smooth the cut line, then snap it to the real colour edges of the edit (guided filter)
    m = cv2.GaussianBlur(mask.astype(np.float32), (0, 0), 1.6)
    m = (m > 0.5).astype(np.float32)                       # contour smoothing: no stair-steps
    a = cv2.GaussianBlur(m, (0, 0), 0.7)
    guide = edit.astype(np.float32) / 255.0
    ag = cv2.ximgproc.guidedFilter(guide, a, 2, 2e-4)
    ag = np.clip((ag - 0.5) * 1.6 + 0.5, 0, 1)                # photographic edges are ~1 px, not a 4 px ramp
    band = cv2.dilate(m.astype(np.uint8), k(3)).astype(bool) & ~cv2.erode(m.astype(np.uint8), k(3)).astype(bool)
    a = np.where(band, ag, a)
    a = np.minimum(a, pe.astype(np.float32) / 255.0)
    a[excl] = 0
    if name == 'hijab-01':
        # Above the shoulders the Sand source contains only face and scarf.
        # Its person matte follows the bright wrap down the right cheek, where
        # colour-difference segmentation confuses the fabric with the base cap.
        # Blend into the garment-only cut while both mattes cover the neck.
        end = 515
        weight = np.clip((end - np.arange(end, dtype=np.float32)) / 20, 0, 1)[:, None]
        a[:end] += weight * (pe[:end].astype(np.float32) / 255 - a[:end])
        mask[:end] = a[:end] > .5
        sand_drape_edges(a)
        mask[515:1200] = a[515:1200] > .5

    if name in ('hijab-02', 'hijab-03', 'hijab-05', 'hijab-06'):
        # Use each approved portrait and its own outer silhouette above the
        # garment boundary, preserving the original face opening and folds.
        end = 505
        weight = np.clip((end - np.arange(end, dtype=np.float32))/20, 0, 1)[:, None]
        a[:end] += weight * (pe[:end].astype(np.float32)/255 - a[:end])
        if name == 'hijab-02':
            mauve_panel_edges(a, edit)
        else:
            collar = short_collar_alpha(edit)
            blend = np.clip((np.arange(465, 680)-465)/16, 0, 1)[:, None]
            a[465:680, 630:1090] += blend * (collar-a[465:680, 630:1090])
        mask = a > .5

    # cast shadow next to the garment (multiplicative darkening approximated as black over)
    zone = cv2.dilate(mask.astype(np.uint8), k(SHADOW_REACH[cat])).astype(bool) & ~mask & shadowish & roi
    if cat == 'bottom':
        floor = np.zeros((H, W), bool); floor[FLOOR_Y:] = True
        zone &= floor & ~person                  # cast shadow on the floor only
    else:
        zone &= pm > 128                         # on the body only: background drift is not a shadow
    sh = np.where(zone & (ratio < 0.975), np.clip(1 - ratio, 0, 0.35), 0).astype(np.float32)
    sh = cv2.GaussianBlur(sh, (0, 0), 5)
    if name in DRAPE_OUTLINES:
        # Project the finished scarf silhouette onto the shirt. The source
        # photo's luminance also contains seams and folds of the base outfit.
        diffuse = cv2.GaussianBlur(a, (0, 0), 9)
        sh = np.zeros_like(a)
        sh[5:, 2:] = 0.12 * diffuse[:-5, :-2]
        sh *= np.clip((np.arange(H) - NECK_Y) / 30, 0, 1)[:, None]
        sh *= pm.astype(np.float32) / 255
    elif cat == 'hijab':
        # the edit's drape shadow was cast on the ivory base top; on another top it reads as a smudge.
        # Keep a thin, soft contact shadow along the drape's edge, plus the deep shadow between the ends
        # and under the hem (measured as edit/master luminance, capped), all on the body.
        sh[:] = 0
        ds = deep_shadow & cv2.dilate(mask.astype(np.uint8), k(60)).astype(bool) & ~mask.astype(bool)
        sh_deep = np.where(ds, np.clip(1 - ratio, 0, 0.45), 0).astype(np.float32)
        dist = cv2.distanceTransform((~mask.astype(bool)).astype(np.uint8), cv2.DIST_L2, 5)
        band = (dist > 0) & (dist < 18) & (pm > 128) & roi
        band[:NECK_Y] = False
        band &= ~face.astype(bool) & ~hands.astype(bool)
        sh[band] = 0.14 * np.exp(-dist[band] / 5.0)
        sh = np.maximum(sh, sh_deep)
        sh = cv2.GaussianBlur(sh, (0, 0), 2.5)
    if cat == 'top':
        # the edit's own hem shadow follows the slim base trousers, so it would show a hard edge on a
        # wider bottom. Use a generic soft band just under the hem instead, only where bottoms exist.
        sh[:] = 0
        hem = mask.copy(); hem[:WAIST_Y] = 0
        dist = cv2.distanceTransform((~hem.astype(bool)).astype(np.uint8), cv2.DIST_L2, 5)
        cols = hem.any(0)
        y_hem = np.where(cols, H - 1 - np.argmax(hem[::-1], axis=0), 0)
        below = np.arange(H)[:, None] > y_hem[None, :]
        band = below & cols[None, :] & (dist < 40) & (bottoms_union > 0)
        sh[band] = 0.16 * np.exp(-dist[band] / 11.0)
        sh = cv2.GaussianBlur(sh, (0, 0), 2)
    sh[mask] = 0
    if cat == 'hijab':
        sh[face.astype(bool)] = 0

    alpha = np.clip(a + sh * (1 - a), 0, 1)
    # drop tiny alpha islands (shadow tails, edge crumbs) so no stray pixels float on the canvas
    n, lbl, st, _ = cv2.connectedComponentsWithStats((alpha > 0.04).astype(np.uint8), connectivity=8)
    for i in range(1, n):
        if st[i, 4] < 800:
            alpha[lbl == i] = 0; a[lbl == i] = 0
    # edge colour decontamination: semi-transparent edge pixels still carry the colour of what was
    # behind the garment in the edit (often the ivory base top), which shows as a light halo on a dark
    # top. Replace their colour with the garment's own colour, propagated from the solid interior.
    edit_f = edit.astype(np.float32)
    inner = (a > 0.97).astype(np.float32)
    num = cv2.GaussianBlur(edit_f * inner[..., None], (0, 0), 3)
    den = cv2.GaussianBlur(inner, (0, 0), 3)[..., None]
    fgc = np.where(den > 1e-3, num / np.maximum(den, 1e-3), edit_f)
    edge = (a > 0.002) & (a <= 0.97)
    w_ = np.clip((0.97 - a) / 0.6, 0, 1)[..., None]          # the more transparent, the more decontaminated
    edit_f = np.where(edge[..., None], edit_f * (1 - w_) + fgc * w_, edit_f)
    color = edit_f * a[..., None]                            # premultiplied: shadow colour is black
    if name in ('hijab-03', 'hijab-05', 'hijab-06'):
        # A narrower neck can expose the base cap beside the jaw. Restore the
        # studio pixels there from the same aligned portrait, above the shirt.
        neck = np.s_[330:505, 700:1000]
        outside = (pe[neck] < 128) & (pm[neck] > 64)
        patch = cv2.dilate(outside.astype(np.float32), k(4))
        patch = cv2.GaussianBlur(patch, (0, 0), 1.5)
        patch *= np.clip((505-np.arange(330, 505))/8, 0, 1)[:, None]
        color[neck] += patch[..., None] * (edit[neck] - color[neck])
        alpha[neck] += patch * (1-alpha[neck])
        # Each approved short hijab has an unobstructed neck. A shirt
        # layered underneath may have a standing collar outside that silhouette.
        start = 425 if name == 'hijab-06' else 330
        neck = np.s_[start:565, 650:1055]
        yy, xx = np.ogrid[start:565, 650:1055]
        horizontal = np.clip(np.minimum(xx-650, 1054-xx)/26, 0, 1)
        vertical = np.clip(np.minimum(yy-start, 564-yy)/15, 0, 1)
        backdrop = (1-pe[neck].astype(np.float32)/255) * horizontal * vertical
        color[neck] += backdrop[..., None] * (edit[neck]-color[neck])
        alpha[neck] += backdrop * (1-alpha[neck])
    if cat == "top":
        shirt_with_hands(alpha, color, edit, name, pe)
    elif cat == "bottom":
        bottom_sides(alpha, color, edit, name)
    return mask, alpha, color, dE


def to_canvas(color_pm, alpha):
    x0, x1 = CROP_X
    c = cv2.resize(color_pm[:, x0:x1], OUT, interpolation=cv2.INTER_AREA)
    a = cv2.resize(alpha[:, x0:x1], OUT, interpolation=cv2.INTER_AREA)
    rgb = np.where(a[..., None] > 1e-4, c / np.maximum(a[..., None], 1e-4), 0)
    rgba = np.dstack([np.clip(rgb, 0, 255), np.clip(a * 255, 0, 255)]).astype(np.uint8)
    n, lbl, st, _ = cv2.connectedComponentsWithStats((rgba[..., 3] > 16).astype(np.uint8), connectivity=8)
    for i in range(1, n):          # faint crumbs the resize split off the main mass (same rule as validate)
        if st[i, 4] < 500:
            rgba[lbl == i] = 0
    return Image.fromarray(cv2.cvtColor(rgba, cv2.COLOR_BGRA2RGBA))


def main():
    src = sys.argv[1]
    work = sys.argv[2] if len(sys.argv) > 2 else os.path.join(src, 'work')
    os.makedirs(work, exist_ok=True)
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    master = cv2.imread(os.path.join(src, 'master.png'))
    assert master.shape[:2] == (H0, W0), master.shape
    pm = person_matte(os.path.join(src, 'master.png'), os.path.join(work, 'person-master.png'))
    hands, face = masks_from_master(master)
    arms = arms_from_master(master, pm, hands)
    shoes = shoes_from_master(master, pm)

    # base = studio plate + the parts every outfit shares: head (face + ciput) and shoes.
    # The base top and base trousers are removed so they can never leak past a garment edge.
    keep = np.zeros(pm.shape, np.float32)
    keep[:HEAD_KEEP_Y] = (pm[:HEAD_KEEP_Y] > 0)
    # Hands are paired with their matching cuffs in each top layer.
    keep = np.maximum(keep, cv2.dilate(shoes, k(2)).astype(np.float32))
    keep[2222:] = 1.0   # floor, contact shadows and shoes come straight from the master (no trousers below this line)
    keep = cv2.GaussianBlur(keep, (0, 0), 1.2)[..., None]
    plate = clean_plate(master, pm)
    base_full = (master.astype(np.float32) * keep + plate.astype(np.float32) * (1 - keep)).astype(np.uint8)
    cv2.imwrite(os.path.join(work, 'base-clean.png'), base_full)
    base = cv2.resize(base_full[:, CROP_X[0]:CROP_X[1]], OUT, interpolation=cv2.INTER_AREA)
    Image.fromarray(cv2.cvtColor(base, cv2.COLOR_BGR2RGB)).save(
        os.path.join(root, 'assets/stage/base-model.webp'), quality=92, method=6)

    # every hijab-NN.png in SRC_DIR becomes a hijab layer (01/02 drape in front, 03+ do not cover the top)
    hijabs = sorted(f[:-4] for f in os.listdir(src) if re.fullmatch(r'hijab-\d\d\.png', f))
    plan = [('hijab', h, f'assets/layers/hijabs/{h}-front.webp') for h in hijabs] + [
            ('top', 'top-01', 'assets/layers/tops/top-01.webp'),
            ('top', 'top-02', 'assets/layers/tops/top-02.webp'),
            ('bottom', 'bottom-01', 'assets/layers/bottoms/bottom-01.webp'),
            ('bottom', 'bottom-02', 'assets/layers/bottoms/bottom-02.webp')]
    bottoms_union = np.zeros(pm.shape, np.uint8)
    for name in ('bottom-01', 'bottom-02'):
        pb = person_matte(os.path.join(src, name + '.png'), os.path.join(work, f'person-{name}.png'))
        bottoms_union |= (pb > 128).astype(np.uint8)
    for cat, name, out in plan:
        edit = cv2.imread(os.path.join(src, name + '.png'))
        assert edit.shape == master.shape, (name, edit.shape)
        pe = person_matte(os.path.join(src, name + '.png'), os.path.join(work, f'person-{name}.png'))
        mask, alpha, color, dE = extract(cat, master, edit, pm, pe, hands, face, arms, shoes, bottoms_union, name)
        to_canvas(color, alpha).save(os.path.join(root, out), lossless=True, method=6)
        # review overlay: garment tinted, shadow in blue, exclusions outlined
        ov = master.copy().astype(np.float32)
        ov = ov * (1 - alpha[..., None] * .55) + np.array([60, 60, 230], np.float32) * alpha[..., None] * .55
        cnt, _ = cv2.findContours(mask.astype(np.uint8), cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
        cv2.drawContours(ov, cnt, -1, (0, 255, 0), 2)
        cv2.imwrite(os.path.join(work, f'overlay-{name}.jpg'), cv2.resize(ov.astype(np.uint8), None, fx=.4, fy=.4))
        print(f'{name}: mask {mask.sum() / mask.size * 100:.1f}% of canvas -> {out}')
    cv2.imwrite(os.path.join(work, 'mask-hands.png'), hands * 255)
    cv2.imwrite(os.path.join(work, 'mask-shoes.png'), shoes * 255)


if __name__ == '__main__':
    main()
