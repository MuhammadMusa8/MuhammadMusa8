"""Builds the tool logos and contact buttons in assets/. Run: python tools/build_assets.py

Logos come from Simple Icons (CC0). To add one, save its SVG in tools/icons/
and add a line below. assets/banner.svg is not generated here; edit it directly.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

LOGOS = {  # brand colours, lightened where the original disappears on dark backgrounds
    "python": "#4b8bbe", "fastapi": "#05998b", "django": "#2f9e6e", "pytorch": "#ee4c2c",
    "opencv": "#7a6cf0", "langchain": "#3f9ba3", "docker": "#2496ed", "git": "#f05032",
    "cplusplus": "#5c93c9", "typescript": "#3f8ae0", "html5": "#e8582f", "jsonwebtokens": "#d85cf0",
    "postgresql": "#6aa5e8", "firebase": "#f59f1c", "react": "#2fb5d8", "vercel": "#8b949e", "aws": "#ff9900",
}

out = ROOT / "assets" / "logos"
out.mkdir(parents=True, exist_ok=True)
for slug, colour in LOGOS.items():
    source = (ROOT / "tools" / "icons" / f"{slug}.svg").read_text(encoding="utf-8")
    path = re.search(r' d="([^"]+)"', source).group(1)
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24"><path fill="{colour}" d="{path}"/></svg>\n'
    (out / f"{slug}.svg").write_text(svg, encoding="utf-8", newline="\n")


# Contact buttons, in the banner's colours.
FONT = "'Segoe UI', -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
MARKS = {
    "linkedin": f'<text x="47" y="61" text-anchor="middle" font-family="{FONT}" font-size="28" font-weight="700" fill="#07110e">in</text>',
    "email": '<path d="M32 41H62V63H32ZM32 42L47 54L62 42" fill="none" stroke="#07110e" stroke-width="3" stroke-linejoin="round"/>',
}


def button(mark, title, detail, delay):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="410" height="104" viewBox="0 0 410 104" role="img" aria-label="{title}: {detail}">
<style>
@keyframes run{{to{{stroke-dashoffset:-100}}}}
@keyframes nudge{{0%,60%,100%{{transform:translateX(0)}}75%{{transform:translateX(9px)}}}}
.run{{animation:run 5s linear {delay}s infinite}}.nudge{{animation:nudge 2.5s ease-in-out {delay}s infinite}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<defs>
<linearGradient id="g"><stop stop-color="#34d399"/><stop offset="1" stop-color="#d5f26b"/></linearGradient>
<radialGradient id="glow" cx="1" cy=".5" r=".8"><stop stop-color="#34d399" stop-opacity=".22"/><stop offset="1" stop-color="#34d399" stop-opacity="0"/></radialGradient>
</defs>
<rect x="2" y="2" width="406" height="100" rx="16" fill="#07110e" stroke="#1f3d34" stroke-width="2"/>
<rect x="2" y="2" width="406" height="100" rx="16" fill="url(#glow)"/>
<rect class="run" x="2" y="2" width="406" height="100" rx="16" fill="none" stroke="url(#g)" stroke-width="3" stroke-linecap="round" pathLength="100" stroke-dasharray="22 78"/>
<rect x="20" y="25" width="54" height="54" rx="13" fill="url(#g)"/>{MARKS[mark]}
<g font-family="{FONT}"><text x="92" y="48" font-size="21" font-weight="700" fill="#effaf5">{title}</text>
<text x="92" y="74" font-size="16.5" font-weight="600" fill="#d5f26b">{detail}</text></g>
<path class="nudge" d="M344 52H372M361 41L372 52L361 63" fill="none" stroke="#34d399" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
'''


for args in (("linkedin", "Connect on LinkedIn", "Muhammad Musa Butt", 0), ("email", "Email me", "musaabutt8@gmail.com", -2.5)):
    (ROOT / "assets" / f"contact-{args[0]}.svg").write_text(button(*args), encoding="utf-8", newline="\n")
