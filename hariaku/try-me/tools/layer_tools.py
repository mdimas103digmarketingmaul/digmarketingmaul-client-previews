#!/usr/bin/env python3
"""Local, zero-credit helpers for the Try Me POC layer stack.

  python3 -I tools/layer_tools.py validate              # check every ready layer against catalog.canvas
  python3 -I tools/layer_tools.py composite [OUT_DIR]   # render all hijab x top x bottom combos + contact sheet + zoom crops

Run from hariaku/try-me/. Needs Pillow (pip install pillow, e.g. in a throwaway venv).
Only reads files listed in data/catalog.json; never calls a network service.
"""
import itertools, json, os, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
CATS = ('hijab', 'top', 'bottom')
# Inspection crops as fractions of the canvas (x0, y0, x1, y1). Tuned once the master exists.
ZOOMS = {
    'head-neck': (.33, .05, .67, .26),
    'shoulders': (.20, .17, .80, .40),
    'waist':     (.22, .44, .78, .62),
    'hands':     (.22, .48, .78, .62),
    'feet':      (.30, .80, .70, .96),
}


def load_catalog():
    with open(os.path.join(ROOT, 'data', 'catalog.json'), encoding='utf-8') as f:
        return json.load(f)


def path_of(src):
    return os.path.normpath(os.path.join(ROOT, src))


def ready(layers):
    return [l for l in layers or [] if l.get('src')]


def validate():
    from PIL import Image
    cat = load_catalog()
    W, H = cat['canvas']['width'], cat['canvas']['height']
    problems, checked = [], 0
    entries = [('stage:' + s['id'], [s], False) for s in cat['stage']]
    entries += [(it['id'], it['layers'], True) for it in cat['items']]
    # colour variants: every colour file that is not simply the item's own layer (hijab recolours in
    # assets/layers/hijabs/colors/, top colour photos in assets/layers/tops/colors/)
    entries += [(it['id'] + ':' + c['id'], [{'src': c['src']}], True)
                for it in cat['items'] for c in it.get('colors', [])
                if c.get('src') and c['src'] not in {l.get('src') for l in it['layers']}]
    for o in cat.get('overrides', []):
        entries.append(('override:' + json.dumps(o.get('when')), o.get('layers', []), True))
    for name, layers, needs_alpha in entries:
        for l in ready(layers):
            p = path_of(l['src'])
            checked += 1
            if not os.path.exists(p):
                problems.append(f'{name}: missing file {l["src"]}')
                continue
            im = Image.open(p)
            if im.size != (W, H):
                problems.append(f'{name}: {l["src"]} is {im.size[0]}x{im.size[1]}, expected {W}x{H}')
            if needs_alpha:
                if im.mode not in ('RGBA', 'LA', 'PA'):
                    problems.append(f'{name}: {l["src"]} has no alpha channel ({im.mode})')
                    continue
                a = im.getchannel('A')
                lo, hi = a.getextrema()
                if hi == 0:
                    problems.append(f'{name}: {l["src"]} is fully transparent')
                if lo == 255:
                    problems.append(f'{name}: {l["src"]} is fully opaque (garment layers must be cut out)')
                bbox = a.point(lambda v: 255 if v > 8 else 0).getbbox()
                if bbox and (bbox[0] == 0 or bbox[2] == W):
                    problems.append(f'{name}: {l["src"]} touches the left/right canvas edge (stray pixels?) bbox={bbox}')
                # stray specks: separate alpha islands (8-connected, alpha > 16) much smaller than the main garment mass
                ys = a.point(lambda v: 1 if v > 16 else 0)
                w0, h0 = ys.size
                px = ys.load()
                seen = bytearray(w0 * h0)
                sizes = []
                for y in range(0, h0, 1):
                    for x in range(w0):
                        if px[x, y] and not seen[y * w0 + x]:
                            stack, n = [(x, y)], 0
                            seen[y * w0 + x] = 1
                            while stack:
                                cx, cy = stack.pop(); n += 1
                                for nx, ny in ((cx + 1, cy), (cx - 1, cy), (cx, cy + 1), (cx, cy - 1),
                                               (cx + 1, cy + 1), (cx - 1, cy - 1), (cx + 1, cy - 1), (cx - 1, cy + 1)):
                                    if 0 <= nx < w0 and 0 <= ny < h0 and px[nx, ny] and not seen[ny * w0 + nx]:
                                        seen[ny * w0 + nx] = 1; stack.append((nx, ny))
                            sizes.append(n)
                small = [n for n in sizes if n < 500]
                if small:
                    problems.append(f'{name}: {l["src"]} has {len(small)} isolated alpha speck(s) < 500 px; review the mask')
    print(f'checked {checked} layer file(s) against {W}x{H}')
    for p in problems:
        print('  !', p)
    if not checked:
        print('  (no ready layers yet: catalog is in pending state)')
    return 1 if problems else 0


def compose(cat, combo):
    from PIL import Image
    W, H = cat['canvas']['width'], cat['canvas']['height']
    stack = [(s['z'], s['src']) for s in cat['stage'] if s.get('src')]
    items = {it['id']: it for it in cat['items']}
    state = dict(zip(CATS, combo))
    for c in CATS:
        stack += [(l['z'], l['src']) for l in ready(items[state[c]]['layers'])]
    for o in cat.get('overrides', []):
        if all(state.get(k) == v for k, v in (o.get('when') or {}).items()):
            stack += [(l['z'], l['src']) for l in ready(o.get('layers'))]
    canvas = Image.new('RGBA', (W, H), (239, 230, 216, 255))
    for _, src in sorted(stack, key=lambda t: t[0]):
        layer = Image.open(path_of(src)).convert('RGBA')
        if layer.size != (W, H):
            raise SystemExit(f'{src} is {layer.size}, expected {(W, H)}; run validate first')
        canvas.alpha_composite(layer)
    return canvas.convert('RGB')


def composite(out_dir):
    from PIL import Image, ImageDraw
    cat = load_catalog()
    W, H = cat['canvas']['width'], cat['canvas']['height']
    by = {c: [it['id'] for it in cat['items'] if it['category'] == c] for c in CATS}
    combos = list(itertools.product(*(by[c] for c in CATS)))
    os.makedirs(out_dir, exist_ok=True)
    thumbs = []
    for combo in combos:
        name = '__'.join(combo)
        img = compose(cat, combo)
        img.save(os.path.join(out_dir, name + '.jpg'), quality=92)
        for zname, (x0, y0, x1, y1) in ZOOMS.items():
            img.crop((int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H))).save(
                os.path.join(out_dir, f'{name}__zoom-{zname}.jpg'), quality=92)
        t = img.copy(); t.thumbnail((340, 510)); thumbs.append((name, t))
    cols = 4
    rows = (len(thumbs) + cols - 1) // cols
    sheet = Image.new('RGB', (cols * 340, rows * 540), 'white')
    d = ImageDraw.Draw(sheet)
    for i, (name, t) in enumerate(thumbs):
        x, y = (i % cols) * 340, (i // cols) * 540
        sheet.paste(t, (x, y))
        d.text((x + 6, y + 516), name, fill='black')
    sheet.save(os.path.join(out_dir, 'contact-sheet.jpg'), quality=90)
    # one inspection sheet per zoom area, all 8 combinations side by side
    for zname in ZOOMS:
        tiles = [Image.open(os.path.join(out_dir, f"{'__'.join(c)}__zoom-{zname}.jpg")) for c in combos]
        th = 300
        tiles = [t.resize((int(t.width * th / t.height), th)) for t in tiles]
        z = Image.new('RGB', (sum(t.width for t in tiles[:4]), th * 2 + 32), 'white')
        dz = ImageDraw.Draw(z)
        for i, t in enumerate(tiles):
            x = sum(u.width for u in tiles[(i // 4) * 4:i]); y = (i // 4) * (th + 16)
            z.paste(t, (x, y)); dz.text((x + 4, y + th + 1), '__'.join(combos[i]), fill='black')
        z.save(os.path.join(out_dir, f'zoom-{zname}.jpg'), quality=88)
    print(f'{len(combos)} combinations -> {out_dir}/contact-sheet.jpg (+ zoom crops)')


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'validate'
    if cmd == 'validate':
        sys.exit(validate())
    if cmd == 'composite':
        composite(sys.argv[2] if len(sys.argv) > 2 else os.path.join(ROOT, 'tools', 'out'))
        sys.exit(0)
    print(__doc__)
    sys.exit(2)
