"""Builds every SVG for the Ghost-of-Tsushima themed GitHub profile.

Run:  python3 build_assets.py
Output: assets/*.svg  (all self-contained, animated with pure CSS, reduced-motion aware)
"""
from pathlib import Path
from html import escape
import base64
import math
import random
from figure import figure

P = Path(__file__).parent
SRC_ART = P / 'assets'
A = SRC_ART / 'ghost'   # new folder = fresh URLs, so GitHub's image cache can't serve stale art
A.mkdir(parents=True, exist_ok=True)

# ── palette ────────────────────────────────────────────────────────────────
NIGHT = '#07090c'
INK = '#0d1014'
PANEL = '#12161b'
BLOOD = '#c2272d'
EMBER = '#e8503a'
GOLD = '#e2b25c'
PAMPAS = '#efe4c8'
BONE = '#d8d0bd'
MUTED = '#8f938f'
W, H = 1200, 640

STYLE = '''<style>
text{font-family:Georgia,'Times New Roman',serif}
.sans{font-family:'Segoe UI',Arial,Helvetica,sans-serif}
.mono{font-family:'SFMono-Regular',Consolas,'Liberation Mono',Menlo,monospace}
.jp{font-family:'Yu Mincho','Hiragino Mincho ProN','Noto Serif CJK JP','MS Mincho',serif}
.flap{transform-box:fill-box;transform-origin:0% 50%;animation:flap 4s ease-in-out infinite alternate}
.leaf{animation:drift 18s linear infinite}
.tumble{transform-box:fill-box;transform-origin:center;animation:tumble 2.6s ease-in-out infinite alternate}
.sway{transform-box:fill-box;transform-origin:50% 100%;animation:sway 5s ease-in-out infinite alternate}
.wind{stroke-dasharray:150 1100;animation:wind 14s linear infinite}
.fog{animation:fog 24s ease-in-out infinite alternate}
.pulse{animation:pulse 7s ease-in-out infinite alternate}
.tw{animation:tw 4s ease-in-out infinite alternate}
.ember{animation:ember 9s ease-out infinite}
.glint{animation:glint 8s ease-in-out infinite}
@keyframes flap{from{transform:skewY(-2.5deg)}to{transform:skewY(3deg) scaleX(1.03)}}
@keyframes drift{0%{transform:translate(0,0) rotate(0);opacity:0}8%{opacity:1}92%{opacity:1}100%{transform:translate(780px,340px) rotate(400deg);opacity:0}}
@keyframes tumble{from{transform:scale(1,.3) rotate(-25deg)}to{transform:scale(1,1) rotate(25deg)}}
@keyframes sway{from{transform:skewX(-3deg)}to{transform:skewX(7deg)}}
@keyframes wind{from{stroke-dashoffset:260}to{stroke-dashoffset:-1250}}
@keyframes fog{to{transform:translateX(80px)}}
@keyframes pulse{from{opacity:.72}to{opacity:1}}
@keyframes tw{from{opacity:.1}to{opacity:.95}}
@keyframes ember{0%{transform:translate(0,0);opacity:0}15%{opacity:.9}100%{transform:translate(70px,-190px);opacity:0}}
@keyframes glint{0%{transform:translateX(-320px);opacity:0}6%{opacity:1}42%{transform:translateX(1300px);opacity:1}48%,100%{transform:translateX(1300px);opacity:0}}
@media(prefers-reduced-motion:reduce){*{animation:none!important}}
</style>'''


def svg(w, h, title, body, defs=''):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-labelledby="t"><title id="t">{escape(title)}</title>{STYLE}'
            f'<defs>{defs}</defs>{body}</svg>')


def save(name, text):
    (A / name).write_text(text, encoding='utf-8')


def n(v):
    return f'{v:.1f}'.rstrip('0').rstrip('.')


# ── reusable pieces ────────────────────────────────────────────────────────
LEAF = ('<path d="M0-11L3-4L9-7L7 0L13 2L5 5L4 11L0 7L-5 11L-4 4L-12 1L-6-2L-8-8L-2-5Z"/>')


def leaf(x, y, s, dur, delay, color, tdur=2.6):
    return (f'<g transform="translate({n(x)} {n(y)})"><g class="leaf" style="animation-duration:{dur}s;animation-delay:-{delay}s">'
            f'<g transform="scale({s})"><g class="tumble" style="animation-duration:{tdur}s" fill="{color}">{LEAF}</g></g></g></g>')


def hanko(x, y, s, txt='侍', rot=-4):
    return (f'<g transform="translate({x} {y}) rotate({rot})"><rect width="{s}" height="{s}" rx="3" fill="{BLOOD}"/>'
            f'<rect x="3" y="3" width="{s-6}" height="{s-6}" rx="2" fill="none" stroke="#f3d9c9" stroke-opacity=".5" stroke-width="1.5"/>'
            f'<text x="{s/2}" y="{s*.74}" text-anchor="middle" font-size="{s*.62}" class="jp" fill="#f6e7d6">{txt}</text></g>')


def corners(w, h, m=18, l=28, col=GOLD, op=.55):
    return (f'<g fill="none" stroke="{col}" stroke-opacity="{op}" stroke-width="1.5">'
            f'<path d="M{m} {m+l}V{m}H{m+l}"/><path d="M{w-m-l} {m}H{w-m}V{m+l}"/>'
            f'<path d="M{m} {h-m-l}V{h-m}H{m+l}"/><path d="M{w-m-l} {h-m}H{w-m}V{h-m-l}"/></g>')


def make_ridge(r, base, amp, sharp):
    p = [r.uniform(0, 6.28) for _ in range(3)]
    fr = [r.uniform(.0035, .006), r.uniform(.011, .018), r.uniform(.03, .05)]

    def y(x):
        a = math.sin(x * fr[0] + p[0])
        v = (1 - 2 * abs(a)) * .55 if sharp else a * .6
        v += math.sin(x * fr[1] + p[1]) * .3 + math.sin(x * fr[2] + p[2]) * .12
        return base - amp * v
    pts = [(x, y(x)) for x in range(-20, W + 40, 14)]
    d = 'M' + ' L'.join(f'{x} {yy:.0f}' for x, yy in pts) + f' L{W+40} {H} L-20 {H}Z'
    return d, y


def torii(x, y, s, fill, op):
    return (f'<g transform="translate({x} {y}) scale({s})" fill="{fill}" opacity="{op}">'
            '<rect x="-23" y="-60" width="6" height="60"/><rect x="17" y="-60" width="6" height="60"/>'
            '<rect x="-29" y="-44" width="58" height="4"/><rect x="-31" y="-58" width="62" height="4"/>'
            '<path d="M-38 -66Q-31 -58 0 -58Q31 -58 38 -66L38 -72Q30 -64 0 -64Q-30 -64 -38 -72Z"/></g>')


def pampas(r, count, x0, x1, ybase, hmin, hmax, stalk, plume, left_low=False, sw=1.3, op=1.0):
    out = []
    for _ in range(count):
        x = r.uniform(x0, x1)
        h = r.uniform(hmin, hmax)
        if left_low:
            h *= .38 + .62 * min(1, max(0, x / W))
        dx = h * r.uniform(.05, .33)
        cx, cy = dx * .1, -h * .65
        ux, uy = dx - cx, -h - cy
        ln = math.hypot(ux, uy)
        ux, uy = ux / ln, uy / ln
        a0 = math.atan2(uy, ux) + .22      # droop with the wind
        L = h * .34
        parts = [f'<path d="M0 0Q{n(cx)} {n(cy)} {n(dx)} {n(-h)}" fill="none" stroke="{stalk}" stroke-width="{sw}"/>']
        ex, ey = dx + math.cos(a0) * L, -h + math.sin(a0) * L
        nx, ny = -math.sin(a0), math.cos(a0)
        mx, my = dx + math.cos(a0) * L * .5, -h + math.sin(a0) * L * .5
        parts.append(f'<path d="M{n(dx)} {n(-h)}Q{n(mx+nx*L*.16)} {n(my+ny*L*.16)} {n(ex)} {n(ey)}Q{n(mx-nx*L*.16)} {n(my-ny*L*.16)} {n(dx)} {n(-h)}Z" fill="{plume}" opacity=".35"/>')
        for k in range(5):
            ang = a0 + (k - 2) * .21 + r.uniform(-.05, .05)
            ll = L * r.uniform(.78, 1.02)
            ex, ey = dx + math.cos(ang) * ll, -h + math.sin(ang) * ll
            cx2, cy2 = dx + math.cos(ang - .18) * ll * .55, -h + math.sin(ang - .18) * ll * .55
            parts.append(f'<path d="M{n(dx)} {n(-h)}Q{n(cx2)} {n(cy2)} {n(ex)} {n(ey)}" fill="none" stroke="{plume}" stroke-width="1.2" stroke-linecap="round" opacity=".85"/>')
        d = r.uniform(4, 7.5)
        out.append(f'<g transform="translate({n(x)} {n(ybase)})" opacity="{op}"><g class="sway" style="animation-duration:{d:.1f}s;animation-delay:-{r.uniform(0, 7):.1f}s">{"".join(parts)}</g></g>')
    return ''.join(out)


# ── HERO ───────────────────────────────────────────────────────────────────
def hero():
    r = random.Random(2026)
    defs = f'''
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05070a"/><stop offset=".42" stop-color="#150d12"/><stop offset=".68" stop-color="#4a1a1f"/><stop offset=".86" stop-color="#9a3d27"/><stop offset="1" stop-color="#d98a45"/></linearGradient>
<radialGradient id="mglow"><stop offset="0" stop-color="#e03a3a" stop-opacity=".62"/><stop offset=".45" stop-color="#b3202a" stop-opacity=".22"/><stop offset="1" stop-color="#b3202a" stop-opacity="0"/></radialGradient>
<radialGradient id="moon" cx=".4" cy=".35" r=".8"><stop offset="0" stop-color="#e8483f"/><stop offset=".7" stop-color="#bf252c"/><stop offset="1" stop-color="#8f1b24"/></radialGradient>
<linearGradient id="haze" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9743f" stop-opacity="0"/><stop offset=".5" stop-color="#d9743f" stop-opacity=".22"/><stop offset="1" stop-color="#d9743f" stop-opacity="0"/></linearGradient>
<linearGradient id="gfog" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b1418" stop-opacity="0"/><stop offset="1" stop-color="#1b1418" stop-opacity=".9"/></linearGradient>
<radialGradient id="vig" cx=".5" cy=".5" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".7"/></radialGradient>
<radialGradient id="back" cx=".5" cy=".6" r=".6"><stop offset="0" stop-color="#e8503a" stop-opacity=".35"/><stop offset="1" stop-color="#e8503a" stop-opacity="0"/></radialGradient>
<linearGradient id="slash" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'''
    b = f'<rect width="{W}" height="{H}" fill="url(#sky)"/>'
    # stars
    for i in range(110):
        x, y = r.uniform(0, W), r.uniform(0, 330) ** 1.0
        cls = ' class="tw" style="animation-delay:-%.1fs;animation-duration:%.1fs"' % (r.uniform(0, 4), r.uniform(2.5, 6)) if i % 3 == 0 else ''
        b += f'<circle cx="{n(x)}" cy="{n(y)}" r="{r.choice([.6, .8, 1.1])}" fill="#f5e8d0" opacity=".45"{cls}/>'
    # moon
    b += f'<circle cx="905" cy="292" r="300" fill="url(#mglow)" class="pulse"/>'
    b += '<circle cx="905" cy="292" r="168" fill="none" stroke="#c2272d" stroke-opacity=".22"/><circle cx="905" cy="292" r="192" fill="none" stroke="#c2272d" stroke-opacity=".1"/>'
    b += '<circle cx="905" cy="292" r="136" fill="url(#moon)"/>'
    b += '<path d="M815 262Q860 250 905 262T995 258" stroke="#8f1b24" stroke-opacity=".5" fill="none"/><path d="M830 318Q880 306 930 320T990 314" stroke="#8f1b24" stroke-opacity=".4" fill="none"/>'
    # ridges + haze
    far, fy = make_ridge(r, 410, 70, True)
    mid, my = make_ridge(r, 470, 46, False)
    near, ny = make_ridge(r, 540, 30, False)
    b += f'<path d="{far}" fill="#3a1a20"/>'
    b += f'<rect x="-100" y="380" width="1500" height="110" fill="url(#haze)" class="fog"/>'
    b += torii(615, fy(615) + 8, 1.0, '#5a2127', .95)
    b += f'<path d="{mid}" fill="#1f1519"/>'
    b += f'<rect x="-100" y="430" width="1500" height="120" fill="url(#haze)" class="fog" style="animation-duration:30s;animation-direction:alternate-reverse"/>'
    b += f'<path d="{near}" fill="#0f1013"/>'
    # wind streaks
    for i, (d, dur, dl) in enumerate([('M40 130Q420 70 1180 150', 15, 0), ('M40 255Q500 190 1180 270', 18, 5), ('M40 360Q460 300 1180 380', 13, 9)]):
        b += f'<path class="wind" d="{d}" fill="none" stroke="{PAMPAS}" stroke-opacity=".22" stroke-width="1.2" style="animation-duration:{dur}s;animation-delay:-{dl}s"/>'
    # hill + samurai
    b += '<path d="M540 640V606Q760 566 905 572Q1060 578 1200 546V640Z" fill="#08090b"/>'
    b += '<ellipse cx="905" cy="505" rx="260" ry="190" fill="url(#back)"/>'
    b += f'<g transform="translate(772 138) scale(.79)">{figure()}</g>'
    # grass layers
    b += pampas(r, 62, -10, W + 10, 618, 70, 160, '#4a3a2a', '#b49462', left_low=True, sw=1, op=.8)
    b += pampas(r, 84, -10, W + 10, 640, 90, 220, '#6b5638', '#d9c28d', left_low=True, sw=1.2)
    # embers
    for i in range(26):
        x, y = r.uniform(560, 1190), r.uniform(470, 610)
        b += f'<circle cx="{n(x)}" cy="{n(y)}" r="{r.choice([1, 1.4, 1.9])}" fill="{GOLD}" class="ember" style="animation-delay:-{r.uniform(0, 9):.1f}s;animation-duration:{r.uniform(6, 12):.1f}s"/>'
    # leaves
    colors = [BLOOD, '#d2402f', '#8f1d24', EMBER, '#dba24a']
    for i in range(13):
        b += leaf(r.uniform(-40, 640), r.uniform(10, 300), r.choice([.5, .65, .8, 1, 1.2]), r.uniform(13, 22), r.uniform(0, 22), colors[i % 5], r.uniform(1.8, 3.2))
    b += f'<rect width="{W}" height="{H}" fill="url(#vig)"/>'
    # slash across the scene
    b += '<g class="glint"><path d="M-60 520L260 90" stroke="url(#slash)" stroke-width="2.4" fill="none" opacity=".75"/></g>'
    b += corners(W, H)
    # type
    b += f'<text x="72" y="84" font-size="13" letter-spacing="5" class="mono" fill="{GOLD}">ASURAA777  ·  冥人</text>'
    b += f'<path d="M72 104H150" stroke="{BLOOD}" stroke-width="3"/>'
    b += f'<text x="68" y="214" font-size="108" font-weight="700" letter-spacing="5" fill="{PAMPAS}">ADARSH</text>'
    b += f'<text x="70" y="318" font-size="108" font-weight="700" letter-spacing="5" fill="{PAMPAS}">AG</text>'
    b += hanko(268, 244, 78)
    b += f'<text x="72" y="376" font-size="29" font-style="italic" fill="{PAMPAS}">Honor the craft. Ship like a ghost.</text>'
    b += f'<text x="73" y="412" font-size="15" class="sans" fill="{BONE}" fill-opacity=".8">Cinematic web experiences · Creative Python tools</text>'
    b += f'<text x="73" y="436" font-size="15" class="sans" fill="{BONE}" fill-opacity=".8">Useful experiments · Built with quiet focus</text>'
    x = 72
    for label in ['PYTHON', 'JAVASCRIPT', 'REACT']:
        wd = len(label) * 8.6 + 26
        b += f'<rect x="{x}" y="470" width="{n(wd)}" height="28" rx="14" fill="#000" fill-opacity=".35" stroke="{GOLD}" stroke-opacity=".6"/>'
        b += f'<text x="{n(x + wd/2)}" y="489" text-anchor="middle" font-size="11" letter-spacing="2" class="mono" fill="{GOLD}">{label}</text>'
        x += wd + 12
    # vertical kanji
    b += f'<text x="1138" y="102" text-anchor="middle" font-size="34" class="jp" fill="{GOLD}" fill-opacity=".75">冥</text><text x="1138" y="146" text-anchor="middle" font-size="34" class="jp" fill="{GOLD}" fill-opacity=".75">人</text>'
    b += f'<path d="M1138 162V200" stroke="{BLOOD}" stroke-width="2"/>'
    save('hero-v2.svg', svg(W, H, 'Adarsh AG — Honor the craft. Ship like a ghost. A blood moon over a pampas field, a lone ronin and drifting red leaves.', b, defs))


# ── chapter headings ───────────────────────────────────────────────────────
def heading(slug, chapter, title, kanji, alt):
    defs = f'''<linearGradient id="ln" x1="0" x2="1"><stop offset="0" stop-color="{GOLD}" stop-opacity=".9"/><stop offset=".6" stop-color="{GOLD}" stop-opacity=".25"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></linearGradient>
<radialGradient id="g" cx=".08" cy=".5" r=".6"><stop offset="0" stop-color="{BLOOD}" stop-opacity=".25"/><stop offset="1" stop-color="{BLOOD}" stop-opacity="0"/></radialGradient>
<linearGradient id="slash" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity="1"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'''
    b = f'<rect width="1200" height="120" fill="{NIGHT}"/><rect width="1200" height="120" fill="url(#g)"/>'
    b += f'<text x="72" y="40" font-size="12" letter-spacing="6" class="mono" fill="{BLOOD}">{chapter}</text>'
    b += f'<text x="70" y="86" font-size="44" font-weight="700" letter-spacing="3" fill="{PAMPAS}">{escape(title)}</text>'
    b += f'<text x="1128" y="92" text-anchor="end" font-size="64" class="jp" fill="{GOLD}" fill-opacity=".14">{kanji}</text>'
    b += f'<path d="M72 106H128" stroke="{BLOOD}" stroke-width="3"/><path d="M128 106L1128 105L1128 106.6L128 107Z" fill="url(#ln)"/>'
    b += '<g class="glint" style="animation-duration:9s"><rect x="0" y="100" width="260" height="12" fill="url(#slash)" opacity=".55"/></g>'
    b += leaf(940, 30, .55, 17, 4, BLOOD) + leaf(1040, 20, .4, 21, 11, EMBER)
    save(f'h-{slug}.svg', svg(1200, 120, alt, b, defs))


# ── link pills ─────────────────────────────────────────────────────────────
def pill(slug, label, value, alt):
    wd = int((len(label) + len(value)) * 8.4 + 78)
    b = (f'<rect x=".75" y=".75" width="{wd-1.5}" height="38.5" rx="19.25" fill="{INK}" stroke="{GOLD}" stroke-opacity=".55" stroke-width="1.5"/>'
         f'<path d="M20 12L26 20L20 28L14 20Z" fill="{BLOOD}"/>'
         f'<text x="38" y="25" font-size="11.5" letter-spacing="2.4" class="mono" fill="{GOLD}">{escape(label)}</text>'
         f'<text x="{38 + len(label)*8.4 + 6}" y="25" font-size="11.5" letter-spacing="1" class="mono" fill="{BONE}">{escape(value)}</text>')
    save(f'pill-{slug}.svg', svg(wd, 40, alt, b))


# ── tale (project) cards ───────────────────────────────────────────────────
def motif(kind, r):
    g = ''
    if kind == 'atlas':
        for k in range(8):
            rad = 18 + k * 15
            pts = []
            for a in range(0, 361, 12):
                t = math.radians(a)
                rr = rad * (1 + .16 * math.sin(3 * t + k) + .08 * math.sin(5 * t))
                pts.append((470 + rr * math.cos(t) * 1.25, 125 + rr * math.sin(t)))
            d = 'M' + ' L'.join(f'{x:.0f} {y:.0f}' for x, y in pts) + 'Z'
            g += f'<path d="{d}" fill="none" stroke="{GOLD}" stroke-opacity="{.32 - k*.03:.2f}"/>'
        g += f'<circle cx="470" cy="125" r="4" fill="{BLOOD}"/>'
    elif kind == 'mayon':
        for k in range(6):
            y0 = 150 + k * 13
            d = 'M300 %d' % y0 + ''.join(f' Q{300+i*40+20} {y0 + (-6 if i % 2 == 0 else 6)} {300+i*40+40} {y0}' for i in range(8))
            g += f'<path d="{d}" fill="none" stroke="#8aa0ad" stroke-opacity="{.36 - k*.04:.2f}"/>'
        g += f'<path d="M420 148L520 148L506 164L434 164Z" fill="#1a1d22" stroke="{GOLD}" stroke-opacity=".5"/><path d="M470 148V74" stroke="{GOLD}" stroke-opacity=".6" stroke-width="2"/><path d="M473 80L510 140L473 140Z" fill="{PAMPAS}" fill-opacity=".28" stroke="{GOLD}" stroke-opacity=".4"/><path d="M467 88L436 140L467 140Z" fill="{PAMPAS}" fill-opacity=".18"/><path d="M470 74L492 80L470 86Z" fill="{BLOOD}"/>'
    elif kind == 'ascii':
        ramp = ' .:-=+*#%@'
        for row in range(9):
            line = ''
            for col in range(20):
                dx, dy = (col - 9.5) / 9.5, (row - 4) / 4.4
                d = math.hypot(dx, dy)
                v = max(0, 1 - d) ** .8 if d < 1 else 0
                line += ramp[min(9, int(v * 10))] if v > 0 else ' '
            g += f'<text x="385" y="{58 + row*17}" font-size="14" class="mono" fill="{BLOOD if row in (3,4,5) else GOLD}" fill-opacity=".42" xml:space="preserve" textLength="170">{escape(line)}</text>'
    elif kind == 'gmail':
        g += f'<rect x="400" y="70" width="140" height="92" rx="4" fill="none" stroke="{GOLD}" stroke-opacity=".5"/><path d="M400 74L470 124L540 74" fill="none" stroke="{GOLD}" stroke-opacity=".5"/><path d="M400 158L452 112M540 158L488 112" stroke="{GOLD}" stroke-opacity=".25"/>'
        g += f'<circle cx="470" cy="124" r="15" fill="{BLOOD}"/><circle cx="470" cy="124" r="11" fill="none" stroke="#f3d9c9" stroke-opacity=".5"/><text x="470" y="129" text-anchor="middle" font-size="12" fill="#f6e7d6">AG</text>'
    return g


def card(slug, num, title, desc, stack, kind, alt):
    r = random.Random(num)
    defs = f'''<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#14181d"/><stop offset="1" stop-color="#0a0c0f"/></linearGradient>
<radialGradient id="gl" cx=".85" cy=".3" r=".7"><stop offset="0" stop-color="{BLOOD}" stop-opacity=".28"/><stop offset="1" stop-color="{BLOOD}" stop-opacity="0"/></radialGradient>
<linearGradient id="slash" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".8"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'''
    b = f'<rect width="580" height="240" rx="6" fill="url(#bg)"/><rect width="580" height="240" rx="6" fill="url(#gl)"/>'
    b += motif(kind, r)
    b += f'<rect x=".75" y=".75" width="578.5" height="238.5" rx="6" fill="none" stroke="{GOLD}" stroke-opacity=".28"/>'
    b += corners(580, 240, 10, 18, GOLD, .7)
    b += f'<path d="M30 30V60" stroke="{BLOOD}" stroke-width="3"/>'
    b += f'<text x="44" y="43" font-size="12" letter-spacing="4" class="mono" fill="{BLOOD}">TALE {num}</text>'
    b += f'<text x="30" y="112" font-size="33" font-weight="700" letter-spacing="1" fill="{PAMPAS}">{title}</text>'
    b += f'<text x="31" y="146" font-size="16" font-style="italic" fill="{BONE}" fill-opacity=".85">{escape(desc)}</text>'
    b += f'<path d="M30 172H550" stroke="{GOLD}" stroke-opacity=".25"/>'
    b += f'<text x="31" y="203" font-size="12" letter-spacing="2" class="mono" fill="{GOLD}">{stack}</text>'
    b += f'<text x="550" y="203" text-anchor="end" font-size="12" letter-spacing="3" class="mono" fill="{BLOOD}">BEGIN ↗</text>'
    b += '<g class="glint" style="animation-duration:10s"><rect x="0" y="0" width="140" height="240" fill="url(#slash)" opacity=".05" transform="skewX(-20)"/></g>'
    save(f'{slug}.svg', svg(580, 240, alt, b, defs))


# ── stance cards (tech stack) ──────────────────────────────────────────────
def stance(slug, name, kanji, color, flavor, items, alt):
    defs = f'''<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#14181d"/><stop offset="1" stop-color="#0a0c0f"/></linearGradient>
<radialGradient id="gl" cx=".9" cy=".5" r=".6"><stop offset="0" stop-color="{color}" stop-opacity=".25"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>'''
    b = f'<rect width="580" height="190" rx="6" fill="url(#bg)"/><rect width="580" height="190" rx="6" fill="url(#gl)"/>'
    b += f'<text x="570" y="165" text-anchor="end" font-size="170" class="jp" fill="{color}" fill-opacity=".13">{kanji}</text>'
    b += f'<rect x=".75" y=".75" width="578.5" height="188.5" rx="6" fill="none" stroke="{color}" stroke-opacity=".35"/>'
    b += f'<path d="M30 28V58" stroke="{color}" stroke-width="3"/>'
    b += f'<text x="44" y="41" font-size="12" letter-spacing="4" class="mono" fill="{color}">{name} STANCE</text>'
    b += f'<text x="30" y="92" font-size="21" font-style="italic" fill="{PAMPAS}">{escape(flavor)}</text>'
    x = 30
    for it in items:
        wd = len(it) * 7.9 + 24
        b += f'<rect x="{n(x)}" y="122" width="{n(wd)}" height="30" rx="15" fill="#000" fill-opacity=".4" stroke="{color}" stroke-opacity=".7"/>'
        b += f'<text x="{n(x + wd/2)}" y="142" text-anchor="middle" font-size="11.5" letter-spacing="1.4" class="mono" fill="{PAMPAS}">{escape(it)}</text>'
        x += wd + 10
    save(f'{slug}.svg', svg(580, 190, alt, b, defs))


# ── footer: haiku ──────────────────────────────────────────────────────────
def footer():
    r = random.Random(88)
    defs = f'''<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05070a"/><stop offset=".6" stop-color="#25121a"/><stop offset="1" stop-color="#8a3425"/></linearGradient>
<radialGradient id="mg"><stop offset="0" stop-color="#e03a3a" stop-opacity=".5"/><stop offset="1" stop-color="#e03a3a" stop-opacity="0"/></radialGradient>
<radialGradient id="vig" cx=".5" cy=".5" r=".8"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".65"/></radialGradient>'''
    b = f'<rect width="1200" height="360" fill="url(#sky)"/>'
    for i in range(60):
        b += f'<circle cx="{n(r.uniform(0,1200))}" cy="{n(r.uniform(0,200))}" r="{r.choice([.6,.9])}" fill="#f5e8d0" opacity=".4" class="tw" style="animation-delay:-{r.uniform(0,4):.1f}s"/>'
    b += '<circle cx="600" cy="150" r="190" fill="url(#mg)" class="pulse"/><circle cx="600" cy="150" r="86" fill="#b3222a" opacity=".92"/>'
    ridge, _ = make_ridge(r, 330, 30, True)
    b += f'<path d="{ridge.replace(str(H), "360")}" fill="#190f14"/>'
    b += pampas(r, 70, -10, 1210, 372, 70, 150, '#3b2e22', '#b49462', sw=1, op=.9)
    b += '<g font-size="30" font-style="italic" text-anchor="middle">'
    for i, line in enumerate(['Wind through pampas grass —', 'one clean commit, then silence.', 'Dawn. The build runs green.']):
        b += f'<text x="600" y="{128 + i*44}" fill="{PAMPAS}" stroke="#05070a" stroke-width="5" stroke-opacity=".55" paint-order="stroke">{escape(line)}</text>'
    b += '</g>'
    b += f'<text x="600" y="290" text-anchor="middle" font-size="12" letter-spacing="6" class="mono" fill="{GOLD}">ADARSH AG  /  ASURAA777</text>'
    for i in range(8):
        b += leaf(r.uniform(-30, 500), r.uniform(0, 140), r.choice([.45, .6, .8]), r.uniform(14, 22), r.uniform(0, 20), [BLOOD, EMBER, '#8f1d24'][i % 3], r.uniform(2, 3.2))
    b += f'<rect width="1200" height="360" fill="url(#vig)"/>' + corners(1200, 360)
    save('footer.svg', svg(1200, 360, 'Haiku: Wind through pampas grass — one clean commit, then silence. Dawn. The build runs green.', b, defs))


# ── build all ──────────────────────────────────────────────────────────────
hero()
heading('way', 'CHAPTER I', 'THE WAY OF THE GHOST', '道', 'Chapter I — The Way of the Ghost')
heading('tales', 'CHAPTER II', 'TALES OF TSUSHIMA', '物語', 'Chapter II — Tales of Tsushima, selected projects')
heading('stances', 'CHAPTER III', 'STANCES', '構', 'Chapter III — Stances, the tech stack')
heading('ledger', 'CHAPTER IV', "THE GHOST'S LEDGER", '記', "Chapter IV — The Ghost's Ledger, GitHub activity")
pill('site', 'WEBSITE', 'official portfolio', 'Visit the official Adarsh AG portfolio')
pill('tales', 'ALL TALES', 'repositories', 'See all repositories')
pill('github', 'GITHUB', '@ASURAA777', 'GitHub profile ASURAA777')
pill('linkedin', 'LINKEDIN', 'connect', 'Connect on LinkedIn')
pill('email', 'EMAIL', 'say hello', 'Send an email')
card('atlas', 'I', 'TOOL ATLAS', 'Mapping 100 app integrations.', 'PYTHON · RESEARCH · DATA', 'atlas', 'Tool Atlas — a research interface for 100 app integrations. Python, research and data.')
card('mayon', 'II', 'MAYON SHIPPING', 'A cinematic maritime web experience.', 'REACT · GSAP · LENIS', 'mayon', 'Mayon Shipping — a cinematic scroll-driven maritime website. React, GSAP and Lenis.')
card('ascii', 'III', 'ASCII VIDEO ART', 'Turning motion into terminal art.', 'PYTHON · OPENCV · NUMPY', 'ascii', 'ASCII Video Art — video becomes colorized terminal art. Python, OpenCV and NumPy.')
card('gmail', 'IV', 'SENDER INSIGHTS', 'Useful context, inside your inbox.', 'JAVASCRIPT · BROWSER EXTENSION', 'gmail', 'Sender Insights — sender context inside Gmail. A JavaScript browser extension.')
stance('stone', 'STONE', '石', '#c9b27a', 'Steady foundations. Strikes true.', ['PYTHON', 'TKINTER', 'AUTOMATION'], 'Stone stance — Python, Tkinter, automation')
stance('water', 'WATER', '水', '#79a6c0', 'Adapts to whatever the browser throws.', ['JAVASCRIPT', 'TYPESCRIPT', 'EXTENSIONS'], 'Water stance — JavaScript, TypeScript, browser extensions')
stance('wind', 'WIND', '風', '#b9cba0', 'Fast, fluid, always in motion.', ['REACT', 'VITE', 'GSAP', 'LENIS'], 'Wind stance — React, Vite, GSAP, Lenis')
stance('moon', 'MOON', '月', '#e0505a', 'Heavy hitters. Data and vision.', ['OPENCV', 'NUMPY', 'DATA TOOLS'], 'Moon stance — OpenCV, NumPy, data tools')
footer()
print('Built', len(list(A.glob('*.svg'))), 'SVGs')
