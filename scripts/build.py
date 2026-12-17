"""Builds the SVG widgets shown in README.md.

Run locally:  python scripts/build.py
The contribution graph is read from your public GitHub calendar (no token needed).
"""
import json
import os
import re
import pathlib
import urllib.request
from xml.sax.saxutils import escape

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
ICONS = json.loads((ROOT / "scripts" / "icons.json").read_text())
USER = "lagoanadia"

W = 900
CARD = "#1c1c1e"
TILE = "#2c2c2e"
FG = "#f5f5f7"
MUTED = "#86868b"
DIM = "#636366"
SANS = "-apple-system,BlinkMacSystemFont,'SF Pro Display','Segoe UI',Inter,Helvetica,Arial,sans-serif"
SERIF = "'New York','Times New Roman',Georgia,serif"
MONO = "'SF Mono',ui-monospace,Menlo,Consolas,'Liberation Mono',monospace"

BASE_CSS = f"""
text{{font-family:{SANS};fill:{FG}}}
.l{{font-size:13px;font-weight:600;letter-spacing:.8px;fill:{MUTED}}}
.m{{fill:{MUTED}}}
.mono{{font-family:{MONO}}}
.rise{{opacity:0;animation:rise .8s cubic-bezier(.2,.7,.2,1) forwards}}
@keyframes rise{{from{{opacity:0;transform:translateY(14px)}}to{{opacity:1;transform:none}}}}
.pulse{{animation:pulse 2s ease-in-out infinite}}
@keyframes pulse{{50%{{opacity:.35}}}}
"""


def svg(h, body, css=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}">'
            f'<style>{BASE_CSS}{css}</style>{body}</svg>\n')


def card(h, x=0, w=W, fill=CARD, r=24):
    return f'<rect x="{x}" y="0" width="{w}" height="{h}" rx="{r}" fill="{fill}"/>'


def icon(name, x, y, size):
    s = size / 24
    return f'<path transform="translate({x} {y}) scale({s})" fill="{FG}" d="{ICONS[name]}"/>'


def write(name, content):
    (OUT / name).write_text(content, encoding="utf-8")


# ---------------------------------------------------------------- hero
def hero():
    code = [
        ("c", "// who I am"),
        ("", "<k>function</k> <n>nadia</n> ( )"),
        ("", "<k>let</k> <n>humanLanguages</n> [ ]="),
        ("", "<s>'Spanish' 'German' 'English'</s>"),
        ("", "<s>'Galician' 'French'</s>"),
        ("", "<k>let</k> <n>machineLanguages</n> [ ]="),
        ("", "<s>'TypeScript' 'JavaScript' 'HTML' 'CSS'</s>"),
        ("", "<s>'Python' 'Java' 'SQL'</s>"),
        ("", "<y>currently</y> <s>'DAM student'</s>"),
        ("c", "// core belief"),
        ("", "<k>function</k> <n>translateWorld</n> ( )"),
        ("", "<k>return</k> <n>world</n> <y>understand adapt build</y>"),
        ("c", "// always running"),
        ("", "<y>translate</y> <n>nadia</n> <y>currentWorld</y>"),
    ]
    cx, cy, cw = 434, 96, 430
    lines, clips = [], []
    t = 1.2  # seconds into the 14s loop when typing starts
    loop = 18
    for i, (kind, src) in enumerate(code):
        plain = re.sub(r"</?[knsy]>", "", src)
        tsp = re.sub(r"&lt;([knsy])&gt;", r'<tspan class="\1">', escape(src))
        tsp = re.sub(r"&lt;/[knsy]&gt;", "</tspan>", tsp)
        width = len(plain) * 7.9 + 8
        dur = max(len(plain) * 0.035, 0.3)
        k0, k1 = t / loop, (t + dur) / loop
        clips.append(
            f'<clipPath id="c{i}"><rect x="{cx+22}" y="{cy+58+i*24-16}" height="22" width="0">'
            f'<animate attributeName="width" dur="{loop}s" repeatCount="indefinite" '
            f'keyTimes="0;{k0:.3f};{k1:.3f};0.93;1" values="0;0;{width:.0f};{width:.0f};0"/></rect></clipPath>')
        cls = ' class="mono cm"' if kind == "c" else ' class="mono"'
        lines.append(f'<text x="{cx+22}" y="{cy+58+i*24}" font-size="13"{cls} clip-path="url(#c{i})">{tsp}</text>')
        t += dur + 0.25
    end_x = cx + 22 + len(re.sub(r"</?[knsy]>", "", code[-1][1])) * 7.9 + 2
    end_y = cy + 58 + (len(code) - 1) * 24 - 12
    cursor_on = t / loop
    body = f"""
<defs>{''.join(clips)}</defs>
<rect width="{W}" height="540" rx="28" fill="#000"/>
<g transform="translate(36 34)">
  <rect width="290" height="32" rx="16" fill="none" stroke="{TILE}"/>
  <circle class="pulse" cx="18" cy="16" r="4" fill="#30d158"/>
  <text x="32" y="20" font-size="11" class="mono m" letter-spacing="2">AVAILABLE FOR OPPORTUNITIES</text>
</g>
<text x="{W-36}" y="54" text-anchor="end" font-size="11" class="mono m" letter-spacing="2">A CORUÑA · DAM STUDENT</text>
<g transform="translate(36 0)">
  <text class="rise" style="animation-delay:.1s" y="150" font-size="76" font-weight="800" letter-spacing="-3">NADIA</text>
  <text class="rise" style="animation-delay:.3s" x="4" y="214" font-size="66" font-style="italic" letter-spacing="-2" font-family="{SERIF}" fill="#8e8e93">Lagoa</text>
  <text class="rise" style="animation-delay:.5s" y="282" font-size="76" font-weight="800" letter-spacing="-3">VILELA<tspan class="pulse" fill="#ff453a">.</tspan></text>
</g>
<g transform="translate(36 360)"><g class="rise" style="animation-delay:.8s">
  <text font-size="21">I've been translating between</text>
  <text y="30" font-size="21">worlds my whole life,</text>
  <text y="66" font-size="23" font-style="italic" font-family="{SERIF}" fill="#aeaeb2">Code is just the newest one.</text>
</g></g>
<g class="rise" style="animation-delay:.6s">
  <rect x="{cx}" y="{cy}" width="{cw}" height="{52+len(code)*24}" rx="20" fill="#111113" stroke="#2c2c2e"/>
  <circle cx="{cx+22}" cy="{cy+20}" r="5" fill="#9b5f55"/><circle cx="{cx+38}" cy="{cy+20}" r="5" fill="#a58a55"/><circle cx="{cx+54}" cy="{cy+20}" r="5" fill="#5f8a5f"/>
  <text x="{cx+cw-18}" y="{cy+24}" text-anchor="end" font-size="12" class="mono" fill="{DIM}">nadia.js</text>
  <line x1="{cx}" x2="{cx+cw}" y1="{cy+40}" y2="{cy+40}" stroke="{TILE}"/>
  {''.join(lines)}
  <rect x="{end_x:.0f}" y="{end_y}" width="8" height="16" fill="#ff453a" opacity="0">
    <animate attributeName="opacity" dur="{loop}s" repeatCount="indefinite" keyTimes="0;{cursor_on:.3f};1" values="0;1;1" calcMode="discrete"/>
  </rect>
  <rect x="{end_x:.0f}" y="{end_y}" width="8" height="16" fill="#111113" class="blink"/>
</g>
"""
    css = f".k{{fill:#d8a27a}}.n{{fill:#fff;font-weight:700}}.s{{fill:#9fc4e8}}.y{{fill:#e3c78c}}.cm{{fill:{DIM}}}.blink{{animation:blink 1s steps(1) infinite}}@keyframes blink{{50%{{opacity:0}}}}"
    write("hero.svg", svg(540, body, css))


# ---------------------------------------------------------------- projects
PROJECTS = [
    ("Synaptic", ["Capture-first learning app: dump notes as text, images or voice and AI",
                  "organizes them into searchable pages, with RAG chat and flashcards."],
     ["Next.js", "TypeScript", "Postgres", "AI", "PWA"]),
    ("Prata", ["AI-powered language learning app with an integrated AI tutor.",
               "Desktop app that runs locally."],
     ["Python", "CustomTkinter", "AI", "Desktop"]),
    ("Lagoa Studio", ["AI automation for PYMEs: automations and websites",
                      "for small businesses."],
     ["AI", "Automation", "Freelance"]),
]


def projects():
    row = 120
    h = 70 + row * len(PROJECTS)
    out = [card(h), '<text x="32" y="44" class="l">THINGS I\'VE BUILT</text>']
    for i, (name, desc, tags) in enumerate(PROJECTS):
        y = 70 + i * row
        d = 0.15 + i * 0.15
        if i:
            out.append(f'<line x1="32" x2="{W-32}" y1="{y}" y2="{y}" stroke="{TILE}"/>')
        out.append(f'<g class="rise" style="animation-delay:{d:.2f}s">')
        out.append(f'<text x="32" y="{y+40}" font-size="13" class="mono" fill="{DIM}">0{i+1}</text>')
        out.append(f'<text x="70" y="{y+42}" font-size="24" font-weight="700" letter-spacing="-.4">{escape(name)}</text>')
        for j, line in enumerate(desc):
            out.append(f'<text x="70" y="{y+70+j*20}" font-size="14.5" class="m">{escape(line)}</text>')
        # tags, right aligned on the title row
        x = W - 32
        for tag in reversed(tags):
            tw = len(tag) * 7.2 + 22
            x -= tw
            out.append(f'<rect x="{x:.0f}" y="{y+22}" width="{tw:.0f}" height="26" rx="13" fill="{TILE}"/>'
                       f'<text x="{x+tw/2:.0f}" y="{y+39}" font-size="12" text-anchor="middle" fill="#d1d1d6">{escape(tag)}</text>')
            x -= 6
        out.append('</g>')
    write("projects.svg", svg(h, "".join(out)))


# ---------------------------------------------------------------- contributions
def fetch_calendar():
    """Reads the public contribution calendar: no token needed."""
    import datetime
    import re
    html = urllib.request.urlopen(f"https://github.com/users/{USER}/contributions", timeout=30).read().decode()
    days = sorted(re.findall(r'data-date="(\d{4}-\d\d-\d\d)"[^>]*?data-level="(\d)"', html))
    if not days:
        days = sorted((d, l) for l, d in re.findall(r'data-level="(\d)"[^>]*?data-date="(\d{4}-\d\d-\d\d)"', html))
    m = re.search(r"([\d,]+)\s+contributions?\s+in the last year", html)
    total = int(m.group(1).replace(",", "")) if m else 0
    weeks, cur = [], []
    for d, lvl in days:
        wd = (datetime.date.fromisoformat(d).weekday() + 1) % 7  # Sunday = 0
        if wd == 0 and cur:
            weeks.append(cur)
            cur = []
        if not cur and wd:
            cur = [None] * wd
        cur.append(int(lvl))
    if cur:
        weeks.append(cur)
    return {"weeks": weeks, "total": total}


def contributions():
    cache = OUT / "contributions.json"
    try:
        cal = fetch_calendar()
        if not cal["weeks"]:
            raise ValueError("empty calendar")
        cache.write_text(json.dumps(cal))
    except Exception as e:  # keep the last good graph if GitHub is unreachable
        print("contributions fetch failed:", e)
        cal = json.loads(cache.read_text()) if cache.exists() else {"weeks": [[0] * 7] * 53, "total": 0}
    weeks = cal["weeks"][-48:]
    colors = ["#2c2c2e", "#48484a", "#8e8e93", "#c7c7cc", FG]
    cell, gap = 13, 4
    gw = len(weeks) * (cell + gap) - gap
    x0 = (W - gw) / 2
    h = 70 + 7 * (cell + gap) + 26
    out = [card(h), '<text x="32" y="44" class="l">CONTRIBUTIONS · LAST 12 MONTHS</text>',
           f'<text x="{W-32}" y="44" class="l" text-anchor="end">{cal["total"]} THIS YEAR</text>']
    for wi, w in enumerate(weeks):
        for di, lvl in enumerate(w):
            if lvl is None:
                continue
            x, y = x0 + wi * (cell + gap), 64 + di * (cell + gap)
            out.append(f'<rect class="rise" style="animation-delay:{wi*0.025:.3f}s" x="{x:.1f}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{colors[lvl]}"/>')
    write("contributions.svg", svg(h, "".join(out)))


# ---------------------------------------------------------------- languages I speak
def spoken():
    langs = [("ES", "Español"), ("GL", "Galego"), ("EN", "English"), ("DE", "Deutsch"), ("FR", "Français"), ("SV", "Svenska")]
    levels = {"FR": "B2", "SV": "A1"}
    h = 190
    pad, gap = 32, 12
    tw = (W - 2 * pad - gap * (len(langs) - 1)) / len(langs)
    out = [card(h), '<text x="32" y="44" class="l">LANGUAGES I SPEAK</text>']
    for i, (code, name) in enumerate(langs):
        x = pad + i * (tw + gap)
        out.append(f'<g class="rise" style="animation-delay:{0.1+i*0.08:.2f}s">'
                   f'<rect x="{x:.1f}" y="66" width="{tw:.1f}" height="96" rx="18" fill="{TILE}"/>'
                   f'<text x="{x+18:.1f}" y="112" font-size="30" font-weight="700">{code}</text>'
                   f'<text x="{x+18:.1f}" y="140" font-size="14" class="m">{name}</text>'
                   + (f'<rect x="{x+tw-50:.1f}" y="80" width="36" height="22" rx="11" fill="#3a3a3c"/>'
                      f'<text x="{x+tw-32:.1f}" y="95" font-size="12" font-weight="600" text-anchor="middle">{levels[code]}</text>'
                      if code in levels else '') + '</g>')
    write("spoken.svg", svg(h, "".join(out)))


# ---------------------------------------------------------------- stack
def stack(filename, title, items, per_row):
    rows = (len(items) + per_row - 1) // per_row
    h = 70 + rows * 112 + 10
    col = (W - 64) / per_row
    out = [card(h), f'<text x="32" y="44" class="l">{escape(title)}</text>']
    for i, (key, label) in enumerate(items):
        r, c = divmod(i, per_row)
        cx = 32 + col * c + col / 2
        y = 66 + r * 112
        out.append(f'<g class="rise" style="animation-delay:{0.05+i*0.05:.2f}s">'
                   f'<rect x="{cx-32:.1f}" y="{y}" width="64" height="64" rx="17" fill="{TILE}"/>'
                   f'{icon(key, cx-16, y+16, 32)}'
                   f'<text x="{cx:.1f}" y="{y+88}" font-size="14" text-anchor="middle" class="m">{escape(label)}</text></g>')
    write(filename, svg(h, "".join(out)))


# ---------------------------------------------------------------- socials (one clickable tile each)
def social_tiles():
    tw = 216
    items = {
        "linkedin": ("LinkedIn", "nadia-lagoa-vilela", None),
        "github": ("GitHub", "@lagoanadia", "github"),
        "portfolio": ("Portfolio", "lagoanadia.github.io", None),
        "email": ("Email", "Get in touch", None),
    }
    glyphs = {
        "linkedin": f'<path transform="translate(30 30) scale(1.15)" fill="{FG}" d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.5h4V21H3zM9.5 9.5h3.8v1.6h.1c.5-1 1.8-2 3.8-2 4 0 4.8 2.6 4.8 6V21h-4v-5.2c0-1.3 0-2.9-1.8-2.9s-2 1.4-2 2.8V21h-4z"/>',
        "portfolio": f'<g transform="translate(30 30) scale(1.15)" fill="none" stroke="{FG}" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></g>',
        "email": f'<g transform="translate(30 30) scale(1.15)" fill="none" stroke="{FG}" stroke-width="1.8" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></g>',
    }
    for key, (title, handle, ic) in items.items():
        g = icon(ic, 30, 30, 28) if ic else glyphs[key]
        body = (f'<rect width="{tw}" height="150" rx="24" fill="{CARD}"/>'
                f'<rect x="16" y="16" width="56" height="56" rx="16" fill="{TILE}"/>{g}'
                f'<text x="18" y="108" font-size="19" font-weight="700">{title}</text>'
                f'<text x="18" y="130" font-size="13" class="m">{escape(handle)}</text>')
        content = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{tw}" height="150" viewBox="0 0 {tw} 150">'
                   f'<style>{BASE_CSS}</style><g class="rise">{body}</g></svg>\n')
        write(f"social-{key}.svg", content)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    hero()
    projects()
    contributions()
    spoken()
    stack("stack-languages.svg", "PROGRAMMING LANGUAGES", [
        ("typescript", "TypeScript"), ("javascript", "JavaScript"), ("html5", "HTML"), ("css", "CSS"),
        ("python", "Python"), ("openjdk", "Java"), ("mysql", "SQL")], 7)
    stack("stack-tools.svg", "FRAMEWORKS & TOOLS", [
        ("react", "React"), ("nextdotjs", "Next.js"), ("nodedotjs", "Node.js"), ("postgresql", "Postgres"),
        ("jupyter", "Jupyter"), ("cloudflare", "Cloudflare"), ("vercel", "Vercel"), ("prisma", "Prisma"),
        ("figma", "Figma"), ("androidstudio", "Android Studio")], 5)
    social_tiles()
