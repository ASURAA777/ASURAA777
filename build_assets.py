from pathlib import Path
from html import escape
p=Path(__file__).parent
A=p/'assets'
A.mkdir(exist_ok=True)
head='''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="480" viewBox="0 0 1200 480" role="img" aria-labelledby="title desc">
<title id="title">Adarsh AG — Code meets craft</title><desc id="desc">Developer building expressive websites, creative Python tools, and useful experiments. Animated orbital artwork.</desc>
<defs>
 <radialGradient id="halo"><stop stop-color="#7755ff" stop-opacity=".26"/><stop offset="1" stop-color="#070b14" stop-opacity="0"/></radialGradient>
 <linearGradient id="accent"><stop stop-color="#70f5db"/><stop offset=".5" stop-color="#80baff"/><stop offset="1" stop-color="#ba94ff"/></linearGradient>
 <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#b8c9ef" stroke-opacity=".045"/></pattern>
</defs>
<style>
 text{font-family:Arial,Helvetica,sans-serif} .mono{font-family:monospace}
 .orbit{transform-origin:938px 236px;animation:spin 24s linear infinite}.reverse{animation-direction:reverse;animation-duration:36s}
 .float{animation:float 7s ease-in-out infinite}.pulse{animation:pulse 4s ease-in-out infinite}
 @keyframes spin{to{transform:rotate(360deg)}}@keyframes float{50%{transform:translateY(-9px)}}@keyframes pulse{50%{opacity:.45}}
 @media(prefers-reduced-motion:reduce){.orbit,.float,.pulse{animation:none}}
</style>
<rect width="1200" height="480" rx="24" fill="#070b14"/>
<rect width="1200" height="480" rx="24" fill="url(#grid)"/>
<ellipse cx="930" cy="235" rx="320" ry="300" fill="url(#halo)"/>
<rect x=".5" y=".5" width="1199" height="479" rx="24" fill="none" stroke="#263047"/>
<path d="M48 44H1152" stroke="#263047"/><circle cx="51" cy="25" r="3" fill="#70f5db"/><circle cx="65" cy="25" r="3" fill="#80baff"/><circle cx="79" cy="25" r="3" fill="#ba94ff"/>
<text x="1150" y="29" text-anchor="end" font-size="11" fill="#8593ac" letter-spacing="2" class="mono">ASURAA777 / DEVELOPER PORTFOLIO</text>
<text x="64" y="105" font-size="13" fill="#70f5db" letter-spacing="4" class="mono">IDEAS → CODE → EXPERIENCE</text>
<text x="59" y="192" font-size="82" font-weight="800" fill="#f3f6ff" letter-spacing="-4">ADARSH AG<tspan fill="#70f5db">.</tspan></text>
<text x="64" y="251" font-size="36" font-weight="600" fill="url(#accent)" letter-spacing="-1">Code meets craft.</text>
<text x="65" y="299" font-size="18" fill="#9baac2">Expressive interfaces. Creative tools. Useful experiments.</text>
<g transform="translate(65 335)"><rect width="144" height="32" rx="16" fill="#102520" stroke="#285345"/><circle cx="17" cy="16" r="4" fill="#70f5db" class="pulse"/><text x="30" y="21" font-size="11" fill="#a7eedf" class="mono">ALWAYS BUILDING</text></g>
<g fill="none" stroke="#485478"><circle cx="938" cy="236" r="153" stroke-opacity=".4"/><circle cx="938" cy="236" r="113" stroke-opacity=".3"/><path d="M748 236H1128M938 46V426" stroke-opacity=".2"/></g>
<g class="orbit" fill="none"><ellipse cx="938" cy="236" rx="168" ry="72" transform="rotate(-35 938 236)" stroke="#70f5db" stroke-opacity=".6"/><circle cx="1076" cy="144" r="6" fill="#70f5db"/></g>
<g class="orbit reverse" fill="none"><ellipse cx="938" cy="236" rx="168" ry="72" transform="rotate(35 938 236)" stroke="#b895ff" stroke-opacity=".6"/><circle cx="800" cy="144" r="5" fill="#b895ff"/></g>
<g class="float"><path d="M938 161L1003 199V273L938 311L873 273V199Z" fill="#10192d" stroke="url(#accent)" stroke-width="1.5"/><path d="M873 199L938 237L1003 199M938 237V311" stroke="#52658c" fill="none"/><text x="938" y="226" text-anchor="middle" font-size="34" font-weight="700" fill="#e3eaff" class="mono">&lt;/&gt;</text></g>
<path d="M64 414H1136" stroke="#263047"/>
<text x="65" y="447" font-size="11" fill="#8494af" letter-spacing="2" class="mono">PYTHON / JAVASCRIPT / REACT / CREATIVE DEVELOPMENT</text>
<text x="1135" y="447" text-anchor="end" font-size="11" fill="#70f5db" class="mono">EXPLORE BELOW ↓</text></svg>'''
(A/'hero.svg').write_text(head)
# A static twin is available for readers who prefer no motion.
(A/'hero-static.svg').write_text(head.replace('<style>','<style>*{animation:none!important}'))
projects=[('01','TOOL ATLAS','A research interface for 100 app integrations.','PYTHON · RESEARCH · DATA','atlas','#70f5db'),('02','MAYON SHIPPING','A cinematic, scroll-driven maritime website.','REACT · GSAP · LENIS','mayon','#b895ff'),('03','ASCII VIDEO ART','Video becomes colorized art in the terminal.','PYTHON · OPENCV · NUMPY','ascii','#80baff'),('04','SENDER INSIGHTS','Sender context, right inside the Gmail UI.','JAVASCRIPT · BROWSER EXTENSION','gmail','#f0bc7c')]
for n,title,desc,stack,slug,color in projects:
 svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="580" height="210" viewBox="0 0 580 210" role="img" aria-labelledby="title"><title id="title">{escape(title)} — {escape(desc)}</title><rect x="1" y="1" width="578" height="208" rx="16" fill="#0b101c" stroke="#263047"/><path d="M26 1H150" stroke="{color}" stroke-width="2"/><text x="28" y="39" fill="{color}" font-family="monospace" font-size="12" letter-spacing="2">SELECTED WORK / {n}</text><text x="545" y="42" text-anchor="end" fill="{color}" font-family="Arial" font-size="24">↗</text><text x="28" y="88" fill="#f3f6ff" font-family="Arial" font-size="29" font-weight="700">{title}</text><text x="28" y="121" fill="#a2b0c6" font-family="Arial" font-size="16">{desc}</text><path d="M28 146H552" stroke="#263047"/><text x="28" y="179" fill="{color}" font-family="monospace" font-size="12" letter-spacing="1">{stack}</text></svg>'''
 (A/f'{slug}.svg').write_text(svg)
(A/'signal.svg').write_text('''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="84" viewBox="0 0 1200 84" role="img" aria-label="Build with intent. Refine every detail. Keep exploring."><defs><linearGradient id="g"><stop stop-color="#70f5db"/><stop offset="1" stop-color="#b895ff"/></linearGradient></defs><style>.trace{stroke-dasharray:90 1110;animation:flow 8s linear infinite}@keyframes flow{to{stroke-dashoffset:-1200}}@media(prefers-reduced-motion:reduce){.trace{animation:none}}</style><path d="M0 10H1200" stroke="#263047"/><path class="trace" d="M0 10H1200" stroke="url(#g)" stroke-width="2"/><text x="600" y="54" text-anchor="middle" fill="#8e9cb5" font-family="monospace" font-size="14" letter-spacing="2">BUILD WITH INTENT. REFINE EVERY DETAIL. KEEP EXPLORING.</text></svg>''')
print('Generated seven self-contained SVG assets.')
