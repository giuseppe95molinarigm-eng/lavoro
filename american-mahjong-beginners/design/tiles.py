"""Original SVG tile set for 'American Mahjong for Beginners'.
Each tile: viewBox 0 0 60 82. Codes: 1B..9B, 1C..9C, 1D..9D, RD, GD, WD, N E W S, F, J, X (back)."""

COL = {"B": "#2E8B57", "C": "#D1453B", "D": "#2F6DB5", "ink": "#000000", "face": "#FFFDF7", "edge": "#E9E2D0"}
CJK = "'WenQuanYi Zen Hei', sans-serif"
SANS = "Inter, 'DejaVu Sans', sans-serif"
NUM_CN = "一二三四五六七八九"

def _dots(n):
    P = {1: [(30, 43, 14)], 2: [(30, 27, 8.5), (30, 59, 8.5)],
         3: [(18, 22, 7.5), (30, 43, 7.5), (42, 64, 7.5)],
         4: [(19, 28, 7.5), (41, 28, 7.5), (19, 58, 7.5), (41, 58, 7.5)],
         5: [(18, 24, 7), (42, 24, 7), (30, 43, 7), (18, 62, 7), (42, 62, 7)],
         6: [(20, 22, 7), (40, 22, 7), (20, 43, 7), (40, 43, 7), (20, 64, 7), (40, 64, 7)],
         7: [(16, 18, 5.5), (30, 26, 5.5), (44, 34, 5.5), (20, 50, 6), (40, 50, 6), (20, 66, 6), (40, 66, 6)],
         8: [(20, 18, 6), (40, 18, 6), (20, 34, 6), (40, 34, 6), (20, 50, 6), (40, 50, 6), (20, 66, 6), (40, 66, 6)],
         9: [(x, y, 6) for y in (22, 43, 64) for x in (16, 30, 44)]}
    out = []
    for x, y, r in P[n]:
        out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{COL["D"]}"/>'
                   f'<circle cx="{x}" cy="{y}" r="{r*0.62:.1f}" fill="none" stroke="#fff" stroke-width="{max(1,r*0.18):.1f}"/>'
                   f'<circle cx="{x}" cy="{y}" r="{r*0.22:.1f}" fill="#fff"/>')
    return "".join(out)

def _stick(x, y, h, w=6.5):
    c = COL["B"]
    return (f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="{w/2}" fill="{c}"/>'
            f'<rect x="{x-w/2}" y="{y-1}" width="{w}" height="2" fill="#1d6b41"/>'
            f'<rect x="{x-1}" y="{y-h/2+2}" width="2" height="{h-4}" fill="#77B492"/>')

def _bams(n):
    if n == 1:  # original stylised bird
        g = COL["B"]
        return (f'<path d="M14 58 Q10 70 20 70 L22 60 Z" fill="{COL["C"]}"/>'
                f'<path d="M18 62 Q8 66 10 76 L22 64 Z" fill="#F2A541"/>'
                f'<ellipse cx="30" cy="50" rx="15" ry="12" fill="{g}"/>'
                f'<path d="M24 48 Q32 40 40 50 Q32 54 24 48Z" fill="#7cc79a"/>'
                f'<circle cx="40" cy="31" r="8" fill="{g}"/>'
                f'<circle cx="42" cy="29" r="2" fill="#fff"/><circle cx="42.5" cy="29" r="1" fill="{COL["ink"]}"/>'
                f'<path d="M47 30 L55 32 L47 34 Z" fill="#F2A541"/>'
                f'<path d="M36 23 Q38 15 44 18 Q40 20 40 24Z" fill="{COL["C"]}"/>'
                f'<path d="M26 62 L24 72 M34 62 L35 72" stroke="#F2A541" stroke-width="2"/>')
    L = {2: [(30, 27), (30, 59)], 3: [(30, 26), (20, 60), (40, 60)],
         4: [(20, 27), (40, 27), (20, 59), (40, 59)], 5: [(18, 27), (42, 27), (30, 43), (18, 59), (42, 59)],
         6: [(x, y) for y in (27, 59) for x in (17, 30, 43)],
         7: [(30, 18)] + [(x, y) for y in (42, 66) for x in (17, 30, 43)],
         8: [(x, y) for y in (27, 59) for x in (13, 24, 36, 47)],
         9: [(x, y) for y in (20, 43, 66) for x in (17, 30, 43)]}
    h = {2: 26, 3: 26, 4: 26, 5: 22, 6: 26, 7: 18, 8: 26, 9: 18}[n]
    w = 5.5 if n == 8 else 6.5
    return "".join(_stick(x, y, h, w) for x, y in L[n])

def _craks(n):
    return (f'<text x="30" y="38" text-anchor="middle" font-family="{CJK}" font-size="24" fill="{COL["ink"]}">{NUM_CN[n-1]}</text>'
            f'<text x="30" y="68" text-anchor="middle" font-family="{CJK}" font-size="25" fill="{COL["C"]}">萬</text>')

def _index(txt, color):
    return f'<text x="5.5" y="17" font-family="{SANS}" font-weight="900" font-size="15" fill="{color}">{txt}</text>'

def tile_svg(code, w=40, back="#1F6B43", highlight=None, label=None):
    """Return an inline SVG for one tile. highlight: CSS color for a glowing outline."""
    h = w * 82 / 60
    body = ""
    if code == "X":
        face = f'<rect x="1.5" y="1.5" width="57" height="74" rx="8" fill="{back}"/>' \
               f'<rect x="7" y="7" width="46" height="63" rx="5" fill="none" stroke="#6D9F85" stroke-width="2"/>'
    else:
        face = f'<rect x="1.5" y="1.5" width="57" height="74" rx="8" fill="{COL["face"]}" stroke="{COL["edge"]}" stroke-width="1.2"/>'
        if len(code) == 2 and code[0].isdigit():
            n, s = int(code[0]), code[1]
            body = {"B": _bams, "C": _craks, "D": _dots}[s](n) + _index(code[0], COL[s])
        elif code == "RD":
            body = (f'<rect x="12" y="20" width="36" height="46" rx="5" fill="none" stroke="{COL["C"]}" stroke-width="2.5"/>'
                    f'<text x="30" y="55" text-anchor="middle" font-family="{CJK}" font-size="30" fill="{COL["C"]}">中</text>' + _index("R", COL["C"]))
        elif code == "GD":
            body = (f'<rect x="12" y="20" width="36" height="46" rx="5" fill="none" stroke="{COL["B"]}" stroke-width="2.5"/>'
                    f'<text x="30" y="55" text-anchor="middle" font-family="{CJK}" font-size="30" fill="{COL["B"]}">發</text>' + _index("G", COL["B"]))
        elif code == "WD":
            body = (f'<rect x="13" y="18" width="34" height="50" rx="4" fill="none" stroke="{COL["D"]}" stroke-width="3.5"/>'
                    f'<rect x="19" y="24" width="22" height="38" rx="2" fill="none" stroke="{COL["D"]}" stroke-width="1.5"/>' + _index("0", COL["D"]))
        elif code in "NEWS" and len(code) == 1:
            cn = {"N": "北", "E": "東", "W": "西", "S": "南"}[code]
            body = (f'<text x="30" y="52" text-anchor="middle" font-family="{SANS}" font-weight="800" font-size="34" fill="{COL["ink"]}">{code}</text>'
                    f'<text x="30" y="70" text-anchor="middle" font-family="{CJK}" font-size="13" fill="#6b7280">{cn}</text>')
        elif code == "F":
            pet = "".join(f'<ellipse cx="30" cy="31" rx="6" ry="11" fill="#EC7AA4" transform="rotate({a} 30 42)"/>' for a in range(0, 360, 72))
            body = (f'<path d="M30 50 Q28 62 30 72" stroke="{COL["B"]}" stroke-width="2.5" fill="none"/>'
                    f'<ellipse cx="23" cy="64" rx="6" ry="3" fill="{COL["B"]}" transform="rotate(-30 23 64)"/>'
                    + pet + f'<circle cx="30" cy="42" r="5" fill="#F2C14E"/>' + _index("F", "#C2457A"))
        elif code == "J":
            body = (f'<path d="M30 14 L34 25 L46 25 L36 32 L40 44 L30 37 L20 44 L24 32 L14 25 L26 25 Z" fill="#F2C14E" stroke="#C99A1E" stroke-width="1"/>'
                    f'<text x="30" y="62" text-anchor="middle" font-family="{SANS}" font-weight="900" font-size="12.5" letter-spacing=".5" fill="#6D3FB0">JOKER</text>'
                    f'<rect x="10" y="66" width="40" height="3" rx="1.5" fill="#DACDE5"/>')
    hl = f'<rect x="-1" y="-1" width="62" height="84" rx="10" fill="none" stroke="{highlight}" stroke-width="3"/>' if highlight else ""
    lab = ""
    return (f'<svg class="tile" xmlns="http://www.w3.org/2000/svg" viewBox="-2 -2 64 86" width="{w}" height="{h:.0f}">'
            f'<rect x="1.5" y="6" width="57" height="74" rx="8" fill="{back}"/>{face}{body}{hl}</svg>')

def fit_width(codes, w, gap, group_gap, avail):
    """Largest tile width <= w that keeps the whole row on one line within avail px."""
    groups = [g.split() for g in codes.split("|") if g.split()]
    n = sum(len(g) for g in groups)
    fixed = sum(gap * (len(g) - 1) for g in groups) + group_gap * (len(groups) - 1)
    return max(18, min(w, int((avail - fixed) / n)))

def tile_row(codes, w=40, back="#1F6B43", gap=3, group_gap=12, caption=None, avail=None):
    """codes: string like '2B 2B 2B | 4C 4C'. A trailing * highlights the tile.
    avail: if given, shrink the tiles so the row never wraps."""
    if avail:
        w = fit_width(codes, w, gap, group_gap, avail)
    parts = []
    for grp in codes.split("|"):
        tiles = []
        for c in grp.split():
            hl = "#F26B5B" if c.endswith("*") else None
            tiles.append(tile_svg(c.rstrip("*"), w, back, hl))
        parts.append(f'<span class="tgroup" style="display:inline-flex;gap:{gap}px">{"".join(tiles)}</span>')
    cap = f'<div class="tcap">{caption}</div>' if caption else ""
    return f'<div class="trow" style="display:flex;flex-wrap:{"nowrap" if avail else "wrap"};gap:{group_gap}px;align-items:flex-end">{"".join(parts)}</div>{cap}'
