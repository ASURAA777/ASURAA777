from pathlib import Path
from html import escape
import random
P=Path(__file__).parent; A=P/'assets'; A.mkdir(exist_ok=True)
IVORY='#f5f1e8'; INK='#202321'; RED='#b52b2d'
STYLE='''<style>text{font-family:Arial,Helvetica,sans-serif}.serif{font-family:Georgia,'Times New Roman',serif}.mono{font-family:monospace}.leaf{animation:drift 15s linear infinite}.wind{stroke-dasharray:130 950;animation:wind 16s linear infinite}.grass{transform-box:fill-box;transform-origin:bottom center;animation:sway 6s ease-in-out infinite alternate}.mist{animation:mist 12s ease-in-out infinite alternate}@keyframes drift{0%{transform:translate(-100px,-15px) rotate(-15deg);opacity:0}10%,85%{opacity:.85}100%{transform:translate(250px,65px) rotate(65deg);opacity:0}}@keyframes wind{to{stroke-dashoffset:-1080}}@keyframes sway{to{transform:skewX(7deg)}}@keyframes mist{to{transform:translateX(45px);opacity:.35}}@media(prefers-reduced-motion:reduce){*{animation:none!important}}</style>'''
def svg(w,h,title,body):
 return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title"><title id="title">{escape(title)}</title>{STYLE}{body}</svg>'
leaf='<path d="M0-11L3-4L9-7L7 0L13 2L5 5L4 11L0 7L-5 11L-4 4L-12 1L-6-2L-8-8L-2-5Z" fill="#b52b2d"/>'
r=random.Random(777)
paper=''.join(f'<circle cx="{r.randrange(1200)}" cy="{r.randrange(560)}" r="{r.choice([.5,.7,1])}" fill="#574d40" opacity=".10"/>' for _ in range(500))
body=f'''<rect width="1200" height="560" fill="{IVORY}"/>{paper}
<rect x="20" y="20" width="1160" height="520" fill="none" stroke="#ccc4b5"/>
<circle cx="937" cy="214" r="133" fill="{RED}"/><circle cx="937" cy="214" r="142" fill="none" stroke="{RED}" stroke-opacity=".18"/>
<path d="M560 418L703 264L766 324L854 238L1021 394L1130 281L1200 352V560H560Z" fill="#a4a59b" opacity=".3"/>
<path d="M510 461L700 355L795 397L903 306L1024 399L1132 352L1200 405V560H510Z" fill="#6b766f" opacity=".35"/>
<path d="M650 480Q779 395 899 422T1200 411V560H650Z" fill="#343e38" opacity=".7"/>
<g class="mist" fill="none" stroke="{IVORY}" stroke-width="20" opacity=".6"><path d="M620 398Q861 360 1210 398"/><path d="M590 444Q834 412 1270 444"/></g>
<g fill="none" stroke="#817e70" stroke-width="1" opacity=".35"><path class="wind" d="M520 110Q820 60 1190 120"/><path class="wind" d="M530 345Q820 280 1190 330"/></g>
<!-- Original lone traveller silhouette, drawn for this profile. -->
<g fill="{INK}"><path d="M945 302L957 286L976 283L998 301Z"/><path d="M957 304Q971 299 980 306L977 325L960 325Z"/><path d="M955 325Q969 317 982 326L997 379L980 390L988 436L975 439L964 391L956 440L943 440L947 385L936 377Z"/><path d="M947 335L919 371L926 376L957 350Z"/><path d="M980 333L1000 362L991 368L974 346Z"/><path d="M973 367L1044 420L1040 423L967 374Z"/></g>
<path class="grass" d="M958 328Q1008 316 1045 332L1015 336L1030 346Q998 333 972 340Z" fill="{RED}"/>
<text x="64" y="65" font-size="12" letter-spacing="4" fill="{RED}" class="mono">ASURAA777 / THE DEVELOPER'S PATH</text>
<path d="M64 97H154" stroke="{RED}" stroke-width="3"/>
<text x="59" y="198" font-size="83" font-weight="700" letter-spacing="-3" class="serif" fill="{INK}">ADARSH</text>
<text x="60" y="280" font-size="83" font-weight="700" class="serif" fill="{INK}">AG<tspan fill="{RED}">.</tspan></text>
<text x="65" y="328" font-size="24" class="serif" fill="{INK}">Quiet focus. Unmistakable craft.</text>
<text x="65" y="369" font-size="15" fill="#5b5e55">Expressive interfaces. Creative tools.</text>
<text x="65" y="393" font-size="15" fill="#5b5e55">Built with intent. Refined through iteration.</text>
<rect x="65" y="425" width="45" height="45" fill="{RED}"/><text x="87" y="454" text-anchor="middle" fill="{IVORY}" font-size="20" class="serif">AG</text>
<text x="127" y="445" font-size="11" letter-spacing="2" fill="{INK}" class="mono">PYTHON / JAVASCRIPT / REACT</text><text x="127" y="466" font-size="11" letter-spacing="2" fill="#6e7168" class="mono">ALWAYS LEARNING. ALWAYS BUILDING.</text>
'''
for i in range(26):
 x=650+i*24; h=r.randrange(32,92)
 body+=f'<g transform="translate({x} 530)"><g class="grass" style="animation-delay:-{i%6}s"><path d="M0 0Q-8 -{h//2} 12 -{h}" stroke="#7b806f" fill="none"/><path d="M12 -{h}Q-5 -{h-5} 3 -{h-27}Q20 -{h-18} 12 -{h}" fill="#e5dfcf"/></g></g>'
for i,(x,y,s) in enumerate([(710,120,.7),(1050,85,.9),(785,220,.55),(1040,320,.6),(690,420,.5),(930,90,.4)]):
 body+=f'<g transform="translate({x} {y}) scale({s})"><g class="leaf" style="animation-delay:-{i*2.3}s">{leaf}</g></g>'
body+=f'<path d="M40 513H1160" stroke="#b1aa9b" stroke-width=".6"/><text x="64" y="538" fill="#5b5e55" font-size="10" letter-spacing="3" class="mono">FOLLOW THE CURIOSITY</text><text x="1135" y="538" text-anchor="end" fill="{RED}" font-size="10" letter-spacing="2" class="mono">SELECTED WORK ↓</text>'
hero=svg(1200,560,'Adarsh AG — Quiet focus. Unmistakable craft. Wind, red leaves and an ink landscape.',body)
(A/'hero.svg').write_text(hero);(A/'hero-static.svg').write_text(hero.replace('<style>','<style>*{animation:none!important}'))
projects=[('01','TOOL ATLAS','Mapping 100 app integrations.','PYTHON / RESEARCH / DATA','atlas'),('02','MAYON SHIPPING','A cinematic maritime web experience.','REACT / GSAP / LENIS','mayon'),('03','ASCII VIDEO ART','Turning motion into terminal art.','PYTHON / OPENCV / NUMPY','ascii'),('04','SENDER INSIGHTS','Useful context, inside your inbox.','JAVASCRIPT / BROWSER EXTENSION','gmail')]
for i,(n,title,desc,stack,slug) in enumerate(projects):
 dark=i in [1,2]; bg=INK if dark else IVORY; fg=IVORY if dark else INK; muted='#c5c3b6' if dark else '#5b5e55'; accent='#e87b70' if dark else RED
 b=f'<rect width="580" height="230" fill="{bg}"/><rect x="10" y="10" width="560" height="210" fill="none" stroke="{muted}" stroke-opacity=".3"/><path d="M30 28V65" stroke="{accent}" stroke-width="3"/><text x="44" y="47" font-size="11" letter-spacing="3" class="mono" fill="{accent}">CHAPTER {n} / SELECTED WORK</text><text x="30" y="108" font-size="31" class="serif" font-weight="700" fill="{fg}">{title}</text><text x="31" y="141" font-size="16" fill="{muted}">{desc}</text><path d="M30 166H550" stroke="{muted}" stroke-opacity=".3"/><text x="31" y="198" font-size="11" letter-spacing="1" class="mono" fill="{accent}">{stack}</text><text x="542" y="48" text-anchor="end" font-size="25" fill="{accent}">↗</text>'
 (A/f'{slug}.svg').write_text(svg(580,230,title+' — '+desc,b))
(A/'signal.svg').write_text(svg(1200,125,'Follow the curiosity. Leave something worth discovering.',f'<rect width="1200" height="125" fill="{INK}"/><path d="M40 25Q600 5 1160 25" stroke="#686c60" fill="none"/><path class="wind" d="M40 25Q600 5 1160 25" stroke="#e87b70" fill="none"/><text x="600" y="68" text-anchor="middle" class="serif" font-size="26" fill="{IVORY}">Follow the curiosity. Leave something worth discovering.</text><text x="600" y="99" text-anchor="middle" font-size="10" letter-spacing="4" class="mono" fill="#e87b70">ADARSH AG / ASURAA777</text>'))
print('Built ivory, vermilion and ink theme: seven SVGs.')
