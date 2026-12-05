"""TopShirts illustrated-design toolkit (2026-12-05). Runs in the LOCAL cloud workspace (not the Composio workbench).
Usage:
  import sys; sys.path.insert(0, "<dir of this file>"); import illus as I   # use I.GOLD, I.compose ... (palette exists only after I.setup)
  setup(work_dir, lib_path)   # lib_path = topshirts_lib.py downloaded from Drive; fetches fonts via npm (needs scipy)
  prompt = art_prompt("a grumpy hedgehog in a bathrobe holding a coffee mug")   # send to KIE nano-banana-2, 1:1, 2K, png
  out, bbox = compose(key, art_png_path, above_elements, below_elements, out_dir)
  preview(out, jpg)            # dark-tee preview to LOOK at with Read
Elements use the lib's v2 format: ('arc', text, font, color, rel, {track, bend}), ('text', text, font, color, rel, {shadow, depth, pull, track}).
Proven layout: above = [('arc','<ANIMAL> MODE','Rye',GOLD,.75-.9,{'track':.08,'bend':1.0})];
below = [('text','<Script Word>','Yellowtail',TERRA,.65-.95,{'shadow':RUST,'depth':.05}), ('text','<CAPS LINE>','Bebas',CREAM,.6-.85,{'track':.12-.15})].
"""
import os, subprocess, glob, tarfile, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage

STYLE = ("Vintage retro sticker illustration for a t-shirt print: {s}. Bold clean cartoon style, thick confident outlines, "
 "warm retro palette of cream, mustard gold, terracotta orange, sage green and dusty pink, subtle halftone shading, "
 "cute funny expression, full body, centered, entire character surrounded by a thick solid cream-white sticker border. "
 "Flat solid pure magenta (#FF00FF) background filling the whole image, no shadow on background, no text, no letters, no words, no logos.")
def art_prompt(subject): return STYLE.format(s=subject)

_FONTS = {'Bebas': ('bebas-neue', 'bebas-neue-latin-400-normal.woff'), 'Yellowtail': ('yellowtail', 'yellowtail-latin-400-normal.woff'),
 'Playfair': ('playfair-display', 'playfair-display-latin-900-normal.woff'), 'AlfaSlab': ('alfa-slab-one', 'alfa-slab-one-latin-400-normal.woff'),
 'Rye': ('rye', 'rye-latin-400-normal.woff'), 'Allura': ('allura', 'allura-latin-400-normal.woff'),
 'DMSerif': ('dm-serif-display', 'dm-serif-display-latin-400-normal.woff'), 'Abril': ('abril-fatface', 'abril-fatface-latin-400-normal.woff'),
 'GreatVibes': ('great-vibes', 'great-vibes-latin-400-normal.woff')}
W, H = 4500, 5400
def setup(work_dir, lib_path):
    fd = os.path.join(work_dir, 'fonts2'); os.makedirs(fd, exist_ok=True); npm = os.path.join(work_dir, 'npm'); os.makedirs(npm, exist_ok=True)
    for name, (pkg, fn) in _FONTS.items():
        dst = f'{fd}/{name}.woff'
        if os.path.exists(dst): continue
        subprocess.run(['npm', 'pack', f'@fontsource/{pkg}@5.3.0', '--silent'], cwd=npm, check=True, capture_output=True)
        tgz = glob.glob(f'{npm}/fontsource-{pkg}-*.tgz')[0]
        with tarfile.open(tgz) as t: open(dst, 'wb').write(t.extractfile(f'package/files/{fn}').read())
    os.environ['TS_FONTS'] = fd
    src = open(lib_path).read(); a = src.index('MAXW, MAXH, TOP'); b = src.index('def preview')
    g = globals(); g['D'] = work_dir; exec(src[a:b], g)

def cutout(path, tol=70):
    """Remove the flat magenta-ish background. The background color is sampled from the image border
    (KIE sometimes returns a duller magenta), so it works for any flat backdrop."""
    im = Image.open(path).convert('RGBA'); arr = np.array(im).astype(int)[..., :3]
    edge = np.concatenate([arr[0], arr[-1], arr[:, 0], arr[:, -1]])
    bgc = np.median(edge, axis=0)
    dist = np.sqrt(((arr - bgc) ** 2).sum(-1))
    near = dist < tol
    lab, n = ndimage.label(near)
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    bg = np.isin(lab, list(border))
    # enclosed pockets of background (e.g. inside an open beak): very close to the bg color and not tiny
    holes = ndimage.binary_opening(dist < tol * 0.6, iterations=3)
    bg = ndimage.binary_dilation(bg | holes, iterations=3)
    im.putalpha(Image.fromarray(np.where(bg, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)))
    return im.crop(im.getbbox())

def tiles_for(elements, gap=90):
    tiles = []
    for e in elements:
        k = e[0]
        if k == 'text': t = _text_tile(e[1], e[2], e[3], e[4], e[5] if len(e) > 5 else {})
        elif k == 'arc': t = _arc_tile(e[1], e[2], e[3], e[4], e[5] if len(e) > 5 else {})
        elif k == 'rule': t = _rule_tile(e[1], e[2], e[3] if len(e) > 3 else {})
        o = e[-1] if isinstance(e[-1], dict) else {}
        tiles.append((t, o.get('pull', 0)))
    ys, y, prev = [], 0, None
    for t, p in tiles:
        if prev is not None: y += gap - int(p * t.height)
        ys.append((t, y)); y += t.height; prev = t
    cw = max(t.width for t, _ in ys); c = Image.new('RGBA', (cw, y), (0, 0, 0, 0))
    for t, yy in ys: c.alpha_composite(t, ((cw - t.width) // 2, max(0, yy)))
    return c.crop(c.getbbox())

def compose(key, art_path, above, below, out_dir, art_w=0.72):
    art = cutout(art_path); parts = []
    if above: parts.append(tiles_for(above))
    aw = int(3900 * art_w); parts.append(art.resize((aw, int(art.height * aw / art.width)), Image.LANCZOS))
    if below: parts.append(tiles_for(below))
    gap = 110; tw = max(p.width for p in parts); th = sum(p.height for p in parts) + gap * (len(parts) - 1)
    c = Image.new('RGBA', (tw, th), (0, 0, 0, 0)); y = 0
    for p in parts: c.alpha_composite(p, ((tw - p.width) // 2, y)); y += p.height + gap
    s = min(1, 4400 / c.height, 3950 / c.width)
    if s < 1: c = c.resize((int(c.width * s), int(c.height * s)), Image.LANCZOS)
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0)); img.alpha_composite(c, ((W - c.width) // 2, 350))
    a = np.array(img); m = (a[..., 0] > 170) & (a[..., 2] > 170) & (a[..., 1] < 110); a[m, 3] = 0; img = Image.fromarray(a)
    out = f'{out_dir}/{key}.png'; img.save(out, compress_level=6); return out, img.getbbox()

def preview(path, out, bg='#1d1d22', width=450):
    im = Image.open(path); b = Image.new('RGBA', im.size, bg); b.alpha_composite(im)
    b.convert('RGB').resize((width, int(width * H / W))).save(out, quality=85)
