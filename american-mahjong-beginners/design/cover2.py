import sys, math, random, subprocess, pathlib; sys.path.insert(0, '.')
from tiles import tile_svg
OUT = pathlib.Path('../build/covers'); OUT.mkdir(parents=True, exist_ok=True)
W, H = 672, 864  # 7x9 in at 96 dpi

def rays(cx, cy, n, c1, c2, r=1400):
    out = []
    for i in range(n):
        a0, a1 = 2*math.pi*i/n, 2*math.pi*(i+0.5)/n
        out.append(f'<polygon points="{cx},{cy} {cx+r*math.cos(a0):.0f},{cy+r*math.sin(a0):.0f} {cx+r*math.cos(a1):.0f},{cy+r*math.sin(a1):.0f}" fill="{c2}"/>')
    return f'<rect width="{W}" height="{H}" fill="{c1}"/>' + "".join(out)

def cloud(x, y, s, col, op=1):
    # auspicious cloud (xiangyun) built from curls
    return (f'<g transform="translate({x},{y}) scale({s})" fill="none" stroke="{col}" stroke-width="5" stroke-linecap="round" opacity="{op}">'
            '<path d="M0 40 H120"/>'
            '<path d="M10 40 C-10 40 -10 5 18 5 C40 5 42 30 26 30 C14 30 16 16 24 18"/>'
            '<path d="M45 40 C35 10 75 -10 92 14 C104 32 82 42 74 30 C68 20 80 14 84 22"/>'
            '<path d="M95 40 C110 40 130 32 124 18 C120 8 106 10 108 20"/>'
            '</g>')

def lantern(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<line x1="0" y1="-60" x2="0" y2="-34" stroke="#F6C445" stroke-width="3"/>'
            '<rect x="-16" y="-36" width="32" height="8" rx="2" fill="#F6C445"/>'
            '<ellipse cx="0" cy="0" rx="34" ry="30" fill="#E0262B"/>'
            '<ellipse cx="0" cy="0" rx="20" ry="30" fill="none" stroke="#B5121B" stroke-width="2.5"/>'
            '<ellipse cx="0" cy="0" rx="7" ry="30" fill="none" stroke="#B5121B" stroke-width="2.5"/>'
            '<ellipse cx="-10" cy="-10" rx="8" ry="12" fill="#fff" opacity=".18"/>'
            '<rect x="-16" y="28" width="32" height="8" rx="2" fill="#F6C445"/>'
            '<path d="M-6 36 L-8 70 M0 36 L0 74 M6 36 L8 70" stroke="#F6C445" stroke-width="3"/></g>')

def meander_border(col, inset=14, step=22):
    # Chinese key/fret (huiwen) border along all four sides
    def unit(x, y, rot):
        return (f'<path transform="translate({x},{y}) rotate({rot})" d="M0 0 H16 V16 H4 V6 H11 V11" fill="none" stroke="{col}" stroke-width="2.6" stroke-linecap="square"/>')
    out = [f'<rect x="{inset-6}" y="{inset-6}" width="{W-2*inset+12}" height="{H-2*inset+12}" fill="none" stroke="{col}" stroke-width="2"/>',
           f'<rect x="{inset+24}" y="{inset+24}" width="{W-2*inset-48}" height="{H-2*inset-48}" fill="none" stroke="{col}" stroke-width="2"/>']
    for x in range(inset, W - inset - 10, step):
        out.append(unit(x, inset, 0)); out.append(unit(x + 16, H - inset, 180))
    for y in range(inset + step, H - inset - 10, step):
        out.append(unit(inset, y + 16, 270)); out.append(unit(W - inset, y, 90))
    return "".join(out)

def explosion(cx, cy, codes, back, seed=3, r0=150, r1=330, size=(62, 96), ymin=0, ymax=9999):
    random.seed(seed)
    out = []
    n = len(codes)
    for i, c in enumerate(codes):
        a = -math.pi/2 + 2*math.pi*i/n + random.uniform(-.18, .18)
        r = random.uniform(r0, r1)
        w = random.uniform(*size)
        if math.sin(a) < 0 and cy + r*math.sin(a) < ymin + w*0.7: r = (ymin + w*0.7 - cy) / math.sin(a)
        if math.sin(a) > 0 and cy + r*math.sin(a) > ymax - w*0.7: r = (ymax - w*0.7 - cy) / math.sin(a)
        x, y = cx + r*math.cos(a), cy + r*math.sin(a)
        rot = math.degrees(a) + 90 + random.uniform(-35, 35)
        # speed streaks
        for k in range(3):
            d = 30 + 18*k
            sx, sy = x - (d+20)*math.cos(a), y - (d+20)*math.sin(a)
            ex, ey = x - d*0.4*math.cos(a), y - d*0.4*math.sin(a)
        out.append(f'<div style="position:absolute;left:{x-w/2:.0f}px;top:{y-w*0.7:.0f}px;transform:rotate({rot:.0f}deg);filter:drop-shadow(0 8px 10px rgba(0,0,0,.35))">{tile_svg(c, w, back)}</div>')
    return "".join(out)

def streaks(cx, cy, n, col, r0=110, r1=300, seed=5):
    random.seed(seed); out = []
    for i in range(n):
        a = 2*math.pi*random.random(); ra = random.uniform(r0, r0+60); rb = random.uniform(r1-80, r1)
        out.append(f'<line x1="{cx+ra*math.cos(a):.0f}" y1="{cy+ra*math.sin(a):.0f}" x2="{cx+rb*math.cos(a):.0f}" y2="{cy+rb*math.sin(a):.0f}" stroke="{col}" stroke-width="{random.uniform(2,5):.1f}" stroke-linecap="round" opacity=".8"/>')
    return "".join(out)

def burst(cx, cy, r1, r2, n, col, stroke=None):
    pts = []
    for i in range(2*n):
        r = r1 if i % 2 == 0 else r2
        a = math.pi*i/n - math.pi/2
        pts.append(f"{cx+r*math.cos(a):.0f},{cy+r*math.sin(a):.0f}")
    st = f' stroke="{stroke}" stroke-width="5"' if stroke else ""
    return f'<polygon points="{" ".join(pts)}" fill="{col}"{st}/>'

TITLE_CSS = """
.t1 { font-family:'Inter Display'; font-weight:900; text-transform:uppercase; line-height:.86; letter-spacing:-1px; }
.gold { background:linear-gradient(180deg,#FFF3B0 0%,#F6C445 45%,#D9961A 70%,#FBE08A 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
"""

def page(svg_bg, overlay, extra_css=""):
    return f"""<!doctype html><html><head><meta charset='utf-8'><style>
@page{{size:7in 9in;margin:0}}*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;position:relative;overflow:hidden;font-family:Inter,sans-serif}}
{TITLE_CSS}{extra_css}</style></head><body>
<svg style="position:absolute;inset:0" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{svg_bg}</svg>{overlay}</body></html>"""

ALL = ["RD", "J", "1B", "5D", "GD", "E", "9C", "F", "WD", "3C", "N", "7B", "J", "2D", "S", "8B"]

# ---------- V1: RED SUNBURST EXPLOSION ----------
cx, cy = W/2, 560
bg = (rays(cx, cy, 36, "#B5121B", "#D42A2F") +
      f'<circle cx="{cx}" cy="{cy}" r="230" fill="url(#glow)"/>' +
      '<defs><radialGradient id="glow"><stop offset="0" stop-color="#FFD36B" stop-opacity=".95"/><stop offset=".45" stop-color="#F6A623" stop-opacity=".55"/><stop offset="1" stop-color="#D42A2F" stop-opacity="0"/></radialGradient></defs>' +
      streaks(cx, cy, 40, "#FFE7A0") +
      cloud(28, 330, .9, "#F6C445", .9) + cloud(W-150, 300, .85, "#F6C445", .9) + cloud(40, H-120, .8, "#F6C445", .7) + cloud(W-170, H-110, .9, "#F6C445", .7) +
      lantern(58, 150, .75) + lantern(W-58, 150, .75) + meander_border("#F6C445"))
ov = (explosion(cx, cy, ALL, "#7A0E12", seed=11, r0=140, r1=300, ymin=420, ymax=H-80) +
      f'<div style="position:absolute;left:{cx-75}px;top:{cy-100}px;transform:rotate(-8deg);filter:drop-shadow(0 14px 18px rgba(0,0,0,.45))">{tile_svg("RD", 150, "#7A0E12")}</div>' +
      """<div style="position:absolute;top:74px;left:0;right:0;text-align:center">
        <div style="display:inline-block;background:#F6C445;color:#8C0F14;font-weight:900;font-size:13px;letter-spacing:3px;padding:7px 18px;border-radius:4px">THE STEP-BY-STEP TRAINING METHOD</div>
        <div class="t1 gold" style="font-size:86px;margin-top:14px;filter:drop-shadow(0 5px 0 #6E0A0E) drop-shadow(0 10px 14px rgba(0,0,0,.4))">American<br>Mahjong</div>
        <div style="display:inline-block;margin-top:12px;background:#fff;color:#C2161D;font-family:'Inter Display';font-weight:900;font-size:36px;padding:2px 22px 6px;transform:rotate(-3deg);box-shadow:0 6px 0 #6E0A0E">FOR BEGINNERS</div>
        <br><div style="display:inline-block;color:#FFF3D0;font-weight:800;font-size:16px;margin-top:16px;background:#7A0E12;padding:5px 16px;border-radius:20px;position:relative;z-index:5">Learn It Right. Play It Strong.</div></div>
      <div style="position:absolute;left:0;right:0;bottom:44px;text-align:center;color:#FFE7A0;z-index:5;font-weight:800;font-size:12.5px;letter-spacing:1.5px">16 LESSONS · 190 PRACTICE PROBLEMS · 30-DAY PLAN</div>""")
(OUT/'v1.html').write_text(page(bg, ov))

# ---------- V2: JADE & GOLD IMPERIAL ----------
cx, cy = W/2, 585
bg = (rays(cx, cy, 28, "#0B4A3A", "#0F5C48") +
      '<defs><radialGradient id="g2"><stop offset="0" stop-color="#FFE08A" stop-opacity=".9"/><stop offset=".5" stop-color="#E0B23C" stop-opacity=".35"/><stop offset="1" stop-color="#0F5C48" stop-opacity="0"/></radialGradient></defs>' +
      f'<circle cx="{cx}" cy="{cy}" r="250" fill="url(#g2)"/>' + streaks(cx, cy, 36, "#FFE7A0", seed=8) +
      cloud(30, 360, .8, "#E9C46A", .8) + cloud(W-150, 340, .8, "#E9C46A", .8) +
      f'<circle cx="{cx}" cy="{cy}" r="120" fill="#C8102E"/><circle cx="{cx}" cy="{cy}" r="106" fill="none" stroke="#F6C445" stroke-width="4"/>' +
      meander_border("#E9C46A"))
ov = (explosion(cx, cy, ALL, "#0B4A3A", seed=21, r0=150, r1=320, ymin=330, ymax=H-80) +
      f'<div style="position:absolute;left:{cx-48}px;top:{cy-68}px;font-family:\'WenQuanYi Zen Hei\';font-size:96px;line-height:1;color:#F6C445">麻將</div>'.replace("font-size:96px", "font-size:48px").replace(f"left:{cx-48}px", f"left:{cx-48}px") +
      """<div style="position:absolute;top:70px;left:0;right:0;text-align:center">
        <div style="color:#F6C445;font-weight:900;font-size:13px;letter-spacing:4px">LEARN IT RIGHT · PLAY IT STRONG</div>
        <div class="t1 gold" style="font-size:96px;margin-top:12px;filter:drop-shadow(0 5px 0 #062a21) drop-shadow(0 10px 12px rgba(0,0,0,.45))">American<br>Mahjong</div>
        <div style="display:inline-block;margin-top:14px;background:#C8102E;color:#FFF3D0;font-family:'Inter Display';font-weight:900;font-size:34px;padding:4px 26px 7px;border:3px solid #F6C445;border-radius:6px">FOR BEGINNERS</div></div>
      <div style="position:absolute;left:0;right:0;bottom:46px;text-align:center;color:#F6E3A8;z-index:5;font-weight:800;font-size:12.5px;letter-spacing:1.5px">THE TRAINING METHOD THAT MAKES YOU A STRONG PLAYER</div>""")
(OUT/'v2.html').write_text(page(bg, ov))

# ---------- V3: POP BURST (brand purple + red & gold) ----------
cx, cy = W/2, 330
bg = (rays(W/2, 520, 40, "#FFF4E0", "#FFE3C2") +
      burst(cx, 520, 330, 250, 22, "#E0262B") + burst(cx, 520, 280, 225, 22, "#F6C445") +
      cloud(30, 70, .7, "#E0262B", .5) + cloud(W-130, 90, .7, "#E0262B", .5) +
      lantern(60, 110, .85) + lantern(W-60, 110, .85))
ov = (explosion(W/2, 520, ALL, "#5B3FD1", seed=4, r0=210, r1=320, size=(58, 86), ymin=110, ymax=H-80) +
      """<div style="position:absolute;top:44px;left:0;right:0;text-align:center">
        <div style="display:inline-block;background:#5B3FD1;color:#fff;font-weight:900;font-size:12.5px;letter-spacing:2.5px;padding:7px 16px;border-radius:30px">EASY TO FOLLOW · BUILT TO MAKE YOU STRONG</div></div>
      <div style="position:absolute;left:0;right:0;top:350px;text-align:center">
        <div class="t1" style="font-size:84px;color:#fff;-webkit-text-stroke:3px #8C0F14;text-shadow:0 6px 0 #8C0F14,0 12px 18px rgba(0,0,0,.35)">American<br>Mahjong</div>
        <div style="display:inline-block;margin-top:10px;background:#5B3FD1;color:#fff;font-family:'Inter Display';font-weight:900;font-size:34px;padding:2px 22px 6px;transform:rotate(-3deg);box-shadow:0 6px 0 #2E1F7A">FOR BEGINNERS!</div></div>
      <div style="position:absolute;left:0;right:0;bottom:36px;text-align:center;color:#5B3FD1;font-weight:900;font-size:16px;z-index:5">Learn It Right. Play It Strong.</div>""")
(OUT/'v3.html').write_text(page(bg, ov))

for v in ("v1", "v2", "v3"):
    js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{W},height:{H}}},deviceScaleFactor:2}});
    await p.goto('file://{(OUT/(v+'.html')).resolve()}');await p.waitForTimeout(400);await p.screenshot({{path:'{(OUT/(v+'.png')).resolve()}'}});await b.close();}})();"""
    subprocess.run(["node", "-e", js], check=True)
