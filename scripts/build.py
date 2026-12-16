#!/usr/bin/env python3
"""Genera los SVG pixel-art del README del perfil a partir de data/contributions.json.

Sin dependencias ni fuentes externas: el lettering es una fuente bitmap 5x7 propia
y cada edificio del skyline es una semana de contribuciones del último año.
Uso: python3 scripts/build.py [directorio_salida]
"""
import json
import math
import pathlib
import random
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "assets"
DATA = ROOT / "data" / "contributions.json"

ACCENT = "#E8643A"
SHADOW = "#7A2C14"
GREEN = "#7CE3A1"

THEMES = {
    "dark": dict(
        sky=["#080B14", "#0B1020", "#10162B", "#171B38", "#221F44", "#33264C", "#4A2D52", "#63355A"],
        ink="#F0EEE8", mute="#A3A8B3", body=["#10131C", "#161B28", "#1D2333"], edge="#05070C",
        win="#F5C26B", win_off="#232A3D", orb="#F4EFD8", orb_shade="#CFC9A8", frame="#0F1115",
    ),
    "light": dict(
        sky=["#9ED3EE", "#B0DCF1", "#C3E5F3", "#D6EBF0", "#E8EEE6", "#F3EEDB", "#F8E7C6", "#F9DDB3"],
        ink="#14161C", mute="#3E4350", body=["#2A2F3B", "#343A48", "#3F4656"], edge="#161920",
        win="#FFD98A", win_off="#555C6E", orb="#FFC94D", orb_shade="#F2A93B", frame="#14161C",
    ),
}

# --- fuente bitmap 5x7 -------------------------------------------------------
G = {}
def glyph(ch, *rows):
    G[ch] = rows
glyph("A", "01110", "10001", "10001", "11111", "10001", "10001", "10001")
glyph("B", "11110", "10001", "10001", "11110", "10001", "10001", "11110")
glyph("C", "01110", "10001", "10000", "10000", "10000", "10001", "01110")
glyph("D", "11110", "10001", "10001", "10001", "10001", "10001", "11110")
glyph("E", "11111", "10000", "10000", "11110", "10000", "10000", "11111")
glyph("F", "11111", "10000", "10000", "11110", "10000", "10000", "10000")
glyph("G", "01110", "10001", "10000", "10111", "10001", "10001", "01111")
glyph("H", "10001", "10001", "10001", "11111", "10001", "10001", "10001")
glyph("I", "01110", "00100", "00100", "00100", "00100", "00100", "01110")
glyph("J", "00111", "00010", "00010", "00010", "00010", "10010", "01100")
glyph("K", "10001", "10010", "10100", "11000", "10100", "10010", "10001")
glyph("L", "10000", "10000", "10000", "10000", "10000", "10000", "11111")
glyph("M", "10001", "11011", "10101", "10101", "10001", "10001", "10001")
glyph("N", "10001", "11001", "10101", "10011", "10001", "10001", "10001")
glyph("O", "01110", "10001", "10001", "10001", "10001", "10001", "01110")
glyph("P", "11110", "10001", "10001", "11110", "10000", "10000", "10000")
glyph("Q", "01110", "10001", "10001", "10001", "10101", "10010", "01101")
glyph("R", "11110", "10001", "10001", "11110", "10100", "10010", "10001")
glyph("S", "01111", "10000", "10000", "01110", "00001", "00001", "11110")
glyph("T", "11111", "00100", "00100", "00100", "00100", "00100", "00100")
glyph("U", "10001", "10001", "10001", "10001", "10001", "10001", "01110")
glyph("V", "10001", "10001", "10001", "10001", "10001", "01010", "00100")
glyph("W", "10001", "10001", "10001", "10101", "10101", "11011", "10001")
glyph("X", "10001", "10001", "01010", "00100", "01010", "10001", "10001")
glyph("Y", "10001", "10001", "01010", "00100", "00100", "00100", "00100")
glyph("Z", "11111", "00001", "00010", "00100", "01000", "10000", "11111")
glyph("0", "01110", "10001", "10011", "10101", "11001", "10001", "01110")
glyph("1", "00100", "01100", "00100", "00100", "00100", "00100", "01110")
glyph("2", "01110", "10001", "00001", "00110", "01000", "10000", "11111")
glyph("3", "11110", "00001", "00001", "01110", "00001", "00001", "11110")
glyph("4", "00010", "00110", "01010", "10010", "11111", "00010", "00010")
glyph("5", "11111", "10000", "11110", "00001", "00001", "10001", "01110")
glyph("6", "00110", "01000", "10000", "11110", "10001", "10001", "01110")
glyph("7", "11111", "00001", "00010", "00100", "01000", "01000", "01000")
glyph("8", "01110", "10001", "10001", "01110", "10001", "10001", "01110")
glyph("9", "01110", "10001", "10001", "01111", "00001", "00010", "01100")
glyph(".", "00000", "00000", "00000", "00000", "00000", "00000", "00100")
glyph(",", "00000", "00000", "00000", "00000", "00000", "00100", "01000")
glyph(":", "00000", "00100", "00000", "00000", "00000", "00100", "00000")
glyph(">", "10000", "01000", "00100", "00010", "00100", "01000", "10000")
glyph("-", "00000", "00000", "00000", "11111", "00000", "00000", "00000")
glyph("+", "00000", "00100", "00100", "11111", "00100", "00100", "00000")
glyph("#", "01010", "01010", "11111", "01010", "11111", "01010", "01010")
glyph("·", "00000", "00000", "00000", "00100", "00000", "00000", "00000")
glyph(" ", *["00000"] * 7)
ACCENTED = {"Á": "A", "É": "E", "Í": "I", "Ó": "O", "Ú": "U"}


def rect(x, y, w, h):
    return f"M{x} {y}h{w}v{h}h-{w}z"


def text_path(txt, x, y, s, color, gap=1, extra=""):
    """Un único <path> por texto; devuelve (svg, ancho)."""
    d, cx = [], x
    for ch in txt:
        base = ACCENTED.get(ch, ch)
        rows = G.get(base)
        if rows is None:
            raise ValueError(f"glifo no definido: {ch!r}")
        for r, row in enumerate(rows):
            for c, v in enumerate(row):
                if v == "1":
                    d.append(rect(cx + c * s, y + r * s, s - 1, s - 1))
        if ch in ACCENTED:
            d.append(rect(cx + 3 * s, y - 2 * s, s - 1, s - 1))
        cx += (5 + gap) * s
    return f'<path {extra} fill="{color}" d="{"".join(d)}"/>', cx - x - gap * s


def stepped(w, h, c=12, n=4):
    pts = [(c, 0), (w - c, 0), (w - c, n), (w - n, n), (w - n, c), (w, c), (w, h - c), (w - n, h - c), (w - n, h - n),
           (w - c, h - n), (w - c, h), (c, h), (c, h - n), (n, h - n), (n, h - c), (0, h - c), (0, c), (n, c), (n, n), (c, n)]
    return " ".join(f"{a},{b}" for a, b in pts)


STYLE = """<style>
.tw{animation:tw 3.4s ease-in-out infinite}
.bl{animation:bl 1.1s steps(1) infinite}
.wb{animation:wb 5s steps(1) infinite}
.cloud{animation:drift 70s linear infinite}
.type{transform-box:fill-box;transform-origin:right;animation:reveal 12s steps(41) infinite}
.cur{animation:bl 1.1s steps(1) infinite,move 12s steps(41) infinite}
.walk{animation:walk 16s linear infinite}
.fa{animation:fa .5s steps(1) infinite}.fb{animation:fb .5s steps(1) infinite}
@keyframes tw{0%,100%{opacity:.15}50%{opacity:1}}
@keyframes bl{0%,49%{opacity:1}50%,100%{opacity:0}}
@keyframes wb{0%,60%{opacity:1}61%,100%{opacity:.15}}
@keyframes drift{from{transform:translateX(-260px)}to{transform:translateX(1260px)}}
@keyframes reveal{0%,8%{transform:scaleX(1)}34%,100%{transform:scaleX(0)}}
@keyframes move{0%,8%{transform:translateX(0)}34%,100%{transform:translateX(var(--w))}}
@keyframes walk{from{transform:translateX(-60px)}to{transform:translateX(1240px)}}
@keyframes fa{0%,49%{opacity:1}50%,100%{opacity:0}}
@keyframes fb{0%,49%{opacity:0}50%,100%{opacity:1}}
@media (prefers-reduced-motion:reduce){.tw,.bl,.wb,.cloud,.type,.cur,.walk,.fa,.fb{animation:none!important}.type{display:none}.cur{transform:translateX(var(--w))}.tw{opacity:.6}.fb{opacity:0}}
</style>"""


# --- datos ------------------------------------------------------------------
def weekly_counts():
    cal = json.loads(DATA.read_text(encoding="utf-8"))
    weeks = [sum(d["contributionCount"] for d in w["contributionDays"]) for w in cal["weeks"]]
    return cal["totalContributions"], weeks


def building_height(count, peak):
    if count == 0:
        return 12
    return 20 + int(round(54 * math.sqrt(count / peak) / 4)) * 4


# --- escena -----------------------------------------------------------------
def orb(cx, cy, t, mode):
    """Luna (oscuro) o sol (claro) en pixel art, círculo de radio 7 celdas."""
    s, r = 8, 7
    cells, shade = [], []
    for j in range(-r, r + 1):
        for i in range(-r, r + 1):
            if i * i + j * j <= r * r + 2:
                dark = mode == "dark" and (i - 3) ** 2 + (j + 2) ** 2 <= 30 and i * i + j * j > 12
                (shade if dark else cells).append(rect(cx + i * s, cy + j * s, s, s))
    out = f'<path fill="{t["orb"]}" d="{"".join(cells)}"/>'
    if shade:
        out += f'<path fill="{t["orb_shade"]}" d="{"".join(shade)}"/>'
    if mode == "light":  # rayos
        rays = []
        for i in range(8):
            a = i * math.pi / 4
            rays.append(rect(int(cx + math.cos(a) * 11 * s) // 4 * 4, int(cy + math.sin(a) * 11 * s) // 4 * 4, 8, 8))
        out += f'<path class="bl" fill="{t["orb"]}" opacity=".7" d="{"".join(rays)}"/>'
    return out


def clouds(t):
    blob = lambda x, y: rect(x, y, 56, 8) + rect(x + 8, y - 8, 32, 8) + rect(x + 16, y - 16, 16, 8) + rect(x + 40, y - 8, 16, 8)
    one = f'<path fill="#FFFFFF" opacity=".75" d="{blob(0, 0)}"/>'
    return (f'<g class="cloud" style="animation-delay:-8s" transform="translate(0 70)">{one}</g>'
            f'<g class="cloud" style="animation-delay:-38s" transform="translate(0 130)">{one}</g>')


def skyline(total, weeks, t, mode, base_y, x0, bw):
    rnd = random.Random(11 if mode == "dark" else 12)
    peak = max(weeks) or 1
    peak_i = weeks.index(max(weeks))
    shapes = {0: [], 1: [], 2: []}
    lit, blink = [], [[], [], []]
    antenna = ""
    for i, c in enumerate(weeks):
        h = building_height(c, peak)
        x, y = x0 + i * bw, base_y - h
        shapes[i % 3].append(rect(x, y, bw, h))
        shapes[i % 3].append(rect(x, y, bw, 2))
        if h > 12:
            for wy in range(y + 10, base_y - 6, 10):
                for wx in (x + 4, x + 12):
                    if rnd.random() < 0.58:
                        (blink[rnd.randrange(3)] if rnd.random() < 0.12 else lit).append(rect(wx, wy, 4, 5))
        if i == peak_i:  # la semana récord lleva antena con luz
            antenna = (f'<path fill="{t["body"][2]}" d="{rect(x + 9, y - 24, 4, 24)}"/>'
                       f'<rect class="bl" x="{x + 8}" y="{y - 32}" width="6" height="6" fill="{ACCENT}"/>')
    out = [f'<path fill="{t["body"][k]}" d="{"".join(v)}"/>' for k, v in shapes.items() if v]
    out.append(f'<path fill="{t["win"]}" d="{"".join(lit)}"/>')
    for k, group in enumerate(blink):
        if group:
            out.append(f'<path class="wb" style="animation-delay:{k * 1.6}s" fill="{t["win"]}" d="{"".join(group)}"/>')
    out.append(antenna)
    out.append(f'<path fill="{t["edge"]}" d="{rect(0, base_y, 1200, 40)}"/>')
    return "\n  ".join(out)


def banner(mode):
    t = THEMES[mode]
    W, H, base = 1200, 420, 372
    total, weeks = weekly_counts()
    rnd = random.Random(5)
    bands = "".join(f'<rect y="{i * 48}" width="{W}" height="48" fill="{c}"/>' for i, c in enumerate(t["sky"]))
    if mode == "dark":
        decor = "".join(
            f'<rect class="tw" style="animation-delay:{rnd.random() * 3.4:.2f}s" x="{rnd.randrange(8, W - 8, 8)}" '
            f'y="{rnd.randrange(8, 250, 8)}" width="4" height="4" fill="{rnd.choice([t["ink"], t["ink"], ACCENT, GREEN])}"/>'
            for _ in range(46))
    else:
        decor = clouds(t)
    title, _ = text_path("TOMÁS MEDINA", 64, 88, 9, t["ink"])
    shadow, _ = text_path("TOMÁS MEDINA", 69, 93, 9, SHADOW if mode == "dark" else "#F3B79B")
    folio, _ = text_path("PORTAFOLIO 2026 · BUCARAMANGA", 64, 44, 2, t["mute"])
    sub, _ = text_path("DESARROLLADOR .NET", 64, 182, 4, ACCENT)
    tag, tagw = text_path("APIS PROBADAS, DOCUMENTADAS Y MANTENIBLES", 64, 232, 3, t["ink"])
    caption, _ = text_path(f"{total} CONTRIBUCIONES · CADA EDIFICIO ES UNA SEMANA", 64, 394, 2, t["ink"])
    dashes = "".join(rect(64 + i * 16, 214, 8, 4) for i in range(40))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
  <title id="t">Tomás Medina, desarrollador .NET</title>
  <desc id="d">Banner pixel-art con un skyline de {total} contribuciones del último año, una semana por edificio, y el lema APIs probadas, documentadas y mantenibles.</desc>
  {STYLE}
  <polygon points="{stepped(W, H)}" fill="{t["frame"]}"/>
  <clipPath id="c"><polygon points="{stepped(W, H)}"/></clipPath>
  <g clip-path="url(#c)">
  {bands}
  {decor}
  {orb(1010, 120, t, mode)}
  {skyline(total, weeks, t, mode, base, 17, 22)}
  {folio}
  {shadow}
  {title}
  {sub}
  <path fill="{t["mute"]}" opacity=".6" d="{dashes}"/>
  {tag}
  <rect class="type" x="60" y="226" width="{tagw + 14}" height="34" fill="{t["sky"][4] if mode == "dark" else t["sky"][4]}"/>
  <rect class="cur" style="--w:{tagw + 8}px" x="60" y="230" width="12" height="21" fill="{ACCENT}"/>
  <rect y="{base + 20}" width="{W}" height="28" fill="{t["edge"]}"/>
  <g style="mix-blend-mode:normal">{caption.replace(f'fill="{t["ink"]}"', 'fill="#F0EEE8"')}</g>
  </g>
  <polygon points="{stepped(W - 8, H - 8)}" transform="translate(4 4)" fill="none" stroke="{ACCENT}" stroke-width="2" opacity=".6"/>
</svg>
'''


def header(title, mode):
    s, pad, W, h = 4, 22, 1000, 56
    _, tw = text_path(title, 0, 0, s, "#fff")
    bw = tw + pad * 2 + 6 * s + 8
    y = (h - 7 * s) // 2
    arrow, _ = text_path(">", pad, y, s, ACCENT)
    label, _ = text_path(title, pad + 6 * s, y, s, "#F0EEE8")
    dashes = "".join(rect(bw + 20 + i * 16, h // 2 - 2, 8, 4) for i in range((W - bw - 56) // 16))
    line = "#6B7080"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" aria-label="{title}">
  <title>{title}</title>
  {STYLE}
  <polygon points="{stepped(bw, h, 8)}" fill="#0F1115"/>
  {arrow}{label}
  <path fill="{line}" opacity=".7" d="{dashes}"/>
  <rect class="bl" x="{W - 20}" y="{h // 2 - 6}" width="12" height="12" fill="{ACCENT}"/>
</svg>
'''


SPRITE = {
    "head": ["..hhhh..", ".hhhhhh.", ".sessse.", ".ssssss.", "..aaaa..", ".aaaaaa.", "saaaaaas", ".aaaaaa.", "..pppp.."],
    "a": [".pp..pp.", ".kk..kk."],
    "b": ["..pppp..", "..kkkk.."],
}
PAL = {"h": "#3B2A20", "s": "#F2C9A0", "e": "#14161C", "a": ACCENT, "p": "#2F3A66", "k": "#14161C"}


def sprite(rows, s, ox, oy):
    by = {}
    for r, row in enumerate(rows):
        for c, ch in enumerate(row):
            if ch != ".":
                by.setdefault(ch, []).append(rect(ox + c * s, oy + r * s, s, s))
    return "".join(f'<path fill="{PAL[k]}" d="{"".join(v)}"/>' for k, v in by.items())


def footer(mode):
    t = THEMES[mode]
    W, H, s = 1200, 120, 5
    ground = 92
    text, _ = text_path("GRACIAS POR PASAR · HASTA LA PRÓXIMA", 64, 24, 3, t["ink"] if mode == "light" else "#F0EEE8")
    body = sprite(SPRITE["head"], s, 0, ground - 11 * s)
    legs_a = sprite(SPRITE["a"], s, 0, ground - 2 * s)
    legs_b = sprite(SPRITE["b"], s, 0, ground - 2 * s)
    dashes = "".join(rect(i * 16, ground + 6, 8, 4) for i in range(W // 16))
    bg = t["sky"][1] if mode == "dark" else t["sky"][4]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Gracias por pasar">
  <title>Gracias por pasar</title>
  {STYLE}
  <polygon points="{stepped(W, H)}" fill="{bg}"/>
  {text}
  <path fill="{t["mute"]}" opacity=".6" d="{dashes}"/>
  <g class="walk">{body}<g class="fa">{legs_a}</g><g class="fb">{legs_b}</g></g>
</svg>
'''


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for mode in THEMES:
        (OUT / f"banner-{mode}.svg").write_text(banner(mode), encoding="utf-8")
        (OUT / f"footer-{mode}.svg").write_text(footer(mode), encoding="utf-8")
    for title, name in [("STACK", "stack"), ("PROYECTOS", "proyectos"), ("CÓMO TRABAJO", "como-trabajo"), ("CONTACTO", "contacto")]:
        (OUT / f"h-{name}.svg").write_text(header(title, "dark"), encoding="utf-8")
    print("ok:", ", ".join(sorted(p.name for p in OUT.glob("*.svg"))))


if __name__ == "__main__":
    main()
