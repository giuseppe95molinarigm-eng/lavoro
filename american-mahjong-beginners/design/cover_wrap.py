"""Full print cover (back + spine + front), 6 x 9 in trim, 0.125 in bleed.

Front: the approved design (cover_src/front_user.webp) re-composed for 6 x 9.
All text and the fret border are vector; only the tile illustration and the two
clouds come from the approved image.

    python3 cover_wrap.py [pages]      # pages = interior page count (default: read from the PDF)
"""
import sys, re, base64, io, subprocess, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from PIL import Image, ImageFilter, ImageDraw
from tiles import tile_svg

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = ROOT / "design"
OUT = ROOT / "build" / "cover"
OUT.mkdir(parents=True, exist_ok=True)
SRC = D / "cover_src" / "front_user.webp"

# --- print specs -----------------------------------------------------------
TRIM_W, TRIM_H, BLEED = 6.0, 9.0, 0.125
PPI_PAPER = 0.002252  # IngramSpark standard colour 50# white: inches per page. Check against their template.
DPI = 96              # CSS px per inch

def interior_pages():
    pdf = ROOT / "build" / "American_Mahjong_for_Beginners_interior.pdf"
    out = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout
    return int(re.search(r"Pages:\s+(\d+)", out).group(1))

PAGES = int(sys.argv[1]) if len(sys.argv) > 1 else interior_pages()
PAGES += PAGES % 2                       # printers bill an even count
SPINE = round(PAGES * PPI_PAPER, 4)
TOTAL_W = 2 * BLEED + 2 * TRIM_W + SPINE
TOTAL_H = 2 * BLEED + TRIM_H
X_BACK = BLEED
X_SPINE = BLEED + TRIM_W
X_FRONT = BLEED + TRIM_W + SPINE

RED_DK, GOLD, GOLD_HI, CREAM = "#5E0200", "#E8B21A", "#FFE15A", "#FFF6E2"

# --- raster pieces from the approved front -----------------------------------
def b64png(im):
    buf = io.BytesIO(); im.save(buf, "PNG"); return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()

def piece(box, feather, scale=2, ellipse=False):
    im = Image.open(SRC).convert("RGB").crop(box)
    im = im.resize((im.width * scale, im.height * scale), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2, 60, 2))
    f = feather * scale
    m = Image.new("L", im.size, 0); d = ImageDraw.Draw(m)
    if ellipse:
        d.ellipse([f, f, im.width - f, im.height - f], fill=255)
    else:
        d.rectangle([f, f, im.width - f, im.height - f], fill=255)
    im.putalpha(m.filter(ImageFilter.GaussianBlur(f / 2)))
    return b64png(im)

TILES_IMG = piece((78, 578, 1028, 1140), feather=22)
CLOUD_L = piece((66, 466, 250, 574), feather=8, ellipse=True)
CLOUD_R = piece((860, 466, 1044, 574), feather=8, ellipse=True)

# --- vector helpers (px at 96 dpi, origin = panel's trim corner) -------------
def fret_border(w, h, inset=21, step=22, col=GOLD):
    """Chinese fret (huiwen) band, inset from the trim edge, between two rules."""
    def unit(x, y, rot):
        return (f'<path transform="translate({x:.1f},{y:.1f}) rotate({rot})" d="M0 0 H16 V16 H4 V6 H11 V11" '
                f'fill="none" stroke="{col}" stroke-width="2.6" stroke-linecap="square"/>')
    o = [f'<rect x="{inset-6}" y="{inset-6}" width="{w-2*inset+12}" height="{h-2*inset+12}" fill="none" stroke="{col}" stroke-width="2.2"/>',
         f'<rect x="{inset+22}" y="{inset+22}" width="{w-2*inset-44}" height="{h-2*inset-44}" fill="none" stroke="{col}" stroke-width="2.2"/>']
    nx = int((w - 2 * inset - 16) // step); sx = (w - 2 * inset - 16) / nx
    ny = int((h - 2 * inset - 16) // step); sy = (h - 2 * inset - 16) / ny
    for i in range(nx + 1):
        x = inset + i * sx
        o.append(unit(x, inset, 0)); o.append(unit(x + 16, h - inset, 180))
    for i in range(1, ny):
        y = inset + i * sy
        o.append(unit(inset, y + 16, 270)); o.append(unit(w - inset, y, 90))
    return "".join(o)

def rays(cx, cy, n=48, r=900, col="#FFB347", op=0.10):
    import math
    o = []
    for i in range(n):
        a0 = 2 * math.pi * i / n; a1 = a0 + math.pi / n * 0.7
        o.append(f'<path d="M{cx},{cy} L{cx + r*math.cos(a0):.0f},{cy + r*math.sin(a0):.0f} '
                 f'L{cx + r*math.cos(a1):.0f},{cy + r*math.sin(a1):.0f}Z" fill="{col}" opacity="{op}"/>')
    return "".join(o)

W6, H9 = TRIM_W * DPI, TRIM_H * DPI   # 576 x 864 px

def gold_title(lines, size, y0, lh, width):
    t = []
    for i, s in enumerate(lines):
        y = y0 + i * lh
        common = f'x="{W6/2}" y="{y}" text-anchor="middle" font-family="Alfa Slab One" font-size="{size}" textLength="{width}" lengthAdjust="spacingAndGlyphs"'
        t.append(f'<text {common} fill="#3A0000" transform="translate(0,5)">{s}</text>')
        t.append(f'<text {common} fill="none" stroke="#7A0A00" stroke-width="7" stroke-linejoin="round">{s}</text>')
        t.append(f'<text {common} fill="url(#gold)" stroke="#8A3A00" stroke-width="1.2">{s}</text>')
    return "".join(t)

DEFS = (f'<defs><linearGradient id="gold" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="#FFF3A0"/><stop offset=".45" stop-color="{GOLD_HI}"/>'
        f'<stop offset="1" stop-color="#F2A900"/></linearGradient>'
        f'<radialGradient id="glow" cx="50%" cy="55%" r="60%"><stop offset="0" stop-color="#D2560E"/>'
        f'<stop offset=".35" stop-color="#9A1806"/><stop offset="1" stop-color="{RED_DK}"/></radialGradient>'
        f'<radialGradient id="soft" cx="50%" cy="40%" r="75%"><stop offset="0" stop-color="#8E0E06"/>'
        f'<stop offset="1" stop-color="{RED_DK}"/></radialGradient></defs>')

# --- FRONT -------------------------------------------------------------------
def front():
    tile_w = W6 - 2 * 43            # inner width of the fret band
    tile_h = tile_w * (1140 - 578) / (1028 - 78)
    ty = 318
    svg = (f'<svg viewBox="0 {-BLEED*DPI} {W6+BLEED*DPI} {H9+2*BLEED*DPI}" '
           f'style="width:{TRIM_W+BLEED}in;height:{TOTAL_H}in">{DEFS}'
           f'<rect x="-20" y="-20" width="{W6+40}" height="{H9+40}" fill="{RED_DK}"/>'
           f'<rect x="-20" y="-20" width="{W6+40}" height="{H9+40}" fill="url(#soft)"/>'
           f'<ellipse cx="{W6/2}" cy="{ty+tile_h*0.52}" rx="300" ry="260" fill="url(#glow)" opacity=".9"/>'
           f'{rays(W6/2, ty + tile_h*0.5)}'
           f'<image href="{TILES_IMG}" x="43" y="{ty}" width="{tile_w}" height="{tile_h}"/>'
           f'<text x="{W6/2}" y="78" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="15" letter-spacing="2.2" fill="#fff">THE STEP-BY-STEP TRAINING METHOD</text>'
           f'{gold_title(["AMERICAN", "MAHJONG"], 74, 158, 80, 452)}'
           f'<image href="{CLOUD_L}" x="40" y="252" width="92" height="54"/>'
           f'<image href="{CLOUD_R}" x="{W6-132}" y="252" width="92" height="54"/>'
           f'<rect x="138" y="252" width="300" height="54" rx="14" fill="{CREAM}" stroke="{GOLD}" stroke-width="5"/>'
           f'<text x="{W6/2}" y="291" text-anchor="middle" font-family="Montserrat" font-style="italic" font-weight="800" font-size="30" fill="#B3121B" textLength="262" lengthAdjust="spacingAndGlyphs">FOR BEGINNERS</text>'
           f'<text x="{W6/2}" y="{ty+tile_h+40}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="25" fill="#fff">Learn It Right. Play It Strong.</text>'
           f'<text x="{W6/2}" y="{ty+tile_h+72}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="12.5" letter-spacing=".8" fill="#fff">'
           f'16 <tspan fill="{GOLD_HI}">LESSONS</tspan>  •  190 <tspan fill="{GOLD_HI}">PRACTICE PROBLEMS</tspan>  •  30-<tspan fill="{GOLD_HI}">DAY PLAN</tspan></text>'
           f'<line x1="70" y1="{ty+tile_h+112}" x2="150" y2="{ty+tile_h+112}" stroke="{GOLD}" stroke-width="2"/>'
           f'<line x1="{W6-150}" y1="{ty+tile_h+112}" x2="{W6-70}" y2="{ty+tile_h+112}" stroke="{GOLD}" stroke-width="2"/>'
           f'<text x="{W6/2}" y="{ty+tile_h+120}" text-anchor="middle" font-family="Libre Baskerville" font-size="25" fill="#fff">Claire V. Hollis</text>'
           f'{fret_border(W6, H9)}</svg>')
    return svg

# --- BACK --------------------------------------------------------------------
BULLETS = [
    ("The rules, made simple.", "Tiles, the Charleston, Jokers, calling, and winning, with a clear picture for every step."),
    ("15 Strong Player Habits.", "What experienced players do without thinking, taught from your very first game."),
    ("190 practice problems,", "with full answers, so you know you've really got it."),
    ("The Mahj Ladder.", "Five levels from Newcomer to Shark, with a checkpoint at every step."),
    ("A 30-day training plan,", "a Final Exam, and your own Strong Player certificate."),
    ("An original Practice Card", "to train on before you pick up this year's official card."),
]

def back():
    tiles = "".join(tile_svg(c, 34, "#1F6B43") for c in ["RD", "GD", "WD", "J", "E", "S", "W", "N"])
    bl = "".join(f'<li><b>{a}</b> {b}</li>' for a, b in BULLETS)
    return f'''
<div class="pan back" style="left:0;width:{TRIM_W+BLEED}in">
  <svg class="bg" viewBox="{-BLEED*DPI} {-BLEED*DPI} {W6+BLEED*DPI} {H9+2*BLEED*DPI}">{DEFS}
    <rect x="-20" y="-20" width="{W6+40}" height="{H9+40}" fill="{RED_DK}"/>
    <rect x="-20" y="-20" width="{W6+40}" height="{H9+40}" fill="url(#soft)"/>
    {fret_border(W6, H9)}</svg>
  <div class="bk" style="left:{BLEED+0.62}in;top:{BLEED+0.66}in;width:{TRIM_W-1.24}in">
    <div class="hl">From Your First Tile<br>to Winning Hands</div>
    <p class="lead">American Mahjong is the game everyone wants to learn. This is the book that teaches it <b>the right way</b>: one clear lesson at a time, with pictures, practice, and the habits of strong players built in from page one.</p>
    <div class="card"><ul>{bl}</ul></div>
    <div class="trow">{tiles}</div>
    <p class="bio"><b>Claire V. Hollis</b> teaches American Mahjong with one simple idea: beginners improve fastest when they learn the rules and the habits of strong players together.</p>
  </div>
  <div class="foot" style="left:{BLEED+0.62}in;bottom:{BLEED+0.62}in">GAMES &amp; ACTIVITIES / Board<br>
    <span>Not affiliated with or endorsed by the National Mah Jongg League, Inc.</span></div>
  <div class="barcode" style="right:{0.62}in;bottom:{BLEED+0.6}in">ISBN barcode</div>
</div>'''

# --- SPINE -------------------------------------------------------------------
def spine():
    return f'''
<div class="pan spine" style="left:{X_SPINE}in;width:{SPINE}in">
  <div class="sp-in" style="width:{TRIM_H - 0.9}in;height:{SPINE}in;left:{SPINE/2}in;top:{BLEED + TRIM_H/2}in">
    <span><span class="st">AMERICAN MAHJONG</span><span class="ss">FOR BEGINNERS</span></span><span class="sa">CLAIRE V. HOLLIS</span>
  </div>
</div>'''

def page_html(guides=False):
    fonts = D / "fonts"
    ff = lambda fam, f, w=400, st="normal": f"@font-face{{font-family:'{fam}';font-weight:{w};font-style:{st};src:url(file://{fonts}/{f})}}"
    css = "".join([ff("Alfa Slab One", "alfa-slab-one-latin-400-normal.woff2"),
                   ff("Montserrat", "montserrat-latin-600-normal.woff2", 600), ff("Montserrat", "montserrat-latin-700-normal.woff2", 700),
                   ff("Montserrat", "montserrat-latin-800-normal.woff2", 800), ff("Montserrat", "montserrat-latin-900-normal.woff2", 900),
                   ff("Montserrat", "montserrat-latin-800-italic.woff2", 800, "italic"),
                   ff("Libre Baskerville", "libre-baskerville-latin-400-normal.woff2"),
                   ff("Libre Baskerville", "libre-baskerville-latin-700-normal.woff2", 700)])
    css += f"""
@page {{ size: {TOTAL_W}in {TOTAL_H}in; margin: 0; }}
html, body {{ margin: 0; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
.wrap {{ position: relative; width: {TOTAL_W}in; height: {TOTAL_H}in; overflow: hidden; background: {RED_DK}; }}
.pan {{ position: absolute; top: 0; height: {TOTAL_H}in; }}
.pan.front {{ left: {X_FRONT}in; }}
.bg {{ position: absolute; inset: 0; width: 100%; height: 100%; }}
.bk {{ position: absolute; color: #fff; font-family: Montserrat; }}
.hl {{ font-family: 'Alfa Slab One'; font-size: 27pt; line-height: 1.08; color: {GOLD_HI}; text-shadow: 0 3px 0 #3A0000; text-align: center; }}
.lead {{ font-weight: 600; font-size: 10.4pt; line-height: 1.5; text-align: center; margin: 12pt 4pt 12pt; }}
.lead b {{ color: {GOLD_HI}; }}
.card {{ background: {CREAM}; border: 3px solid {GOLD}; border-radius: 14px; padding: 10pt 14pt 4pt; color: #2B1B16; }}
.card ul {{ list-style: none; margin: 0; padding: 0; }}
.card li {{ position: relative; padding-left: 18pt; font-size: 9.4pt; line-height: 1.38; margin-bottom: 6pt; font-weight: 600; }}
.card li b {{ color: #B3121B; font-weight: 800; }}
.card li::before {{ content: "✓"; position: absolute; left: 0; top: 1pt; width: 12pt; height: 12pt; border-radius: 50%;
  background: #B3121B; color: #fff; font-size: 7.5pt; line-height: 12pt; text-align: center; font-weight: 900; }}
.trow {{ display: flex; justify-content: center; gap: 4px; margin: 14pt 0 10pt; }}
.bio {{ font-size: 8.8pt; line-height: 1.45; font-weight: 600; text-align: center; margin: 0 8pt; opacity: .95; }}
.bio b {{ color: {GOLD_HI}; }}
.foot {{ position: absolute; color: #fff; font-family: Montserrat; font-weight: 800; font-size: 7.5pt; letter-spacing: .5px; width: 2.6in; line-height: 1.5; }}
.foot span {{ font-weight: 600; font-size: 6.2pt; opacity: .85; letter-spacing: 0; }}
.barcode {{ position: absolute; width: 2in; height: 1.2in; background: #fff; color: #bbb; font: 600 7pt Montserrat;
  display: flex; align-items: center; justify-content: center; }}
.spine {{ background: linear-gradient(90deg, #4A0100, #7E0A04 50%, #4A0100); }}
.sp-in {{ position: absolute; transform: translate(-50%, -50%) rotate(90deg); transform-origin: 50% 50%;
  display: flex; align-items: center; justify-content: space-between; white-space: nowrap; }}
.sp-in .st {{ font-family: 'Alfa Slab One'; font-size: 13pt; color: {GOLD_HI}; letter-spacing: .5px; }}
.sp-in .ss {{ font-family: Montserrat; font-weight: 800; font-style: italic; font-size: 9.5pt; color: #fff; margin-left: 9pt; }}
.sp-in .sa {{ font-family: Montserrat; font-weight: 800; font-size: 8pt; color: #fff; letter-spacing: 1.2px; }}
.guide {{ position: absolute; border: 1px dashed #00E5FF; pointer-events: none; }}
"""
    g = ""
    if guides:  # trim (cyan) and spine folds, for the preview only
        g = (f'<div class="guide" style="left:{BLEED}in;top:{BLEED}in;width:{2*TRIM_W+SPINE}in;height:{TRIM_H}in"></div>'
             f'<div class="guide" style="left:{X_SPINE}in;top:0;width:{SPINE}in;height:{TOTAL_H}in;border-top:0;border-bottom:0"></div>')
    return (f"<!doctype html><html><head><meta charset='utf-8'><style>{css}</style></head><body><div class='wrap'>"
            f"{back()}{spine()}<div class='pan front' style='width:{TRIM_W+BLEED}in'>{front()}</div>{g}</div></body></html>")

def render(html_name, pdf=None, png=None, width_px=None):
    hp = OUT / html_name
    js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();
    const p=await b.newPage({{viewport:{{width:{round(TOTAL_W*96)},height:{round(TOTAL_H*96)}}},deviceScaleFactor:{2 if png else 1}}});
    await p.goto('file://{hp}');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
    {f"await p.pdf({{path:'{pdf}',width:'{TOTAL_W}in',height:'{TOTAL_H}in',printBackground:true}});" if pdf else ""}
    {f"await p.screenshot({{path:'{png}'}});" if png else ""}
    await b.close();}})();"""
    subprocess.run(["node", "-e", js], check=True)

if __name__ == "__main__":
    (OUT / "cover_wrap.html").write_text(page_html())
    (OUT / "cover_wrap_guides.html").write_text(page_html(guides=True))
    render("cover_wrap.html", pdf=OUT / "American_Mahjong_for_Beginners_cover_6x9.pdf")
    render("cover_wrap_guides.html", png=OUT / "cover_wrap_preview.png")
    # Chromium rounds the sheet size; set the exact size the printer expects
    from pypdf import PdfReader, PdfWriter
    from pypdf.generic import RectangleObject
    pdf = OUT / "American_Mahjong_for_Beginners_cover_6x9.pdf"
    w = PdfWriter(clone_from=str(pdf))
    for pg in w.pages:
        top = float(pg.mediabox.top)
        box = RectangleObject([0, top - TOTAL_H * 72, TOTAL_W * 72, top])
        pg.mediabox = box; pg.cropbox = box; pg.trimbox = box; pg.bleedbox = box
    w.add_metadata({"/Title": "American Mahjong for Beginners! - cover", "/Author": "Claire V. Hollis"})
    w.write(str(pdf))
    js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();
    const p=await b.newPage({{viewport:{{width:{round(TOTAL_W*96)},height:{round(TOTAL_H*96)}}},deviceScaleFactor:4}});
    await p.goto('file://{OUT}/cover_wrap.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
    await p.screenshot({{path:'{OUT}/front_only.png',clip:{{x:{X_FRONT*96},y:{BLEED*96},width:{TRIM_W*96},height:{TRIM_H*96}}}}});
    await b.close();}})();"""
    subprocess.run(["node", "-e", js], check=True)
    print(f"pages {PAGES}, spine {SPINE} in, sheet {TOTAL_W:.4f} x {TOTAL_H} in")
