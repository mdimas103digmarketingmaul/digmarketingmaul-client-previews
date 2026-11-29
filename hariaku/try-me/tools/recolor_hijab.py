#!/usr/bin/env python3
"""Recolour solid-colour hijab layers offline (zero credit, no network).

  python -I tools/recolor_hijab.py [--only hijab-01] [--qa QA_DIR]

Reads data/recolor.json (styles + palette), writes
  assets/layers/hijabs/colors/<style>-<color>.webp   (same 1360x2040 canvas, same alpha)
  assets/thumbnails/colors/<style>-<color>.webp
and never touches the source layers (assets/layers/hijabs/*-front.webp stay as delivered).

Method (physically motivated, for plain un-patterned fabric):
  1. Fabric mask inside the layer: the layer also carries face / backdrop pixels, so fabric is
     separated with GrabCut seeded by the face ellipse (skin), the light backdrop and pixels close to
     the hijab's own median colour, then softened with a guided filter.
  2. Shading = linear-light luminance / median fabric luminance (folds, shadows, highlights).
  3. New colour = target swatch (linear) x shading, plus a small additive sheen on the brightest
     folds for dark targets (real dark fabric shows relatively more surface sheen), soft highlight
     roll-off for light targets. Hue/chroma of the source is discarded; only its light is kept.
  4. Blend new colour into the original with the soft fabric mask; alpha is untouched.
Needs numpy, opencv-contrib-python-headless, pillow.
"""
import argparse, json, os, sys
import numpy as np
import cv2
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
# Face ellipse on the 1360x2040 canvas (master v3 landmark FACE scaled by 1360/1685, x offset 5)
FACE_C = (683, 281)
FACE_AX = (84, 103)


def srgb_to_lin(x):
    return np.where(x <= 0.04045, x / 12.92, ((x + 0.055) / 1.055) ** 2.4)


def lin_to_srgb(x):
    x = np.clip(x, 0, 1)
    return np.where(x <= 0.0031308, x * 12.92, 1.055 * np.power(x, 1 / 2.4) - 0.055)


def hex_rgb(h):
    h = h.lstrip('#')
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], np.float64) / 255.0


def lum(lin):
    return lin[..., 0] * 0.2126 + lin[..., 1] * 0.7152 + lin[..., 2] * 0.0722


def ellipse(shape, scale, feather=0):
    m = np.zeros(shape, np.uint8)
    cv2.ellipse(m, FACE_C, (int(FACE_AX[0] * scale), int(FACE_AX[1] * scale)), 0, 0, 360, 255, -1)
    return m > 0


def skin_mask(base_rgb, seed_rgba):
    """Face skin on the shared canvas. Seeds come from the black hijab layer (skin vs black is
    unambiguous); the boundary is then found on the base photo, where skin meets the sand ciput."""
    H, W = seed_rgba.shape[:2]
    lab = cv2.cvtColor(np.ascontiguousarray(seed_rgba[..., :3]), cv2.COLOR_RGB2LAB).astype(np.float32)
    L, C = lab[..., 0] * 100 / 255, np.hypot(lab[..., 1] - 128, lab[..., 2] - 128)
    seed = (seed_rgba[..., 3] > 250) & ellipse((H, W), 1.5) & (L > 30) & ~((L > 84) & (C < 9))
    seed = largest(seed)
    u8 = seed.astype(np.uint8)
    gc = np.full((H, W), cv2.GC_PR_BGD, np.uint8)
    gc[cv2.dilate(u8, np.ones((25, 25))) > 0] = cv2.GC_PR_FGD
    gc[cv2.erode(u8, np.ones((13, 13))) > 0] = cv2.GC_FGD
    gc[(cv2.dilate(u8, np.ones((61, 61))) > 0) & ~(cv2.dilate(u8, np.ones((31, 31))) > 0)] = cv2.GC_BGD
    ys, xs = np.nonzero(u8)
    y0, y1, x0, x1 = max(ys.min() - 80, 0), min(ys.max() + 80, H), max(xs.min() - 80, 0), min(xs.max() + 80, W)
    sub = gc[y0:y1, x0:x1].copy()
    bgd, fgd = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
    cv2.grabCut(cv2.cvtColor(base_rgb[y0:y1, x0:x1], cv2.COLOR_RGB2BGR), sub, None, bgd, fgd, 6, cv2.GC_INIT_WITH_MASK)
    skin = np.zeros((H, W), bool)
    skin[y0:y1, x0:x1] = np.isin(sub, (cv2.GC_FGD, cv2.GC_PR_FGD))
    skin = largest(skin)
    return cv2.morphologyEx(skin.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9))) > 0


def largest(m):
    n, lbl, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), connectivity=8)
    return lbl == (1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))) if n > 1 else m.astype(bool)


def fabric_mask(rgb8, alpha, skin_base, base_rgb):
    """Soft 0..1 mask of hijab fabric (incl. a ciput of the same piece) inside an RGBA layer.
    Excludes the face skin the layer still shows and any studio backdrop it carries."""
    H, W = alpha.shape
    lab = cv2.cvtColor(rgb8, cv2.COLOR_RGB2LAB).astype(np.float32)
    L, C = lab[..., 0] * 100 / 255, np.hypot(lab[..., 1] - 128, lab[..., 2] - 128)
    # skin the layer still shows = base skin where the layer did not change it
    blab = cv2.cvtColor(base_rgb, cv2.COLOR_RGB2LAB).astype(np.float32)
    same = np.sqrt(((lab - blab) ** 2).sum(-1)) < 10
    # fabric colour = median of solid pixels well away from the face
    ref = np.median(lab[(alpha > 250) & ~ellipse((H, W), 1.4) & (L > 0)], axis=0)
    skin_ref = np.median(lab[ellipse((H, W), 0.7) & skin_base], axis=0)
    w = np.array([0.5, 1.0, 1.0], np.float32)  # lightness matters less than hue (folds, shadows)
    d_fab = np.sqrt((((lab - ref) * w) ** 2).sum(-1))
    d_skin = np.sqrt((((lab - skin_ref) * w) ** 2).sum(-1))
    # a face edited by the generator no longer matches the base, so also accept skin-coloured pixels
    # eyes, brows and lips can match warm fabrics, so the inner face is always skin
    inner = ellipse((H, W), 0.78)
    guess = skin_base & (same | (d_skin < d_fab) | inner)
    # refine the face edge with GrabCut (colour models of this layer's skin vs fabric, not just means)
    gc = np.full((H, W), cv2.GC_BGD, np.uint8)           # GrabCut "foreground" here = skin
    gc[skin_base] = np.where(guess[skin_base], cv2.GC_PR_FGD, cv2.GC_PR_BGD)
    gc[skin_base & inner] = cv2.GC_FGD
    gc[skin_base & same & (d_skin < d_fab)] = cv2.GC_FGD
    sb = skin_base.astype(np.uint8)
    gc[(cv2.dilate(sb, np.ones((31, 31))) > 0) & ~skin_base & (alpha > 250)] = cv2.GC_BGD
    ys, xs = np.nonzero(sb)
    y0, y1, x0, x1 = ys.min() - 40, ys.max() + 40, xs.min() - 40, xs.max() + 40
    sub = gc[y0:y1, x0:x1].copy()
    bgd, fgd = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
    cv2.grabCut(cv2.cvtColor(rgb8[y0:y1, x0:x1], cv2.COLOR_RGB2BGR), sub, None, bgd, fgd, 5, cv2.GC_INIT_WITH_MASK)
    skin = np.zeros((H, W), bool)
    skin[y0:y1, x0:x1] = np.isin(sub, (cv2.GC_FGD, cv2.GC_PR_FGD))
    skin &= skin_base
    skin = largest(skin)
    # the face edge is a smooth curve
    skin = cv2.GaussianBlur(skin.astype(np.float32), (0, 0), 2.0) > 0.5
    skin = cv2.morphologyEx(skin.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3))).astype(bool)
    skin = cv2.morphologyEx(skin.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5))).astype(bool)
    # light neutral backdrop (+ its soft shadow) connected to the clearly-backdrop core
    core = (L > 84) & (C < 9) & (alpha > 0)
    grey = (L > 55) & (C < 9) & (alpha > 0)
    n, lbl = cv2.connectedComponents(grey.astype(np.uint8), connectivity=8)
    hit = np.unique(lbl[core])
    backdrop = np.isin(lbl, hit[hit > 0]) & ~skin_base
    hard = ((alpha > 0) & ~skin & ~backdrop).astype(np.uint8)
    hard = cv2.morphologyEx(hard, cv2.MORPH_OPEN, np.ones((3, 3)))
    n, lbl, st, _ = cv2.connectedComponentsWithStats(hard, connectivity=8)
    keep = np.zeros(n, bool)
    keep[1:] = st[1:, cv2.CC_STAT_AREA] >= 3000
    hard = keep[lbl].astype(np.float32)
    guide = cv2.cvtColor(rgb8, cv2.COLOR_RGB2GRAY).astype(np.float32) / 255
    soft = cv2.ximgproc.guidedFilter(guide, hard, 2, 1e-3)
    soft = np.clip((soft - 0.5) * 1.5 + 0.5, 0, 1)
    # along the layer's own transparent outline the colour is fabric: alpha already handles it
    outline = (alpha < 250) & (cv2.dilate(hard, np.ones((7, 7))) > 0) & ~cv2.dilate(skin.astype(np.uint8), np.ones((5, 5))).astype(bool) & ~backdrop
    soft[outline] = 1.0
    soft[alpha == 0] = 0
    # everything visible that is not fabric (face, backdrop): its border with the fabric gets unmixed
    return soft, (skin | (backdrop & (alpha > 0)))


def recolor(rgb8, fab, target_hex, sheen=0.0, skin=None):
    src = srgb_to_lin(rgb8.astype(np.float64) / 255)
    Y = lum(src)
    core = fab > 0.95
    Yref = max(float(np.median(Y[core])), 1e-4)
    tgt = srgb_to_lin(hex_rgb(target_hex))
    Yt = float(lum(tgt[None, None, :])[0, 0])
    gain = Yt / Yref
    # dark source -> light colour: light fabric shows less relative fold contrast and sheen
    expo = float(np.clip(1 - 0.12 * np.log2(gain), 0.6, 1)) if gain > 1 else 1.0
    # shading from the source light; denoise a little so dark sources do not band when brightened
    s = (Y / Yref).astype(np.float32)
    s = cv2.ximgproc.guidedFilter(s, s, 2, 1e-3 * float(np.median(s[core])) ** 2).astype(np.float64)
    s_max = float(np.percentile(s[core], 99.5))

    def colour(sh):
        sh = np.power(np.clip(sh, 0, s_max), expo)
        out = tgt[None, None, :] * sh[..., None]
        if sheen:
            # additive, colourless sheen on folds brighter than the median (dark fabrics)
            hi = np.clip(sh - 1.0, 0, None)[..., None]
            out = out + sheen * hi * Yt * 3.0 + sheen * 0.02 * hi
        knee = 0.82  # soft roll-off instead of hard clipping for light targets
        return np.where(out > knee, knee + (1 - knee) * (1 - np.exp(-(out - knee) / (1 - knee))), out)

    new = lin_to_srgb(colour(s)) * 255
    m = fab[..., None]
    res = rgb8.astype(np.float64) * (1 - m) + new * m
    if skin is not None:
        res = unmix_face_edge(res, src, fab, skin, colour, Yref)
    return np.clip(res + 0.5, 0, 255).astype(np.uint8)


def nconv(x, m, sigma):
    """Normalised Gaussian average of x over the pixels in mask m."""
    mf = m.astype(np.float32)
    w = cv2.GaussianBlur(mf, (0, 0), sigma)
    num = np.dstack([cv2.GaussianBlur((x[..., c] * mf).astype(np.float32), (0, 0), sigma) for c in range(3)])
    return num / np.maximum(w, 1e-6)[..., None], w


def unmix_face_edge(res, src, fab, skin, colour, Yref):
    """`skin` = all visible non-fabric (face, backdrop). A border pixel is p = f*fabric + (1-f)*skin. Recolour only the fabric share:
    p' = (1-f)*Sk + f*colour(Yfabric / Yref). Used where fabric and skin colours differ enough to
    estimate f (dark or saturated sources); elsewhere the soft-mask blend is kept."""
    sk = skin.astype(np.uint8)
    band = (cv2.dilate(sk, np.ones((9, 9))) > 0) & ~(cv2.erode(sk, np.ones((3, 3))) > 0)
    fab_in = (fab > 0.98) & ~(cv2.dilate(sk, np.ones((9, 9))) > 0)
    skin_in = cv2.erode(sk, np.ones((7, 7))) > 0
    F, wf = nconv(src, fab_in, 6)
    Sk, ws = nconv(src, skin_in, 6)
    d = F - Sk
    f = np.clip(((src - Sk) * d).sum(-1) / np.maximum((d * d).sum(-1), 1e-8), 0, 1)
    contrast = np.linalg.norm(d, axis=-1) / (np.linalg.norm(F, axis=-1) + np.linalg.norm(Sk, axis=-1) + 1e-6)
    trust = np.clip((contrast - 0.25) / 0.2, 0, 1) * np.clip(np.minimum(wf, ws) * 20, 0, 1)
    rest = src - (1 - f)[..., None] * Sk                      # fabric share of the pixel
    sh = lum(np.clip(rest, 0, None)) / np.maximum(f, 1e-3) / Yref
    edge_lin = (1 - f)[..., None] * Sk + f[..., None] * colour(sh)
    edge = lin_to_srgb(edge_lin) * 255
    t = trust[..., None]
    out = res.copy()
    out[band] = (t * edge + (1 - t) * res)[band]
    return out


def thumb_from(base, under, layer_rgba, box, size=(360, 480)):
    c = base.copy()
    for u in under:
        c.alpha_composite(u)
    c.alpha_composite(layer_rgba)
    return c.crop(box).convert('RGB').resize(size, Image.LANCZOS)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--only')
    ap.add_argument('--qa')
    ap.add_argument('--colors', help='comma list: only (re)render these colour ids')
    args = ap.parse_args()
    cfg = json.load(open(os.path.join(ROOT, 'data', 'recolor.json'), encoding='utf-8'))
    palette = {c['id']: c for c in cfg['palette']}
    out_dir = os.path.join(ROOT, 'assets', 'layers', 'hijabs', 'colors')
    th_dir = os.path.join(ROOT, 'assets', 'thumbnails', 'colors')
    os.makedirs(out_dir, exist_ok=True)
    os.makedirs(th_dir, exist_ok=True)
    base = Image.open(os.path.join(ROOT, cfg['thumbnail']['base'])).convert('RGBA')
    under = [Image.open(os.path.join(ROOT, p)).convert('RGBA') for p in cfg['thumbnail']['under']]
    box = tuple(cfg['thumbnail']['box'])
    base_rgb = np.ascontiguousarray(np.array(base)[..., :3])
    skin_base = skin_mask(base_rgb, np.array(Image.open(os.path.join(ROOT, cfg['skinSeed'])).convert('RGBA')))
    qa_rows = []
    for st in cfg['styles']:
        if args.only and st['id'] != args.only:
            continue
        im = Image.open(os.path.join(ROOT, st['source'])).convert('RGBA')
        arr = np.array(im)
        rgb8, alpha = arr[..., :3].copy(), arr[..., 3]
        fab, skin = fabric_mask(rgb8, alpha, skin_base, base_rgb)
        row = []
        for cid in st['colors']:
            if args.colors and cid not in args.colors.split(','):
                continue
            c = palette[cid]
            name = f"{st['id']}-{cid}"
            if cid == st.get('sourceColor'):
                # the delivered layer is the source colour: only a matching thumbnail is made
                img = im
            else:
                rgb = recolor(rgb8, fab, c['hex'], sheen=c.get('sheen', 0.0), skin=skin)
                img = Image.fromarray(np.dstack([rgb, alpha]), 'RGBA')
                img.save(os.path.join(out_dir, name + '.webp'), 'WEBP', quality=88, method=6, exact=True)
            t = thumb_from(base, under, img, box)
            t.save(os.path.join(th_dir, name + '.webp'), 'WEBP', quality=82, method=6)
            row.append((c['name'], t))
            print('wrote', name)
        if args.qa:
            src_t = thumb_from(base, under, im, box)
            m = Image.fromarray((fab * 255).astype(np.uint8)).crop(box).resize((360, 480))
            qa_rows.append((st, [('Sumber: ' + st['sourceColorName'], src_t), ('Mask kain', m.convert('RGB'))] + row))
    if args.qa and qa_rows:
        os.makedirs(args.qa, exist_ok=True)
        cols = max(len(r[1]) for r in qa_rows)
        sheet = Image.new('RGB', (cols * 364 + 4, len(qa_rows) * 510 + 4), (250, 248, 244))
        from PIL import ImageDraw
        d = ImageDraw.Draw(sheet)
        for r, (st, tiles) in enumerate(qa_rows):
            for i, (label, t) in enumerate(tiles):
                x, y = 4 + i * 364, 4 + r * 510
                sheet.paste(t, (x, y))
                d.text((x + 2, y + 484), label, fill=(40, 30, 30))
        sheet.save(os.path.join(args.qa, 'recolor-sheet.jpg'), quality=88)
        print('qa sheet', os.path.join(args.qa, 'recolor-sheet.jpg'))


if __name__ == '__main__':
    sys.exit(main())
