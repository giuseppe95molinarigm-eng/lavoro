"""The Practice Card: an ORIGINAL training card designed for this book.
Each group: (text, color) where color is g / r / b (suit colors on the card) or k (neutral).
Hands total 14 tiles. Value + X (exposed allowed) or C (concealed)."""

CARD = [
 ("YEAR HANDS", [
   ("Y-1", [("FFFF","k"),("2026","g"),("222","r"),("222","b")], "X", 25, "Any 3 suits. 2026 in one suit, Pungs of 2s in the other two"),
   ("Y-2", [("222","g"),("000","k"),("2222","r"),("6666","b")], "X", 30, "Any 3 suits. Soaps are zeros"),
   ("Y-3", [("NN","k"),("EE","k"),("WW","k"),("SS","k"),("2026","g"),("FF","k")], "C", 50, "2026 in any one suit. No Jokers possible"),
 ]),
 ("EVENS · 2 4 6 8", [
   ("E-1", [("222","g"),("4444","g"),("666","g"),("8888","g")], "X", 25, "Any 1 suit"),
   ("E-2", [("FF","k"),("2222","g"),("44","r"),("66","r"),("8888","g")], "X", 25, "Any 2 suits"),
   ("E-3", [("22","g"),("44","g"),("666","r"),("888","r"),("DDDD","b")], "X", 30, "Any 3 suits. Dragons match the 3rd suit"),
   ("E-4", [("2468","g"),("DDD","g"),("2468","r"),("DDD","r")], "C", 35, "Any 2 suits. Each Dragon matches its suit"),
 ]),
 ("MATCHING NUMBERS", [
   ("L-1", [("FFFF","k"),("1111","g"),("11","r"),("1111","b")], "X", 25, "Any 1 number in 3 suits"),
   ("L-2", [("FF","k"),("111","g"),("DDD","g"),("111","r"),("DDD","r")], "X", 30, "Any 1 number in 2 suits, with matching Dragons"),
 ]),
 ("RUNS", [
   ("R-1", [("11","g"),("222","g"),("3333","g"),("444","g"),("55","g")], "X", 25, "Any 5 consecutive numbers, any 1 suit"),
   ("R-2", [("111","g"),("2222","g"),("333","g"),("4444","g")], "X", 25, "Any 4 consecutive numbers, any 1 suit"),
   ("R-3", [("FFFF","k"),("1111","g"),("22","r"),("3333","b")], "X", 25, "Any 3 consecutive numbers in 3 suits"),
   ("R-4", [("112233","g"),("DDDD","r"),("DDDD","b")], "C", 30, "Any 3 consecutive pairs. Kongs of the other 2 Dragons"),
 ]),
 ("ODDS · 1 3 5 7 9", [
   ("O-1", [("11","g"),("333","g"),("5555","g"),("777","g"),("99","g")], "X", 25, "Any 1 suit"),
   ("O-2", [("FFFF","k"),("1111","g"),("9999","r"),("DD","b")], "X", 30, "Any 3 suits. Dragons match the 3rd suit"),
   ("O-3", [("111","g"),("333","g"),("5555","r"),("DDDD","b")], "X", 25, "Any 3 suits. Dragons match the 3rd suit"),
 ]),
 ("HONORS · WINDS & DRAGONS", [
   ("W-1", [("NNNN","k"),("EEE","k"),("WWW","k"),("SSSS","k")], "X", 25, ""),
   ("W-2", [("FF","k"),("DDDD","g"),("NEWS","k"),("DDDD","r")], "X", 30, "Any 2 Dragons"),
   ("W-3", [("EEE","k"),("WWW","k"),("DDDD","g"),("DDDD","r")], "X", 25, "Any 2 Dragons"),
 ]),
 ("3 · 6 · 9", [
   ("T-1", [("333","g"),("666","g"),("9999","g"),("DDDD","g")], "X", 25, "Any 1 suit with its matching Dragon"),
   ("T-2", [("FFFF","k"),("3333","g"),("66","r"),("9999","b")], "X", 30, "Any 3 suits"),
 ]),
 ("QUINT HANDS", [
   ("Q-1", [("11111","g"),("22222","r"),("3333","b")], "X", 40, "Any 3 consecutive numbers in 3 suits"),
   ("Q-2", [("NNNNN","k"),("DDDD","g"),("77777","r")], "X", 45, "Any Wind. Any number. Dragon: any except the quint's suit"),
 ]),
 ("PAIRS & SINGLES (NO JOKERS)", [
   ("P-1", [("11","g"),("33","g"),("55","g"),("77","g"),("99","g"),("DD","g"),("FF","k")], "C", 50, "Any 1 suit with its matching Dragon"),
   ("P-2", [("FF","k"),("2468","g"),("DD","g"),("2468","r"),("DD","r")], "C", 50, "Any 2 suits with matching Dragons"),
 ]),
]

# card colours: purple / orange / teal = "first, second, third suit" (NOT tile colours); black = no suit
CARD_COLORS = {"g": "#6A3FB0", "r": "#C2550A", "b": "#0B7C84", "k": "#000000"}

def hand_by_id(hid):
    for sec, hands in CARD:
        for h in hands:
            if h[0] == hid:
                return sec, h
    raise KeyError(hid)

def hand_line_html(h, show_id=True, compact=False):
    hid, groups, xc, val, note = h
    g = "".join(f'<span style="color:{CARD_COLORS[c]}">{t}</span>' for t, c in groups)
    note_html = f'<span class="cnote">{note}</span>' if note and not compact else ""
    idh = f'<span class="cid">{hid}</span>' if show_id else ""
    return (f'<div class="cline">{idh}<span class="cgroups">{g}</span>{note_html}'
            f'<span class="cval"><b>{xc}</b> {val}</span></div>')

def card_html(cut=False):
    """The Practice Card as two facing pages (verso + recto). cut=True: the cut-out copy at the back."""
    half = [CARD[:4], CARD[4:]]
    foot = ('<div class="pcard-foot"><b>X</b> = exposures allowed · <b>C</b> = concealed (no exposures) · Values in points<br>'
            'Same color = same suit · colors never name a suit · <b>Black</b> = no suit<br>'
            '<b>F</b> = Flower · <b>D</b> = Dragon · <b>0</b> = Soap (White Dragon) · Jokers only in groups of 3 or more</div>')
    sub = ("Cut-out copy · cut along the outer border, or photocopy" if cut
           else "Training Edition · original to this book · use the current year in Year Hands")
    out = []
    for k, secs in enumerate(half, start=1):
        cls = f"pcard full half{k}" + (" cut" if cut else "")
        if k == 1 and not cut:
            out.append("{{CARDBLANK}}")
        mk = '<span class="marker">§K§</span>' if k == 1 and not cut else ""
        out.append(f'<div class="{cls}">{mk}<div class="pcard-head"><b>THE PRACTICE CARD</b><span>{sub} · {k} of 2</span></div>')
        for sec, hands in secs:
            out.append(f'<div class="csec">{sec}</div>')
            out += [hand_line_html(h) for h in hands]
        out.append((foot if k == 2 else '<div class="pcard-foot"><b>X</b> = exposures allowed · <b>C</b> = concealed · Same color = same suit · <b>Black</b> = no suit · Legend continues on the next page</div>') + "</div>")
    return "".join(out)
