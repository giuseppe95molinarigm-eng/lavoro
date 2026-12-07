import sys; sys.path.insert(0, '.')
from tiles import tile_row
rows = [" ".join(f"{n}B" for n in range(1,10)), " ".join(f"{n}C" for n in range(1,10)), " ".join(f"{n}D" for n in range(1,10)),
        "GD RD WD | N E W S | F J X"]
html = "<html><body style='margin:20px;background:#fff;font-family:Inter'>" + "".join(f"<div style='margin:10px 0'>{tile_row(r, 56)}</div>" for r in rows) + "</body></html>"
open('tile_sheet.html','w').write(html)
