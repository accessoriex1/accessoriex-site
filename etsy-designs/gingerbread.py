"""Grandma's Sweetest Batch - personalized gingerbread design.
usage: python3 gingerbread.py "Grandma's" "Ava,Noah,Mia,Leo" out.png
"""
import sys, os, json
from playwright.sync_api import sync_playwright

FONTS = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'fonts'))
def ff(pkg, file): return f"file://{FONTS}/fontsource-{pkg}-5.3.0/package/files/{file}"

BROWN, DARK, DOUGH, ICING = '#7A3E1D', '#8A4B22', '#D38B4F', '#FFFDF7'
RED, GREEN, PINK, GOLD = '#C8323A', '#3E7A4A', '#F2A1A8', '#D8A847'

def cookie(acc):
    o = []
    # outline then fill (same skeleton)
    for col, extra in ((DARK, 12), (DOUGH, 0)):
        o.append(f'<g stroke="{col}" stroke-linecap="round" fill="{col}">'
                 f'<line x1="-30" y1="-25" x2="-98" y2="5" stroke-width="{58+extra}"/>'
                 f'<line x1="30" y1="-25" x2="98" y2="5" stroke-width="{58+extra}"/>'
                 f'<line x1="-24" y1="40" x2="-46" y2="122" stroke-width="{62+extra}"/>'
                 f'<line x1="24" y1="40" x2="46" y2="122" stroke-width="{62+extra}"/>'
                 f'<ellipse cx="0" cy="12" rx="{56+extra/2}" ry="{72+extra/2}" stroke="none"/>'
                 f'<circle cx="0" cy="-92" r="{62+extra/2}" stroke="none"/></g>')
    # icing squiggles at wrists/ankles
    def squig(x, y, ang):
        return (f'<path transform="translate({x},{y}) rotate({ang})" d="M-22 0 q5.5 -9 11 0 t11 0 t11 0 t11 0" '
                f'fill="none" stroke="{ICING}" stroke-width="5.5" stroke-linecap="round"/>')
    o += [squig(-96, 4, 70), squig(96, 4, -70), squig(-46, 118, 12), squig(46, 118, -12)]
    # face
    o.append(f'<circle cx="-21" cy="-98" r="7" fill="#3B2314"/><circle cx="21" cy="-98" r="7" fill="#3B2314"/>'
             f'<circle cx="-18" cy="-101" r="2.4" fill="#fff"/><circle cx="24" cy="-101" r="2.4" fill="#fff"/>'
             f'<path d="M-15 -78 q15 14 30 0" fill="none" stroke="#3B2314" stroke-width="5" stroke-linecap="round"/>'
             f'<ellipse cx="-36" cy="-80" rx="11" ry="7" fill="{PINK}"/><ellipse cx="36" cy="-80" rx="11" ry="7" fill="{PINK}"/>')
    # buttons
    o.append(f'<circle cx="0" cy="-4" r="8.5" fill="{RED}"/><circle cx="0" cy="24" r="8.5" fill="{GREEN}"/>'
             f'<circle cx="0" cy="52" r="8.5" fill="{RED}"/>')
    if acc == 'beanie':
        o.append(f'<path d="M-60 -120 C-58 -190 58 -190 60 -120 Z" fill="{RED}"/>'
                 f'<rect x="-66" y="-132" width="132" height="24" rx="12" fill="{ICING}"/>'
                 f'<g stroke="{ICING}" stroke-width="3" opacity=".55"><line x1="-30" y1="-170" x2="-28" y2="-134"/><line x1="0" y1="-178" x2="0" y2="-134"/><line x1="30" y1="-170" x2="28" y2="-134"/></g>'
                 f'<circle cx="0" cy="-182" r="18" fill="{ICING}"/>')
    elif acc == 'bow':
        o.append(f'<g transform="translate(34,-146) rotate(18)"><path d="M0 0 C-30 -28 -52 -6 -44 12 C-36 26 -12 14 0 0Z" fill="{RED}"/>'
                 f'<path d="M0 0 C30 -28 52 -6 44 12 C36 26 12 14 0 0Z" fill="{RED}"/><circle r="10" fill="#A9242B"/></g>')
    elif acc == 'scarf':
        o.append(f'<g><path d="M-48 -38 Q0 -20 48 -38 L50 -20 Q0 -2 -50 -20Z" fill="{GREEN}"/>'
                 f'<path d="M22 -26 L46 34 L24 40 L6 -22Z" fill="{GREEN}"/>'
                 f'<g stroke="{ICING}" stroke-width="5"><line x1="-30" y1="-30" x2="-30" y2="-14"/><line x1="-6" y1="-27" x2="-6" y2="-11"/><line x1="30" y1="-31" x2="30" y2="-14"/><line x1="30" y1="12" x2="50" y2="8"/><line x1="25" y1="26" x2="45" y2="22"/></g></g>')
    elif acc == 'earmuffs':
        o.append(f'<path d="M-58 -112 C-50 -176 50 -176 58 -112" fill="none" stroke="{GOLD}" stroke-width="10" stroke-linecap="round"/>'
                 f'<circle cx="-60" cy="-106" r="22" fill="{RED}"/><circle cx="60" cy="-106" r="22" fill="{RED}"/>'
                 f'<circle cx="-64" cy="-112" r="7" fill="#E8636A"/><circle cx="56" cy="-112" r="7" fill="#E8636A"/>')
    elif acc == 'holly':
        o.append(f'<g transform="translate(-30,-150)"><path d="M0 0 C-14 -20 -42 -20 -52 -8 C-36 -6 -22 8 0 0Z" fill="{GREEN}"/>'
                 f'<path d="M0 0 C10 -22 36 -28 50 -18 C36 -10 24 6 0 0Z" fill="{GREEN}"/>'
                 f'<circle cx="-6" cy="-6" r="9" fill="{RED}"/><circle cx="8" cy="-10" r="9" fill="{RED}"/><circle cx="2" cy="4" r="8" fill="{RED}"/></g>')
    elif acc == 'bowtie':
        o.append(f'<g transform="translate(0,-28)"><path d="M0 0 L-30 -16 L-30 16Z" fill="{GREEN}"/><path d="M0 0 L30 -16 L30 16Z" fill="{GREEN}"/>'
                 f'<circle r="8" fill="#2F5E39"/></g>')
    return ''.join(o)

ACCS = ['beanie', 'bow', 'scarf', 'earmuffs', 'holly', 'bowtie']

def sparkle(x, y, r, c=GOLD):
    return (f'<path d="M{x} {y-r} Q{x+r*.15} {y-r*.15} {x+r} {y} Q{x+r*.15} {y+r*.15} {x} {y+r} '
            f'Q{x-r*.15} {y+r*.15} {x-r} {y} Q{x-r*.15} {y-r*.15} {x} {y-r}Z" fill="{c}"/>')

def candy(x, y, s=1):
    d = "M8 44 L8 -6 C8 -30 -24 -30 -24 -8"
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="{d}" fill="none" stroke="{DARK}" stroke-width="19" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{ICING}" stroke-width="13" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{RED}" stroke-width="13" stroke-dasharray="8 8"/></g>')

def build(title, names):
    n = len(names)
    rows = [names] if n <= 4 else [names[:3], names[3:]]
    W = 1500
    svg, txt = [], []
    y0 = 580
    idx = 0
    for r, row in enumerate(rows):
        k = len(row); gap = min(340, 1360 / k); x0 = W / 2 - gap * (k - 1) / 2
        cy = y0 + r * 500
        for i, nm in enumerate(row):
            x = x0 + i * gap
            svg.append(f'<g transform="translate({x},{cy}) scale({1.0 if k<=3 else 0.95})">{cookie(ACCS[idx % 6])}</g>')
            sw = gap - 76
            txt.append(f'<div class="nm" style="left:{x-sw/2}px;width:{sw}px;top:{cy+168}px">{nm}</div>')
            if i < k - 1:
                svg.append(candy(x + gap / 2, cy + 205, 1.0))
            idx += 1
    H = y0 + len(rows) * 500 + 30
    for (x, y, r) in [(150, 170, 28), (1350, 160, 28), (105, 330, 16), (1395, 320, 16)]:
        if r: svg.append(sparkle(x, y, r))
    html = f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:PC;src:url({ff('pacifico','pacifico-latin-400-normal.woff2')})}}
@font-face{{font-family:FR;font-weight:600;src:url({ff('fredoka','fredoka-latin-600-normal.woff2')})}}
@font-face{{font-family:PB;src:url({ff('playball','playball-latin-400-normal.woff2')})}}
html,body{{margin:0;background:transparent}}
#c{{position:relative;width:{W}px;height:{H}px}}
svg{{position:absolute;left:0;top:0}}
.t{{position:absolute;left:0;width:{W}px;text-align:center;white-space:nowrap}}
#a{{top:20px;font:400 190px/1.15 PC;color:{BROWN}}}
#b{{top:265px;font:600 84px/1 FR;letter-spacing:.24em;padding-left:.24em;box-sizing:border-box;color:{RED}}}
.nm{{position:absolute;width:340px;text-align:center;font:400 80px/1.3 PC;color:{BROWN};white-space:nowrap}}
</style></head><body><div id="c">
<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">{''.join(svg)}</svg>
<div class="t" id="a">{title}</div><div class="t" id="b">SWEETEST BATCH</div>{''.join(txt)}
</div></body></html>'''
    return html, H

def render(title, names, out):
    html, H = build(title, names)
    p = out.replace('.png', '.html'); open(p, 'w').write(html)
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1500, 'height': H}, device_scale_factor=3)
        pg.goto('file://' + os.path.abspath(p)); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(500)
        # shrink names that overflow their slot
        pg.evaluate('''()=>{for(const e of document.querySelectorAll('.nm')){let s=80;while(e.scrollWidth>e.clientWidth+1&&s>36){s-=2;e.style.fontSize=s+'px'}}}''')
        pg.locator('#c').screenshot(path=out, omit_background=True); b.close()

if __name__ == '__main__':
    render(sys.argv[1], [s.strip() for s in sys.argv[2].split(',') if s.strip()], sys.argv[3])
