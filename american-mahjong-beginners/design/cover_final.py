"""Final front cover (V1 Red Imperial, bigger). Two outputs:
 - cover_front.png/.pdf : print-look version (gold gradient title, shadows)
 - cover_front_canva.pdf: Canva-friendly version (solid colors, live text, no CSS filters)"""
import sys, subprocess, pathlib; sys.path.insert(0, '.')
from tiles import tile_svg
from cover2 import rays, cloud, lantern, meander_border, explosion, streaks, W, H
OUT = pathlib.Path('../build'); OUT.mkdir(exist_ok=True)
ALL = ["RD", "J", "1B", "5D", "GD", "E", "9C", "F", "WD", "3C", "N", "7B", "J", "2D", "S", "8B", "6C", "W"]

def build(canva=False):
    cx, cy = W/2, 600
    glow = ('<defs><radialGradient id="glow"><stop offset="0" stop-color="#FFD36B" stop-opacity=".95"/><stop offset=".45" stop-color="#F6A623" stop-opacity=".55"/>'
            '<stop offset="1" stop-color="#D42A2F" stop-opacity="0"/></radialGradient></defs>'
            f'<circle cx="{cx}" cy="{cy}" r="290" fill="url(#glow)"/>')
    bg = (rays(cx, cy, 40, "#B5121B", "#D42A2F") + glow + streaks(cx, cy, 46, "#FFE7A0", r0=130, r1=340) +
          cloud(30, 352, .75, "#F6C445", .9) + cloud(W-130, 352, .75, "#F6C445", .9) +
          meander_border("#F6C445"))
    tiles = explosion(cx, cy, ALL, "#7A0E12", seed=11, r0=150, r1=330, size=(78, 112), ymin=440, ymax=H-62)
    big = f'<div style="position:absolute;left:{cx-100}px;top:{cy-130}px;transform:rotate(-8deg)">{tile_svg("RD", 200, "#7A0E12")}</div>'
    if canva:
        tiles = tiles.replace("filter:drop-shadow(0 8px 10px rgba(0,0,0,.35))", "")
        title = ('<div style="font-family:\'Inter Display\';font-weight:900;font-size:112px;line-height:.86;letter-spacing:-2px;color:#F6C445">AMERICAN<br>MAHJONG</div>')
        sh = ""
    else:
        title = ('<div style="font-family:\'Inter Display\';font-weight:900;font-size:112px;line-height:.86;letter-spacing:-2px;'
                 'background:linear-gradient(180deg,#FFF3B0 0%,#F6C445 45%,#D9961A 72%,#FBE08A 100%);-webkit-background-clip:text;background-clip:text;color:transparent;'
                 'filter:drop-shadow(0 6px 0 #6E0A0E) drop-shadow(0 12px 16px rgba(0,0,0,.45))">AMERICAN<br>MAHJONG</div>')
        big = big.replace('transform:rotate(-8deg)', 'transform:rotate(-8deg);filter:drop-shadow(0 16px 20px rgba(0,0,0,.5))')
        sh = "box-shadow:0 7px 0 #6E0A0E;"
    ov = (tiles + big +
          f"""<div style="position:absolute;top:58px;left:0;right:0;text-align:center">
            <div style="display:inline-block;background:#F6C445;color:#8C0F14;font-weight:900;font-size:14px;letter-spacing:3px;padding:7px 18px;border-radius:4px">THE STEP-BY-STEP TRAINING METHOD</div>
            <div style="margin-top:12px">{title}</div>
            <div style="display:inline-block;margin-top:14px;background:#fff;color:#C2161D;font-family:'Inter Display';font-weight:900;font-size:50px;line-height:1.1;padding:2px 26px 6px;transform:rotate(-3deg);{sh}">FOR BEGINNERS</div><br>
            <div style="display:inline-block;color:#FFF3D0;font-weight:800;font-size:18px;margin-top:14px;background:#7A0E12;padding:6px 18px;border-radius:22px;position:relative;z-index:5">Learn It Right. Play It Strong.</div></div>
          <div style="position:absolute;left:0;right:0;bottom:46px;text-align:center;z-index:5"><span style="background:#7A0E12;color:#FFE7A0;font-weight:900;font-size:13px;letter-spacing:1.5px;padding:6px 14px;border-radius:4px">16 LESSONS · 190 PRACTICE PROBLEMS · 30-DAY PLAN</span></div>""")
    return f"""<!doctype html><html><head><meta charset='utf-8'><style>@page{{size:7in 9in;margin:0}}*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;position:relative;overflow:hidden;font-family:Inter,sans-serif}}</style></head><body>
<svg style="position:absolute;inset:0" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{bg}</svg>{ov}</body></html>"""

def render(html, name, png=True):
    f = (OUT / f"{name}.html"); f.write_text(html)
    js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{W},height:{H}}},deviceScaleFactor:3}});
    await p.goto('file://{f.resolve()}');await p.waitForTimeout(400);
    {"await p.screenshot({path:'"+str((OUT/(name+'.png')).resolve())+"'});" if png else ""}
    await p.pdf({{path:'{(OUT/(name+'.pdf')).resolve()}',preferCSSPageSize:true,printBackground:true}});await b.close();}})();"""
    subprocess.run(["node", "-e", js], check=True)

if __name__ == "__main__":
    render(build(False), "cover_front")
    render(build(True), "cover_front_canva")
