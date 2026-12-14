#!/usr/bin/env python3
"""
Genera los graficos pixel-art del README (carpeta assets/).

Uso:   python scripts/build_assets.py
Solo usa la libreria estandar de Python. Para cambiar habilidades, textos o
colores, edita la seccion CONFIG y vuelve a ejecutar el script.
"""
from pathlib import Path
import random

# ───────────────────────────── CONFIG ─────────────────────────────

NAME = "SAMUEL AMAYA"

TEXT = {
    "es": {
        "role": "DESARROLLADOR FULL STACK",
        "tagline": "FRONTEND · BACKEND · MÓVIL",
        "headers": {
            "about": ("HOJA DE PERSONAJE", "SOBRE MÍ"),
            "skills": ("ARSENAL", "HABILIDADES"),
            "projects": ("MISIONES", "PROYECTOS"),
            "activity": ("REGISTRO DE BATALLA", "ACTIVIDAD"),
        },
        "buttons": {"portfolio": "PORTAFOLIO", "email": "EMAIL", "lang": "ENGLISH"},
        "footer": "DISPONIBLE PARA NUEVAS MISIONES",
        "skills": [
            ("LENGUAJES", ["C#", "JAVASCRIPT", "PYTHON", "PHP", "HTML", "CSS"]),
            ("FRONTEND", ["REACT", "PRIMEREACT", "BOOTSTRAP"]),
            ("MÓVIL", ["REACT NATIVE", "FLUTTER", "TAMAGUI"]),
            ("BACKEND", ["DJANGO", "DJANGO REST FRAMEWORK", "LARAVEL", "ASP.NET"]),
            ("DATOS", ["MYSQL", "POSTGRESQL"]),
            ("HERRAMIENTAS", ["GITHUB", "POSTMAN", "KALI LINUX", "WEBMIN", "WINDOWS"]),
            ("IA", ["CLAUDE", "GEMINI", "CHATGPT", "GITHUB COPILOT", "OPENCODE"]),
        ],
    },
    "en": {
        "role": "FULL STACK DEVELOPER",
        "tagline": "FRONTEND · BACKEND · MOBILE",
        "headers": {
            "about": ("CHARACTER SHEET", "ABOUT ME"),
            "skills": ("ARSENAL", "SKILLS"),
            "projects": ("QUESTS", "PROJECTS"),
            "activity": ("BATTLE LOG", "ACTIVITY"),
        },
        "buttons": {"portfolio": "PORTFOLIO", "email": "EMAIL", "lang": "ESPAÑOL"},
        "footer": "AVAILABLE FOR NEW QUESTS",
        "skills": [
            ("LANGUAGES", ["C#", "JAVASCRIPT", "PYTHON", "PHP", "HTML", "CSS"]),
            ("FRONTEND", ["REACT", "PRIMEREACT", "BOOTSTRAP"]),
            ("MOBILE", ["REACT NATIVE", "FLUTTER", "TAMAGUI"]),
            ("BACKEND", ["DJANGO", "DJANGO REST FRAMEWORK", "LARAVEL", "ASP.NET"]),
            ("DATA", ["MYSQL", "POSTGRESQL"]),
            ("TOOLS", ["GITHUB", "POSTMAN", "KALI LINUX", "WEBMIN", "WINDOWS"]),
            ("AI", ["CLAUDE", "GEMINI", "CHATGPT", "GITHUB COPILOT", "OPENCODE"]),
        ],
    },
}

# Paleta tomada del avatar: negro, acero y carmesi.
BG = "#0b0a0c"        # fondo de los paneles
BG_CHIP = "#161214"   # fondo de cada habilidad
GLOW = "#3a1015"      # resplandor granate del banner
BORDER = "#3b1114"    # bordes
BLOOD = "#b91c1c"     # carmesi principal
EMBER = "#ef4444"     # carmesi claro (acentos)
STEEL_1 = "#f4f4f5"   # acero claro
STEEL_2 = "#d4d4d8"
STEEL_3 = "#a1a1aa"
STEEL_4 = "#71717a"   # acero oscuro
IRON = "#3f3f46"
IRON_DARK = "#27272a"

W = 840  # ancho de todos los paneles

# ───────────────────────── FUENTE PIXEL 5x7 ─────────────────────────

_G = {
    "A": ".###./#...#/#...#/#####/#...#/#...#/#...#",
    "B": "####./#...#/#...#/####./#...#/#...#/####.",
    "C": ".###./#...#/#..../#..../#..../#...#/.###.",
    "D": "####./#...#/#...#/#...#/#...#/#...#/####.",
    "E": "#####/#..../#..../####./#..../#..../#####",
    "F": "#####/#..../#..../####./#..../#..../#....",
    "G": ".###./#...#/#..../#.###/#...#/#...#/.###.",
    "H": "#...#/#...#/#...#/#####/#...#/#...#/#...#",
    "I": "###/.#./.#./.#./.#./.#./###",
    "J": "..###/...#./...#./...#./...#./#..#./.##..",
    "K": "#...#/#..#./#.#../##.../#.#../#..#./#...#",
    "L": "#..../#..../#..../#..../#..../#..../#####",
    "M": "#...#/##.##/#.#.#/#.#.#/#...#/#...#/#...#",
    "N": "#...#/##..#/#.#.#/#..##/#...#/#...#/#...#",
    "O": ".###./#...#/#...#/#...#/#...#/#...#/.###.",
    "P": "####./#...#/#...#/####./#..../#..../#....",
    "Q": ".###./#...#/#...#/#...#/#.#.#/#..#./.##.#",
    "R": "####./#...#/#...#/####./#.#../#..#./#...#",
    "S": ".####/#..../#..../.###./....#/....#/####.",
    "T": "#####/..#../..#../..#../..#../..#../..#..",
    "U": "#...#/#...#/#...#/#...#/#...#/#...#/.###.",
    "V": "#...#/#...#/#...#/#...#/#...#/.#.#./..#..",
    "W": "#...#/#...#/#...#/#.#.#/#.#.#/##.##/#...#",
    "X": "#...#/#...#/.#.#./..#../.#.#./#...#/#...#",
    "Y": "#...#/#...#/.#.#./..#../..#../..#../..#..",
    "Z": "#####/....#/...#./..#../.#.../#..../#####",
    "0": ".###./#...#/#..##/#.#.#/##..#/#...#/.###.",
    "1": ".#./##./.#./.#./.#./.#./###",
    "2": ".###./#...#/....#/...#./..#../.#.../#####",
    "3": "####./....#/....#/.###./....#/....#/####.",
    "4": "...#./..##./.#.#./#..#./#####/...#./...#.",
    "5": "#####/#..../####./....#/....#/#...#/.###.",
    "6": ".###./#..../#..../####./#...#/#...#/.###.",
    "7": "#####/....#/...#./..#../..#../..#../..#..",
    "8": ".###./#...#/#...#/.###./#...#/#...#/.###.",
    "9": ".###./#...#/#...#/.####/....#/....#/.###.",
    " ": ".../.../.../.../.../.../...",
    "#": ".#.#./.#.#./#####/.#.#./#####/.#.#./.#.#.",
    "+": ".../.../.#./###/.#./.../...",
    "-": ".../.../.../###/.../.../...",
    "/": "....#/....#/...#./..#../.#.../#..../#....",
    "&": ".##../#..#./#..#./.##../#.#.#/#..#./.##.#",
    "_": "...../...../...../...../...../...../#####",
}
# glifos de 1 columna
_G["."] = "/".join([".", ".", ".", ".", ".", ".", "#"])
_G[":"] = "/".join([".", ".", "#", ".", "#", ".", "."])
_G["·"] = "/".join([".", ".", ".", "#", ".", ".", "."])
_G["!"] = "/".join(["#", "#", "#", "#", "#", ".", "#"])
_G[">"] = "/".join(["#...", ".#..", "..#.", "...#", "..#.", ".#..", "#..."])

FONT = {k: v.split("/") for k, v in _G.items()}
ACUTE = ["...#.", "..#.."]          # se dibuja dos filas por encima
TILDE = [".#..#", "#.##."]
ACCENTED = {"Á": "A", "É": "E", "Í": "I", "Ó": "O", "Ú": "U", "Ñ": "N"}


def text_cells(s):
    """Devuelve (celdas, ancho) de un texto; cada celda es (col, fila)."""
    cells, x = [], 0
    for ch in s:
        mark = None
        if ch in ACCENTED:
            mark = TILDE if ch == "Ñ" else ACUTE
            ch = ACCENTED[ch]
        rows = FONT[ch]
        w = len(rows[0])
        for r, row in enumerate(rows):
            for c, v in enumerate(row):
                if v == "#":
                    cells.append((x + c, r))
        if mark:
            off = (w - 5) // 2
            for r, row in enumerate(mark):
                for c, v in enumerate(row):
                    if v == "#" and 0 <= c + off < w:
                        cells.append((x + c + off, r - 3))
        x += w + 1
    return cells, max(x - 1, 0)


def text_width(s, px):
    return text_cells(s)[1] * px


def cells_path(cells, px, ox, oy, fill, rows=None, extra=""):
    """Convierte celdas en un <path>, uniendo tramos horizontales."""
    by_row = {}
    for c, r in cells:
        if rows is None or r in rows:
            by_row.setdefault(r, []).append(c)
    d = []
    for r, cols in sorted(by_row.items()):
        cols = sorted(set(cols))
        start = prev = cols[0]
        for c in cols[1:] + [None]:
            if c is not None and c == prev + 1:
                prev = c
                continue
            d.append(f"M{ox + start * px} {oy + r * px}h{(prev - start + 1) * px}v{px}h-{(prev - start + 1) * px}z")
            start = prev = c
    if not d:
        return ""
    return f'<path d="{"".join(d)}" fill="{fill}"{extra}/>'


def text(s, px, x, y, fill, anchor="start", extra=""):
    cells, w = text_cells(s)
    if anchor == "middle":
        x -= w * px / 2
    elif anchor == "end":
        x -= w * px
    return cells_path(cells, px, round(x), round(y), fill, extra=extra)


# ───────────────────────── PIEZAS COMUNES ─────────────────────────

def frame(w, h, fill=BG, stroke=BORDER, n=6, x=0, y=0, sw=2):
    """Panel con esquinas recortadas estilo pixel."""
    a, b = x + sw / 2, y + sw / 2
    w, h = w - sw, h - sw
    d = (f"M{a + n} {b}h{w - 2 * n}v{n}h{n}v{h - 2 * n}h-{n}v{n}"
         f"h-{w - 2 * n}v-{n}h-{n}v-{h - 2 * n}h{n}z")
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def svg(w, h, body, style="", label=""):
    css = f"<style>{style}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>" if style else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{label}" shape-rendering="crispEdges">{css}{body}</svg>\n')


def diamond(x, y, px, fill):
    rows = ["..#..", ".###.", "#####", ".###.", "..#.."]
    cells = [(c, r) for r, row in enumerate(rows) for c, v in enumerate(row) if v == "#"]
    return cells_path(cells, px, x, y, fill)


def embers(w, h, n, seed, rise):
    rnd = random.Random(seed)
    out = []
    for _ in range(n):
        size = rnd.choice([2, 2, 3, 3, 4])
        x = rnd.randint(16, w - 16)
        y = h - rnd.randint(4, 22)
        color = rnd.choice([EMBER, EMBER, BLOOD, "#fca5a5"])
        dur = rnd.uniform(4.5, 9)
        delay = rnd.uniform(0, 9)
        drift = rnd.choice(["a", "b"])
        out.append(f'<rect class="e" x="{x}" y="{y}" width="{size}" height="{size}" fill="{color}" '
                   f'style="animation:{rise}{drift} {dur:.1f}s linear -{delay:.1f}s infinite"/>')
    return "".join(out)


def ember_css(name, height):
    return (f".e{{opacity:0}}"
            f"@keyframes {name}a{{0%{{transform:translate(0,0);opacity:0}}12%{{opacity:.9}}"
            f"70%{{opacity:.5}}100%{{transform:translate(14px,-{height}px);opacity:0}}}}"
            f"@keyframes {name}b{{0%{{transform:translate(0,0);opacity:0}}12%{{opacity:.8}}"
            f"70%{{opacity:.4}}100%{{transform:translate(-18px,-{height}px);opacity:0}}}}")


# ───────────────────────────── ESPADA ─────────────────────────────

def sword(x, y, px, length):
    """Espada horizontal apuntando a la derecha. `length` en celdas."""
    P = {}  # (col, fila) -> color ; 11 filas, la 5 es el eje

    def put(c, r, color):
        P[(c, r)] = color

    # pomo
    for c, r in [(1, 4), (0, 5), (1, 5), (2, 5), (1, 6)]:
        put(c, r, BLOOD)
    put(1, 5, EMBER)
    # empunadura
    for c in range(3, 13):
        for r in (4, 5, 6):
            put(c, r, IRON if (c // 2) % 2 else IRON_DARK)
    # guarda
    for r in range(0, 11):
        cols = [14] if r in (0, 10) else [13, 14, 15]
        for c in cols:
            put(c, r, BLOOD)
    for r in range(1, 10):
        put(13, r, EMBER)
    for r in range(1, 10):
        put(15, r, "#7f1d1d")
    put(14, 5, STEEL_1)
    # hoja
    tip = length - 1
    for c in range(16, length):
        left = tip - c  # celdas hasta la punta
        half = 2 if left >= 12 else (1 if left >= 5 else 0)
        for r in range(5 - half, 5 + half + 1):
            if half == 2:
                color = {3: STEEL_1, 4: STEEL_2, 5: STEEL_4, 6: STEEL_3, 7: STEEL_4}[r]
                if r == 5 and (c < 19 or left < 14):
                    color = STEEL_2
            elif half == 1:
                color = {4: STEEL_1, 5: STEEL_2, 6: STEEL_4}[r]
            else:
                color = STEEL_1
            put(c, r, color)

    by_color = {}
    for cell, color in P.items():
        by_color.setdefault(color, []).append(cell)
    body = "".join(cells_path(cells, px, x, y, color) for color, cells in by_color.items())
    blade = [cell for cell in P if cell[0] >= 16]
    clip = cells_path(blade, px, x, y, "#fff")
    bx, bw = x + 16 * px, (length - 16) * px
    shine = (f'<clipPath id="blade">{clip}</clipPath>'
             f'<g clip-path="url(#blade)"><path class="shine" d="M{bx - 60} {y}h28l-22 {11 * px}h-28z" '
             f'fill="#fff" opacity=".85"/></g>')
    css = (f".shine{{animation:shine 6s ease-in-out infinite}}"
           f"@keyframes shine{{0%,55%{{transform:translateX(0)}}85%,100%{{transform:translateX({bw + 120}px)}}}}")
    return body + shine, css


# ───────────────────────────── BANNER ─────────────────────────────

def banner(lang):
    t = TEXT[lang]
    H = 300
    px = 8
    cells, wc = text_cells(NAME)
    tx = round((W - wc * px) / 2)
    ty = 54
    title = (
        cells_path(cells, px, tx + px // 2, ty + px // 2, "#5f0f14")
        + cells_path(cells, px, tx, ty, STEEL_1, rows={0, 1})
        + cells_path(cells, px, tx, ty, STEEL_2, rows={2, 3, 4})
        + cells_path(cells, px, tx, ty, STEEL_3, rows={5, 6})
    )
    spx = 4
    slen = 132
    sword_svg, sword_css = sword(round((W - slen * spx) / 2), 138, spx, slen)
    role = text(t["role"], 4, W / 2, 204, EMBER, "middle")
    tag = text(t["tagline"], 3, W / 2, 252, STEEL_3, "middle")

    defs = (
        f'<defs><radialGradient id="glow" cx="50%" cy="46%" r="62%">'
        f'<stop offset="0" stop-color="{GLOW}"/><stop offset="1" stop-color="{BG}"/></radialGradient>'
        f'<pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse">'
        f'<rect width="4" height="1" fill="#000" opacity=".22"/></pattern>'
        f'<clipPath id="panel"><path d="M6 0h{W - 12}v6h6v{H - 12}h-6v6h-{W - 12}v-6h-6v-{H - 12}h6z"/></clipPath></defs>'
    )
    body = (
        defs
        + '<g clip-path="url(#panel)">'
        + f'<rect width="{W}" height="{H}" fill="url(#glow)"/>'
        + f'<rect width="{W}" height="{H}" fill="url(#scan)"/>'
        + embers(W, H, 26, 7, "rise")
        + "</g>"
        + frame(W, H, fill="none")
        + "".join(diamond(x, y, 2, BLOOD) for x, y in [(14, 14), (W - 24, 14), (14, H - 24), (W - 24, H - 24)])
        + title + sword_svg + role + tag
    )
    css = ember_css("rise", H - 30) + sword_css
    return svg(W, H, body, css, f"{NAME} - {t['role']}")


# ─────────────────────────── ENCABEZADOS ───────────────────────────

def header(lang, key):
    title, sub = TEXT[lang]["headers"][key]
    H = 56
    tw = text_width(title, 4)
    sw_ = text_width(sub, 2)
    line_x0 = 56 + tw + 18
    line_x1 = W - 24 - sw_ - 16
    line = ""
    if line_x1 - line_x0 > 30:
        line = (f'<rect x="{line_x0}" y="27" width="{line_x1 - line_x0}" height="2" fill="{BORDER}"/>'
                f'<rect x="{line_x0}" y="25" width="6" height="6" fill="{BLOOD}"/>')
    body = (
        frame(W, H)
        + f'<rect x="2" y="8" width="4" height="{H - 16}" fill="{BLOOD}"/>'
        + diamond(22, 18, 4, EMBER)
        + text(title, 4, 56, 14, STEEL_1)
        + line
        + text(sub, 2, W - 24, 21, STEEL_4, "end")
    )
    return svg(W, H, body, label=sub.title())


# ──────────────────────────── HABILIDADES ────────────────────────────

def skills(lang):
    px = 3
    pad_x, pad_y = 24, 24
    chip_h, chip_pad, gap = 37, 12, 8
    row_gap = 10
    label_w = max(text_width(lbl, px) for lbl, _ in TEXT[lang]["skills"]) + 2 * chip_pad
    x0 = pad_x + label_w + 14
    max_x = W - pad_x
    out, y = [], pad_y
    for label, items in TEXT[lang]["skills"]:
        # etiqueta de categoria
        out.append(f'<rect x="{pad_x}" y="{y}" width="{label_w}" height="{chip_h}" fill="{BLOOD}"/>')
        out.append(f'<rect x="{pad_x}" y="{y + chip_h - 4}" width="{label_w}" height="4" fill="#7f1d1d"/>')
        out.append(text(label, px, pad_x + chip_pad, y + 8, "#fff"))
        x = x0
        for item in items:
            w = text_width(item, px) + 2 * chip_pad
            if x + w > max_x:
                x = x0
                y += chip_h + row_gap
            out.append(f'<rect x="{x + 1}" y="{y + 1}" width="{w - 2}" height="{chip_h - 2}" '
                       f'fill="{BG_CHIP}" stroke="{BORDER}" stroke-width="2"/>')
            out.append(f'<rect x="{x}" y="{y}" width="4" height="4" fill="{BLOOD}"/>')
            out.append(text(item, px, x + chip_pad, y + 8, STEEL_2))
            x += w + gap
        y += chip_h + row_gap + 6
    H = y - row_gap - 6 + pad_y
    alt = "; ".join(f"{lbl}: {', '.join(it)}" for lbl, it in TEXT[lang]["skills"])
    return svg(W, H, frame(W, H) + "".join(out), label=alt.title())


# ───────────────────────── BOTONES Y PIE ─────────────────────────

def button(label, primary):
    px = 3
    w = text_width(label, px) + 44
    h = 44
    if primary:
        body = (frame(w, h, fill=BLOOD, stroke="#7f1d1d", n=4)
                + text(label, px, w / 2, 13, "#fff", "middle"))
    else:
        body = (frame(w, h, fill=BG, stroke=BLOOD, n=4)
                + text(label, px, w / 2, 13, STEEL_1, "middle"))
    return svg(w, h, body, label=label.title())


def footer(lang):
    H = 64
    msg = "> " + TEXT[lang]["footer"]
    px = 3
    tw = text_width(msg, px)
    x = round((W - tw - 5 * px) / 2)
    body = (
        f'<defs><clipPath id="p"><rect width="{W}" height="{H}"/></clipPath></defs>'
        + frame(W, H)
        + f'<g clip-path="url(#p)">{embers(W, H, 12, 21, "up")}</g>'
        + text(msg, px, x, 22, STEEL_2)
        + text(">", px, x, 22, EMBER)
        + f'<rect class="cur" x="{x + tw + 2 * px}" y="22" width="{4 * px}" height="{7 * px}" fill="{EMBER}"/>'
    )
    css = ember_css("up", H) + ".cur{animation:blink 1.1s steps(1) infinite}@keyframes blink{50%{opacity:0}}"
    return svg(W, H, body, css, TEXT[lang]["footer"].capitalize())


# ───────────────────────────── SALIDA ─────────────────────────────

def main():
    out = Path(__file__).resolve().parent.parent / "assets"
    out.mkdir(exist_ok=True)
    files = {}
    for lang in TEXT:
        files[f"banner-{lang}.svg"] = banner(lang)
        files[f"skills-{lang}.svg"] = skills(lang)
        files[f"footer-{lang}.svg"] = footer(lang)
        for key in TEXT[lang]["headers"]:
            files[f"header-{key}-{lang}.svg"] = header(lang, key)
        b = TEXT[lang]["buttons"]
        files[f"btn-portfolio-{lang}.svg"] = button(b["portfolio"], True)
        files[f"btn-email-{lang}.svg"] = button(b["email"], False)
        files[f"btn-lang-{lang}.svg"] = button(b["lang"], False)
    for name, content in files.items():
        (out / name).write_text(content, encoding="utf-8")
        print(f"assets/{name}  {len(content) / 1024:.1f} KB")


if __name__ == "__main__":
    main()
