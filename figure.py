"""Original hand-built vector ronin silhouette for the hero (360 x 570 box, feet on y~556, facing left).

figure() -> SVG fragment: a backlit silhouette (blood moon behind) with ember rim light,
a wind-blown cloak + scarf (CSS class .flap, defined in build_assets.py) and a katana at the hip.
"""

RIM = '#ff8a5c'
RED = '#a3202a'
GOLD = '#e2b25c'


def figure():
    body_d = (
        'M148 84C142 96 128 100 116 108C108 116 106 132 108 152C108 176 103 200 107 224'
        'C112 242 128 254 146 262C150 272 148 282 146 292C138 336 118 404 108 474L100 548'
        'L96 556L170 556L166 540C168 500 174 462 182 424L190 440C196 484 204 520 214 548'
        'L218 556L266 554L254 530C246 480 240 420 234 362C230 330 227 304 227 280'
        'C229 230 226 170 212 130C206 112 196 100 184 94Z')
    cloak_d = ('M194 100C236 96 286 118 338 108L318 128L352 138L316 150L346 170L304 174L330 202'
               'L288 198L298 228L260 212L242 254L228 284L214 200Z')
    scarf_d = ('M186 94C226 74 280 104 330 82C346 76 362 76 374 64C364 94 332 108 302 112'
               'C262 122 222 106 186 112Z')
    sash_d = ('M224 284C262 270 304 290 344 266C354 260 362 256 370 250C362 276 338 296 314 304'
              'C284 314 252 306 224 300Z')
    hat_d = 'M162 14L92 82C118 94 190 96 234 80Z'
    hem_d = 'M236 380C262 416 292 468 318 532L278 540L268 494L256 548L242 492Z'

    rim = f'stroke="{RIM}" stroke-opacity=".6" stroke-width="1.2" stroke-linejoin="round"'
    soft = f'stroke="{RIM}" stroke-opacity=".35" stroke-width="1" stroke-linejoin="round"'
    g = []
    a = g.append
    a('<defs><linearGradient id="fb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#08080a"/><stop offset=".7" stop-color="#0d0b0e"/><stop offset="1" stop-color="#1a1012"/></linearGradient></defs>')
    a('<ellipse cx="176" cy="556" rx="130" ry="9" fill="#000" opacity=".55"/>')
    # cloak behind body, wind blown
    a(f'<g class="flap" style="animation-duration:5.2s"><path d="{cloak_d}" fill="#0b0b0e" {soft}/>'
      f'<path d="M232 124C262 130 296 150 322 176M236 166C262 176 286 196 304 216" fill="none" stroke="{RIM}" stroke-opacity=".16"/></g>')
    # sash tails
    a(f'<g class="flap" style="animation-duration:3.6s;animation-delay:-1s"><path d="{sash_d}" fill="{RED}" {soft}/></g>')
    # wind hem
    a(f'<g class="flap" style="animation-duration:4.3s"><path d="{hem_d}" fill="#0b0b0e" {soft}/></g>')
    # body
    a(f'<path d="{body_d}" fill="url(#fb)" {rim}/>')
    # pleats / folds (barely visible)
    for d in ['M150 306C146 380 130 450 118 528', 'M166 308C164 390 152 470 146 540', 'M214 320C218 400 226 480 238 540',
              'M196 310C196 400 196 480 200 546', 'M160 96C158 150 160 214 162 288', 'M190 104C204 150 214 210 214 288']:
        a(f'<path d="{d}" fill="none" stroke="{RIM}" stroke-opacity=".14"/>')
    # obi
    a(f'<path d="M144 268L232 266L234 294L142 296Z" fill="#33090d"/><path d="M148 276H230" stroke="#e0505a" stroke-opacity=".3"/>')
    # near-shoulder armour plates
    for i in range(4):
        y0 = 108 + i * 16
        a(f'<path d="M100 {y0}L146 {y0-5}L148 {y0+12}L103 {y0+17}Z" fill="#14151a" stroke="{RIM}" stroke-opacity=".5"/>')
    a(f'<path d="M110 112V160M140 104V152" stroke="#d6454d" stroke-opacity=".7" stroke-width="1.6"/>')
    # forearm wraps
    for i in range(4):
        a(f'<path d="M{116+i*9} {236+i*5}L{130+i*9} {228+i*5}" stroke="#b9ab8c" stroke-opacity=".6" stroke-width="2.6"/>')
    # scarf
    a(f'<g class="flap" style="animation-duration:3s"><path d="{scarf_d}" fill="{RED}" {soft}/></g>')
    # hat (kasa) with weave lines
    a(f'<path d="{hat_d}" fill="#0c0c0f" {rim}/>')
    for x in (118, 136, 154, 172, 190, 208):
        a(f'<path d="M162 18L{x} 88" stroke="{RIM}" stroke-opacity=".16"/>')
    a(f'<path d="M104 78C130 90 196 92 228 78" fill="none" stroke="{RIM}" stroke-opacity=".3"/>')
    # katana
    a('<path d="M168 280L318 346" stroke="#050506" stroke-width="9" stroke-linecap="round"/>'
      f'<path d="M168 276L316 341" stroke="{RIM}" stroke-opacity=".7" stroke-width="1.2" stroke-linecap="round"/>'
      f'<path d="M296 336L320 347" stroke="{GOLD}" stroke-width="5" stroke-linecap="round"/>')
    a('<path d="M146 264L112 246" stroke="#0a0a0d" stroke-width="9" stroke-linecap="round"/>')
    for i in range(5):
        a(f'<path d="M{140-i*7} {261-i*3.6}l3 -5l3 5" fill="none" stroke="#b9ab8c" stroke-opacity=".6" stroke-width="1.3"/>')
    a(f'<ellipse cx="150" cy="266" rx="3.4" ry="11" transform="rotate(-24 150 266)" fill="#1b1b20" stroke="{GOLD}"/><circle cx="110" cy="245" r="3.2" fill="{GOLD}"/>')
    a(f'<ellipse cx="150" cy="262" rx="11" ry="8" fill="#0a0a0d" {rim}/>')
    a(f'<path d="M176 284C170 298 170 312 174 326" fill="none" stroke="{RED}" stroke-width="2.4"/>')
    return ''.join(g)


if __name__ == '__main__':
    css = '.flap{transform-box:fill-box;transform-origin:0% 50%;animation:flap 4s ease-in-out infinite alternate}@keyframes flap{from{transform:skewY(-2.5deg)}to{transform:skewY(3deg) scaleX(1.03)}}'
    open('figure-test.svg', 'w').write(
        '<svg xmlns="http://www.w3.org/2000/svg" width="720" height="780" viewBox="0 0 480 520">'
        f'<style>{css}</style><rect width="480" height="520" fill="#2a0e12"/><circle cx="190" cy="250" r="205" fill="#b8222a"/>'
        f'<g transform="translate(40 -20)">{figure()}</g></svg>')
