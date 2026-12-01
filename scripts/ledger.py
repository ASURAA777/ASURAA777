"""Generates assets/ledger.svg — a Ghost-themed GitHub stats banner — from the public GitHub API.

Stdlib only. Set GITHUB_TOKEN to avoid rate limits (the Action does this automatically).
Usage:  GH_USER=ASURAA777 python3 scripts/ledger.py
"""
import json
import os
import urllib.request
from collections import Counter
from datetime import datetime, timezone
from html import escape
from pathlib import Path

USER = os.environ.get('GH_USER') or os.environ.get('GITHUB_REPOSITORY_OWNER') or 'ASURAA777'
OUT = Path(__file__).resolve().parent.parent / 'assets' / 'ghost' / 'ledger.svg'
GOLD, BLOOD, PAMPAS, BONE = '#e2b25c', '#c2272d', '#efe4c8', '#d8d0bd'
LANG_COLORS = [GOLD, BLOOD, '#79a6c0', '#b9cba0', '#e8503a', '#c9b27a', '#8f938f']


def get(path):
    req = urllib.request.Request('https://api.github.com' + path, headers={'Accept': 'application/vnd.github+json', 'User-Agent': 'ghost-ledger'})
    if os.environ.get('GITHUB_TOKEN'):
        req.add_header('Authorization', 'Bearer ' + os.environ['GITHUB_TOKEN'])
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)


user = get(f'/users/{USER}')
repos = [r for r in get(f'/users/{USER}/repos?per_page=100&type=owner') if not r['fork']]
stars = sum(r['stargazers_count'] for r in repos)
langs = Counter(r['language'] for r in repos if r['language'])
total = sum(langs.values()) or 1
since = datetime.fromisoformat(user['created_at'].replace('Z', '+00:00'))
years = max(1, round((datetime.now(timezone.utc) - since).days / 365.25))
last_push = max((r['pushed_at'] for r in repos), default=user['updated_at'])[:10]

stats = [(str(len(repos)), 'REPOSITORIES FORGED'), (str(stars), 'STARS EARNED'),
         (str(user['followers']), 'ALLIES'), (str(years), f'YEARS ON THE PATH · SINCE {since.year}')]

b = f'''<rect width="1200" height="320" fill="#07090c"/>
<rect width="1200" height="320" fill="url(#g)"/>
<rect x="18" y="18" width="1164" height="284" fill="none" stroke="{GOLD}" stroke-opacity=".25"/>
<g fill="none" stroke="{GOLD}" stroke-opacity=".6" stroke-width="1.5"><path d="M18 46V18H46"/><path d="M1154 18H1182V46"/><path d="M18 274V302H46"/><path d="M1154 302H1182V274"/></g>
<text x="64" y="62" font-size="12" letter-spacing="6" class="mono" fill="{BLOOD}">THE GHOST'S LEDGER</text><path d="M64 76H112" stroke="{BLOOD}" stroke-width="3"/>'''
for i, (num, label) in enumerate(stats):
    x = 64 + i * 285
    b += f'<text x="{x}" y="150" font-size="68" font-weight="700" fill="{PAMPAS}">{escape(num)}</text>'
    b += f'<text x="{x+2}" y="178" font-size="11" letter-spacing="2.4" class="mono" fill="{GOLD}">{escape(label)}</text>'
    if i:
        b += f'<path d="M{x-26} 100V182" stroke="{GOLD}" stroke-opacity=".2"/>'

b += f'<text x="64" y="224" font-size="11" letter-spacing="3" class="mono" fill="{BONE}" fill-opacity=".7">WAY OF THE BLADE · LANGUAGES BY REPOSITORY</text>'
x, bar_w = 64, 1072
for i, (lang, cnt) in enumerate(langs.most_common(7)):
    w = bar_w * cnt / total
    col = LANG_COLORS[i % len(LANG_COLORS)]
    b += f'<rect x="{x:.1f}" y="236" width="{max(w-3,2):.1f}" height="9" rx="2" fill="{col}"/>'
    b += f'<text x="{x:.1f}" y="268" font-size="12" class="sans" fill="{col}">{escape(lang)} <tspan fill="{BONE}" fill-opacity=".6">{cnt/total*100:.0f}%</tspan></text>'
    x += w
b += f'<text x="1136" y="62" text-anchor="end" font-size="10.5" letter-spacing="3" class="mono" fill="{BONE}" fill-opacity=".5">LAST BLADE DRAWN · {last_push}</text>'
b += '<g class="glint"><rect x="0" y="236" width="220" height="9" fill="url(#s)" opacity=".5"/></g>'

style = '''<style>text{font-family:Georgia,'Times New Roman',serif}.sans{font-family:'Segoe UI',Arial,sans-serif}.mono{font-family:'SFMono-Regular',Consolas,'Liberation Mono',monospace}.glint{animation:gl 8s ease-in-out infinite}@keyframes gl{0%{transform:translateX(-300px);opacity:0}8%{opacity:1}45%{transform:translateX(1300px);opacity:1}50%,100%{transform:translateX(1300px);opacity:0}}@media(prefers-reduced-motion:reduce){*{animation:none!important}}</style>'''
defs = f'<radialGradient id="g" cx=".08" cy=".1" r=".7"><stop offset="0" stop-color="{BLOOD}" stop-opacity=".25"/><stop offset="1" stop-color="{BLOOD}" stop-opacity="0"/></radialGradient><linearGradient id="s" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="320" viewBox="0 0 1200 320" role="img" aria-labelledby="t">'
       f'<title id="t">{escape(USER)}: {len(repos)} repositories, {stars} stars, {user["followers"]} followers. Languages: '
       f'{escape(", ".join(langs))}.</title>{style}<defs>{defs}</defs>{b}</svg>')
OUT.write_text(svg, encoding='utf-8')
print('wrote', OUT, '|', len(repos), 'repos,', stars, 'stars,', dict(langs))
