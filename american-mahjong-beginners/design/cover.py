import sys, subprocess, pathlib; sys.path.insert(0, '.')
from tiles import tile_svg
P, A = "#5B3FD1", "#FF8A5B"
blobs = ''.join(f'<div style="position:absolute;width:{s}in;height:{s}in;border-radius:50%;background:{c};left:{x}in;top:{y}in"></div>'
                for s, c, x, y in [(3.6, "#D9F2E6", -1.2, -1.0), (2.9, "#FFE1D3", 4.7, 1.3), (4.2, "#E7E0FF", 3.6, 5.9), (2.4, "#FFF3C4", -0.8, 5.9)])
tiles = ''.join(f'<div style="position:absolute;left:{x}in;top:{y}in;transform:rotate({r}deg)">{tile_svg(c, 92, P)}</div>'
                for c, x, y, r in [("F", 0.55, 5.05, -14), ("J", 1.75, 5.35, 7), ("6B", 2.95, 5.05, -5), ("3C", 4.1, 5.4, 11), ("E", 5.3, 4.95, -9)])
checks = ''.join(f'<div style="display:flex;align-items:center;gap:8px;margin:5px 0"><span style="width:19px;height:19px;border-radius:50%;background:{P};color:#fff;display:inline-flex;align-items:center;justify-content:center;font-size:11px;font-weight:900">✓</span>{t}</div>'
                 for t in ["Step-by-step lessons with pictures", "Strong Player habits from page one", "Exclusive Practice Card + 30-day plan"])
html = f"""<!doctype html><html><head><meta charset='utf-8'><style>
@page {{ size: 7in 9in; margin: 0 }} * {{ margin:0; padding:0; box-sizing:border-box }}
body {{ width:7in; height:9in; position:relative; overflow:hidden; background:#fff; font-family:Inter, sans-serif; color:#2A2340 }}
</style></head><body>{blobs}
<div style="position:relative;padding:0.62in 0.6in 0">
  <div style="display:inline-block;background:{A};color:#fff;font-weight:900;font-size:11px;padding:7px 14px;border-radius:20px;letter-spacing:1.4px">EASY TO FOLLOW · BUILT TO MAKE YOU STRONG</div>
  <div style="font-family:'Inter Display';font-weight:900;font-size:74px;line-height:.9;color:{P};margin-top:22px;letter-spacing:-1px">American<br>Mahjong</div>
  <div style="font-family:'Inter Display';font-weight:900;font-size:44px;color:{A};margin-top:6px">for Beginners!</div>
  <div style="font-size:17px;font-weight:800;margin-top:14px">Learn It Right. Play It Strong.</div>
  <div style="font-size:12.5px;font-weight:500;margin-top:5px;max-width:4.3in;line-height:1.4">The step-by-step training method that takes you from your first tile to winning hands</div>
  <div style="font-size:12.5px;font-weight:700;margin-top:16px">{checks}</div>
</div>
{tiles}
<div style="position:absolute;right:0.45in;bottom:0.5in;width:1.55in;height:1.55in;border-radius:50%;background:{P};color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;transform:rotate(-8deg);text-align:center;font-weight:900;font-size:38px;line-height:1">190<span style="font-size:11.5px;font-weight:700;margin-top:5px;line-height:1.2">practice<br>problems<br>with answers</span></div>
<div style="position:absolute;left:0.6in;bottom:0.55in;font-size:11px;font-weight:800;color:{P};letter-spacing:1px">NEWCOMER → PLAYER → CONTENDER → STRONG PLAYER → SHARK</div>
</body></html>"""
out = pathlib.Path('../build'); out.mkdir(exist_ok=True)
(out / 'cover_front.html').write_text(html)
js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:672,height:864}},deviceScaleFactor:3}});
await p.goto('file://{(out/'cover_front.html').resolve()}');await p.waitForTimeout(400);
await p.screenshot({{path:'{(out/'cover_front.png').resolve()}'}});
await p.pdf({{path:'{(out/'cover_front.pdf').resolve()}',preferCSSPageSize:true,printBackground:true}});await b.close();}})();"""
subprocess.run(["node", "-e", js], check=True)
