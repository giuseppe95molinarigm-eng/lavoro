"""SVG diagrams for the book (theme C: Bright & Playful)."""
from tiles import tile_svg

P, A, INK, MUTE = "#B3121B", "#D4920B", "#000000", "#9A8A7E"
FONT = "Inter, sans-serif"

def _seat_positions(cx, cy, d):
    # You (bottom), Right, Across (top), Left
    return {"bottom": (cx, cy + d), "right": (cx + d, cy), "top": (cx, cy - d), "left": (cx - d, cy)}

def _rack(x, y, horizontal, color="#F7E1DA", w=120, h=16):
    if horizontal:
        return f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="6" fill="{color}" stroke="{P}" stroke-width="1.5"/>'
    return f'<rect x="{x-h/2}" y="{y-w/2}" width="{h}" height="{w}" rx="6" fill="{color}" stroke="{P}" stroke-width="1.5"/>'

def _arrowdefs(id_, color):
    return (f'<defs><marker id="{id_}" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">'
            f'<path d="M0 0 L10 5 L0 10 z" fill="{color}"/></marker></defs>')

def seating():
    W, H = 460, 380
    cx, cy = 230, 185
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" xmlns="http://www.w3.org/2000/svg">', _arrowdefs("arr", A)]
    s.append(f'<rect x="{cx-95}" y="{cy-95}" width="190" height="190" rx="22" fill="#E3F0E6"/>')
    pos = _seat_positions(cx, cy, 120)
    names = {"bottom": ("EAST", "the dealer · you"), "right": ("SOUTH", "East's right"), "top": ("WEST", "across from East"), "left": ("NORTH", "East's left")}
    for k, (x, y) in pos.items():
        s.append(_rack(x, y, k in ("top", "bottom")))
        tx = {"bottom": x, "top": x, "right": x + 22, "left": x - 22}[k]
        ty = {"bottom": y + 32, "top": y - 34, "right": y - 6, "left": y - 6}[k]
        anc = {"bottom": "middle", "top": "middle", "right": "start", "left": "end"}[k]
        s.append(f'<text x="{tx}" y="{ty}" text-anchor="{anc}" font-family="{FONT}" font-weight="900" font-size="15" fill="{P}">{names[k][0]}</text>')
        s.append(f'<text x="{tx}" y="{ty+15}" text-anchor="{anc}" font-family="{FONT}" font-size="10" fill="{MUTE}">{names[k][1]}</text>')
    # counter-clockwise turn arrows (bottom -> right -> top -> left)
    r = 62
    s.append(f'<path d="M{cx+12} {cy+r} A {r} {r} 0 0 0 {cx+r} {cy+12}" fill="none" stroke="{A}" stroke-width="4" marker-end="url(#arr)"/>')
    s.append(f'<path d="M{cx+r} {cy-12} A {r} {r} 0 0 0 {cx+12} {cy-r}" fill="none" stroke="{A}" stroke-width="4" marker-end="url(#arr)"/>')
    s.append(f'<path d="M{cx-12} {cy-r} A {r} {r} 0 0 0 {cx-r} {cy-12}" fill="none" stroke="{A}" stroke-width="4" marker-end="url(#arr)"/>')
    s.append(f'<path d="M{cx-r} {cy+12} A {r} {r} 0 0 0 {cx-12} {cy+r}" fill="none" stroke="{A}" stroke-width="4" marker-end="url(#arr)"/>')
    s.append(f'<text x="{cx}" y="{cy-4}" text-anchor="middle" font-family="{FONT}" font-weight="800" font-size="12" fill="{INK}">Turns go</text>')
    s.append(f'<text x="{cx}" y="{cy+12}" text-anchor="middle" font-family="{FONT}" font-weight="800" font-size="12" fill="{INK}">to the RIGHT</text>')
    s.append('</svg>')
    return "".join(s)

def wall():
    W, H = 460, 300
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" xmlns="http://www.w3.org/2000/svg">']
    tw, th = 11, 13
    side = 19 * tw
    x0, y0 = 40, 40
    s.append(f'<rect x="{x0-24}" y="{y0-24}" width="{side+48}" height="{side+48}" rx="20" fill="#E3F0E6"/>')
    def strip(x, y, horiz, step):
        out = []
        for i in range(19):
            if horiz:
                out.append(f'<rect x="{x+i*step}" y="{y+3}" width="{step-1.2}" height="{th}" rx="2" fill="{P}"/><rect x="{x+i*step}" y="{y}" width="{step-1.2}" height="{th}" rx="2" fill="#fff" stroke="{P}" stroke-width=".8"/>')
            else:
                out.append(f'<rect x="{x+3}" y="{y+i*step}" width="{th}" height="{step-1.2}" rx="2" fill="{P}"/><rect x="{x}" y="{y+i*step}" width="{th}" height="{step-1.2}" rx="2" fill="#fff" stroke="{P}" stroke-width=".8"/>')
        return "".join(out)
    vstep = (side - 2 * (th + 6)) / 19
    s.append(strip(x0, y0, True, tw))                              # West (top)
    s.append(strip(x0, y0 + side - th, True, tw))                  # East (bottom)
    s.append(strip(x0, y0 + th + 6, False, vstep))                 # North (left)
    s.append(strip(x0 + side - th, y0 + th + 6, False, vstep))     # South (right)
    bx = x0 + side - 7 * tw
    s.append(f'<line x1="{bx-0.6}" y1="{y0+side-th-12}" x2="{bx-0.6}" y2="{y0+side+18}" stroke="{A}" stroke-width="3" stroke-dasharray="3 2"/>')
    cx0, cy0 = x0 + side / 2, y0 + side / 2
    s.append(f'<text x="{cx0}" y="{cy0-6}" text-anchor="middle" font-family="{FONT}" font-weight="900" font-size="15" fill="{P}">4 walls</text>')
    s.append(f'<text x="{cx0}" y="{cy0+10}" text-anchor="middle" font-family="{FONT}" font-size="10.5" fill="{INK}">19 long, 2 high</text>')
    s.append(f'<text x="{cx0}" y="{cy0+24}" text-anchor="middle" font-family="{FONT}" font-size="10.5" fill="{INK}">19 × 2 × 4 = 152</text>')
    lx = x0 + side + 40
    for i, (lab, txt) in enumerate([("WEST", "top wall"), ("NORTH", "left wall"), ("SOUTH", "right wall"), ("EAST", "bottom wall, the dealer")]):
        s.append(f'<text x="{lx}" y="{56+i*30}" font-family="{FONT}" font-weight="900" font-size="13" fill="{P}">{lab}</text>')
        s.append(f'<text x="{lx}" y="{70+i*30}" font-family="{FONT}" font-size="10" fill="{MUTE}">{txt}</text>')
    s.append(f'<line x1="{lx}" y1="196" x2="{lx+22}" y2="196" stroke="{A}" stroke-width="3" stroke-dasharray="3 2"/>')
    s.append(f'<text x="{lx+28}" y="200" font-family="{FONT}" font-weight="900" font-size="12" fill="{A}">the break</text>')
    for j, line in enumerate(["East counts the dice total", "in stacks, starting from", "the right end of East\u2019s wall"]):
        s.append(f'<text x="{lx}" y="{218+j*14}" font-family="{FONT}" font-size="10" fill="{INK}">{line}</text>')
    s.append('</svg>')
    return "".join(s)

def _mini_pass(direction, label, num, blind=False):
    W, H = 150, 186
    cx, cy = 75, 82
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" xmlns="http://www.w3.org/2000/svg">', _arrowdefs(f"m{label}{num}", A)]
    s.append(f'<rect x="{cx-38}" y="{cy-38}" width="76" height="76" rx="12" fill="#E3F0E6"/>')
    pos = _seat_positions(cx, cy, 56)
    for k, (x, y) in pos.items():
        col = "#FBE3B8" if k == direction else ("#B3121B" if k == "bottom" else "#F7E1DA")
        s.append(_rack(x, y, k in ("top", "bottom"), col, 52, 10))
    s.append(f'<text x="{cx}" y="{cy+80}" text-anchor="middle" font-family="{FONT}" font-size="8.5" font-weight="700" fill="{P}">YOU</text>')
    end = {"right": (cx + 44, cy + 6), "top": (cx, cy - 44), "left": (cx - 44, cy + 6)}[direction]
    s.append(f'<path d="M{cx} {cy+44} Q {cx + (30 if direction=="right" else -30 if direction=="left" else 0)} {cy+10} {end[0]} {end[1]}" fill="none" stroke="{A}" stroke-width="4" marker-end="url(#m{label}{num})"/>')
    s.append(f'<circle cx="18" cy="18" r="13" fill="{P}"/><text x="18" y="23" text-anchor="middle" font-family="{FONT}" font-weight="900" font-size="13" fill="#fff">{num}</text>')
    s.append(f'<text x="{cx}" y="16" text-anchor="middle" font-family="{FONT}" font-weight="900" font-size="12" fill="{INK}">{label}</text>')
    if blind:
        s.append(f'<text x="{cx}" y="{H-3}" text-anchor="middle" font-family="{FONT}" font-size="9" font-weight="800" fill="{A}">blind pass allowed</text>')
    s.append('</svg>')
    return "".join(s)

def charleston(which):
    seq = [("right", "RIGHT", 1, False), ("top", "ACROSS", 2, False), ("left", "LEFT", 3, True)] if which == 1 else \
          [("left", "LEFT", 4, False), ("top", "ACROSS", 5, False), ("right", "RIGHT", 6, True)]
    cells = "".join(f'<div style="flex:1">{_mini_pass(*x)}</div>' for x in seq)
    return f'<div style="display:flex;gap:8px">{cells}</div>'

def ladder(active=0):
    names = ["Newcomer", "Player", "Contender", "Strong Player", "Shark"]
    W, H = 420, 120
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" xmlns="http://www.w3.org/2000/svg">']
    for i, n in enumerate(names):
        x = 10 + i * 82
        h = 26 + i * 16
        y = H - 22 - h
        on = active and i < active
        fill = P if on or not active else "#F7E1DA"
        if not active:
            fill = ["#DDB3A6", "#D98C80", "#C9302C", "#A8141B", P][i]
        s.append(f'<rect x="{x}" y="{y}" width="74" height="{h}" rx="10" fill="{fill}"/>')
        s.append(f'<text x="{x+37}" y="{y+18}" text-anchor="middle" font-family="{FONT}" font-weight="900" font-size="14" fill="#fff">{i+1}</text>')
        s.append(f'<text x="{x+37}" y="{H-6}" text-anchor="middle" font-family="{FONT}" font-weight="700" font-size="10" fill="{INK}">{n}</text>')
    s.append('</svg>')
    return "".join(s)

def joker_swap():
    t = lambda c, w=40: tile_svg(c, w, P)
    return (f'<div class="fig-swap"><div class="swap-col"><div class="swap-lab">Sam\'s exposure on the table</div>'
            f'<div class="tiles-inline">{t("5D")}{t("5D")}{t("J",40).replace("<svg", "<svg style=\'outline:3px solid #D4920B;border-radius:6px\'")}</div></div>'
            f'<div class="swap-arrow"><svg width="44" height="30" viewBox="0 0 44 30"><path d="M4 9H36M28 2L37 9L28 16M40 21H8M16 14L7 21L16 28" fill="none" stroke="#D4920B" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/></svg></div>'
            f'<div class="swap-col"><div class="swap-lab">Your real tile</div><div class="tiles-inline">{t("5D")}</div></div></div>'
            f'<div class="tcap">On your turn, put your 5 Dot on Sam\'s exposure and take the Joker into your rack.</div>')

FIGS = {"seating": seating, "wall": wall, "charleston1": lambda: charleston(1), "charleston2": lambda: charleston(2),
        "ladder": ladder, "jokerswap": joker_swap}
