import sys; sys.path.insert(0, '.')
from tiles import tile_row, tile_svg

THEMES = {
 "A": dict(name="Clear & Friendly", paper="#FFF9EF", ink="#1F2A37", primary="#0F5257", accent="#F26B5B", soft="#E6F0EE",
           hfont="'Inter Display', Inter, sans-serif", bfont="Inter, sans-serif", hweight=900, back="#0F5257", radius="14px"),
 "B": dict(name="Modern Classic", paper="#FFFFFF", ink="#1B2433", primary="#1B2A4A", accent="#B8912A", soft="#F4F1E8",
           hfont="Caladea, 'Bitstream Charter', serif", bfont="Inter, sans-serif", hweight=700, back="#1B2A4A", radius="4px"),
 "C": dict(name="Bright & Playful", paper="#FFFFFF", ink="#2A2340", primary="#5B3FD1", accent="#FF8A5B", soft="#FFF1E8",
           hfont="'Inter Display', Inter, sans-serif", bfont="Inter, sans-serif", hweight=900, back="#5B3FD1", radius="22px"),
}

def css(t):
    return f"""
    *{{box-sizing:border-box;margin:0;padding:0}}
    body{{background:#d9d6cf;font-family:{t['bfont']};color:{t['ink']};padding:28px;display:flex;gap:28px}}
    .page{{width:525px;height:675px;background:{t['paper']};position:relative;overflow:hidden;box-shadow:0 8px 30px rgba(0,0,0,.25)}}
    .in{{padding:38px 40px 30px}}
    .run{{display:flex;justify-content:space-between;font-size:8px;letter-spacing:1.6px;text-transform:uppercase;color:#8a8f98;font-weight:600;border-bottom:1px solid #e5e1d8;padding-bottom:6px;margin-bottom:14px}}
    .lvl{{display:inline-flex;align-items:center;gap:6px;font-size:8.5px;font-weight:700;text-transform:uppercase;letter-spacing:1px;color:{t['primary']};margin-bottom:6px}}
    .rungs{{display:inline-flex;gap:2px}} .rungs i{{width:12px;height:5px;border-radius:2px;background:#d8d4ca;display:block}} .rungs i.on{{background:{t['accent']}}}
    h2{{font-family:{t['hfont']};font-weight:{t['hweight']};font-size:24px;color:{t['primary']};line-height:1.05;margin-bottom:8px}}
    p{{font-size:11px;line-height:1.55;margin-bottom:9px}}
    .suit{{display:flex;align-items:center;gap:10px;margin:5px 0}}
    .chip{{width:54px;font-size:8.5px;font-weight:800;letter-spacing:1px;color:#fff;padding:4px 0;text-align:center;border-radius:{t['radius']}}}
    .tcap{{font-size:8.5px;color:#6b7280;margin-top:3px}}
    table{{border-collapse:collapse;width:100%;font-size:10px;margin:8px 0 10px}}
    td,th{{padding:4px 6px;border-bottom:1px solid #e7e2d6;text-align:left;vertical-align:middle}} th{{font-size:8px;text-transform:uppercase;letter-spacing:1px;color:#8a8f98}}
    .box{{border-radius:{t['radius']};padding:10px 12px;margin:8px 0;font-size:10.3px;line-height:1.5}}
    .box b.t{{display:block;font-size:8.5px;letter-spacing:1.3px;text-transform:uppercase;margin-bottom:3px}}
    .habit{{background:{t['soft']};border-left:5px solid {t['primary']}}} .habit b.t{{color:{t['primary']}}}
    .trap{{background:#FDECEA;border-left:5px solid #D1453B}} .trap b.t{{color:#B3362D}}
    .folio{{position:absolute;bottom:16px;left:0;right:0;text-align:center;font-size:9px;color:#8a8f98}}
    """

def interior(t):
    S = [("BAMS", "#2E8B57", "B"), ("CRAKS", "#D1453B", "C"), ("DOTS", "#2F6DB5", "D")]
    suits = "".join(f'<div class="suit"><div class="chip" style="background:{c}">{n}</div>{tile_row(" ".join(f"{i}{s}" for i in range(1,10)), 27, t["back"], gap=2)}</div>' for n, c, s in S)
    drag = "".join(f'<tr><td style="width:44px">{tile_svg(d,24,t["back"])}</td><td><b>{dn}</b></td><td>goes with <b style="color:{c}">{s}</b></td><td style="color:#6b7280">{why}</td></tr>'
                   for d, dn, s, c, why in [("GD","Green Dragon","Bams","#2E8B57","Bamboo is green"),("RD","Red Dragon","Craks","#D1453B","Craks are marked in red"),("WD","White Dragon (Soap)","Dots","#2F6DB5","A dot is a circle, like zero")])
    return f"""<div class="page"><div class="in">
      <div class="run"><span>Part One · Foundations</span><span>Chapter 1 · Meet the Tiles</span></div>
      <div class="lvl"><span class="rungs"><i class="on"></i><i></i><i></i><i></i><i></i></span> Level 1 · Newcomer</div>
      <h2>The Three Suits</h2>
      <p>Most of the set is made of three <b>suits</b>, like the suits in a deck of cards. Each suit runs from <b>1 to 9</b>, and there are <b>four copies</b> of every tile. Look for the small number in the corner: it's there to help you.</p>
      {suits}
      <h2 style="font-size:16px;margin-top:12px">Every Dragon Belongs to a Suit</h2>
      <table><tr><th></th><th>Dragon</th><th>Suit</th><th>Remember it</th></tr>{drag}</table>
      <div class="box habit"><b class="t">★ Strong Player Habit #1</b>Sort your rack the same way every game: <b>Bams → Craks → Dots → Dragons → Winds → Flowers → Jokers.</b> Order makes you fast.</div>
      <div class="box trap"><b class="t">⚠ Beginner Trap</b>Mistaking the bird (1 Bam) for a Flower. Now you won't.</div>
    </div><div class="folio">14</div></div>"""

def cover_A(t):
    fan = "".join(f'<div style="transform:rotate({r}deg) translateY({y}px)">{tile_svg(c,78,t["back"])}</div>' for c,r,y in [("1B",-14,18),("5C",-7,5),("RD",0,0),("J",7,5),("9D",14,18)])
    feats = "".join(f'<div style="display:flex;align-items:center;gap:8px;font-size:12px;font-weight:600"><span style="width:20px;height:20px;border-radius:50%;background:{t["accent"]};color:#fff;display:inline-flex;align-items:center;justify-content:center;font-size:12px">✓</span>{f}</div>' for f in ["Clear, step-by-step lessons","Color-coded pictures on every page","150+ practice hands with answers"])
    lad = " → ".join(["Newcomer","Player","Contender","Strong","Shark"])
    return f"""<div class="page" style="background:{t['paper']}">
      <div style="padding:46px 44px 0;text-align:center">
        <div style="font-size:10px;font-weight:700;letter-spacing:2.5px;color:{t['accent']}">THE STEP-BY-STEP TRAINING METHOD</div>
        <div style="font-family:{t['hfont']};font-weight:900;font-size:54px;line-height:.95;color:{t['primary']};margin-top:14px">American<br>Mahjong</div>
        <div style="font-family:{t['hfont']};font-weight:800;font-size:30px;color:{t['accent']};margin-top:6px">for Beginners</div>
        <div style="font-size:15px;font-weight:600;margin-top:12px;color:{t['ink']}">Learn It Right. Play It Strong.</div>
        <div style="display:flex;justify-content:center;gap:4px;margin:30px 0 26px">{fan}</div>
        <div style="display:inline-flex;flex-direction:column;gap:8px;text-align:left">{feats}</div>
      </div>
      <div style="position:absolute;bottom:0;left:0;right:0;background:{t['primary']};color:#fff;text-align:center;padding:14px;font-size:10.5px;letter-spacing:1px;font-weight:600">{lad}</div>
    </div>"""

def cover_B(t):
    arc = "".join(f'<div style="transform:translateY({y}px)">{tile_svg(c,62,"#0d1830")}</div>' for c,y in [("GD",14),("2C",4),("WD",0),("8D",4),("N",14)])
    return f"""<div class="page" style="background:{t['primary']};color:#F4EBD0">
      <div style="position:absolute;inset:16px;border:1.5px solid {t['accent']}"></div>
      <div style="position:absolute;inset:21px;border:.6px solid {t['accent']};opacity:.6"></div>
      <div style="padding:70px 50px 0;text-align:center;position:relative">
        <div style="font-size:9.5px;letter-spacing:4px;color:{t['accent']}">A COMPLETE TRAINING METHOD</div>
        <div style="font-family:{t['hfont']};font-size:50px;line-height:1;margin-top:22px">American<br>Mahjong</div>
        <div style="width:60px;height:1.5px;background:{t['accent']};margin:16px auto"></div>
        <div style="font-family:{t['hfont']};font-style:italic;font-size:26px;color:{t['accent']}">for Beginners</div>
        <div style="display:flex;justify-content:center;gap:6px;margin:46px 0 40px">{arc}</div>
        <div style="font-size:12.5px;letter-spacing:.5px;line-height:1.6">Learn it right. Play it strong.<br><span style="font-size:10px;opacity:.75">16 lessons · 150+ practice hands · 30-day plan</span></div>
      </div></div>"""

def cover_C(t):
    blobs = ''.join(f'<div style="position:absolute;width:{s}px;height:{s}px;border-radius:50%;background:{c};left:{x}px;top:{y}px"></div>' for s,c,x,y in [(260,"#D9F2E6",-80,-60),(220,"#FFE1D3",350,90),(300,"#E7E0FF",260,430),(170,"#FFF3C4",-50,420)])
    sc = ''.join(f'<div style="position:absolute;left:{x}px;top:{y}px;transform:rotate({r}deg)">{tile_svg(c,70,"#5B3FD1")}</div>' for c,x,y,r in [("F",60,360,-16),("J",160,390,8),("6B",250,365,-6),("3C",340,395,12),("E",420,350,-10)])
    return f"""<div class="page" style="background:#fff">{blobs}
      <div style="position:relative;padding:58px 44px 0">
        <div style="display:inline-block;background:#FF8A5B;color:#fff;font-weight:800;font-size:10px;padding:6px 12px;border-radius:20px;letter-spacing:1px">EASY TO FOLLOW · FUN TO LEARN</div>
        <div style="font-family:{t['hfont']};font-weight:900;font-size:58px;line-height:.92;color:{t['primary']};margin-top:18px">American<br>Mahjong</div>
        <div style="font-family:{t['hfont']};font-weight:900;font-size:34px;color:#FF8A5B;margin-top:4px">for Beginners!</div>
        <div style="font-size:15px;font-weight:600;margin-top:12px;max-width:300px">Learn it right, play it strong — and have fun from your very first game.</div>
      </div>{sc}
      <div style="position:absolute;right:34px;bottom:40px;width:118px;height:118px;border-radius:50%;background:{t['primary']};color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;transform:rotate(-8deg);text-align:center;font-weight:800;font-size:28px;line-height:1">150+<span style="font-size:10px;font-weight:600;margin-top:4px">practice<br>hands</span></div>
    </div>"""

for k, t in THEMES.items():
    cover = {"A": cover_A, "B": cover_B, "C": cover_C}[k](t)
    open(f"mockup_{k}.html", "w").write(f"<html><head><meta charset='utf-8'><style>{css(t)}</style></head><body>{cover}{interior(t)}</body></html>")
