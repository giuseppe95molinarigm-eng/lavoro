"""The Practice Card: an ORIGINAL training card designed for this book.
Each group: (text, color) where color is g / r / b (suit colors on the card) or k (neutral).
Hands total 14 tiles. Value + X (exposed allowed) or C (concealed)."""

CARD = [
 ("2026", [
   ("Y-1", [("FFFF","k"),("2026","g"),("222","r"),("222","b")], "X", 25, "Any 3 suits. 2026 in one suit, Pungs of 2s in the other two"),
   ("Y-2", [("222","g"),("000","k"),("2222","r"),("6666","b")], "X", 30, "Any 3 suits. Soaps are zeros"),
   ("Y-3", [("NN","k"),("EE","k"),("WW","k"),("SS","k"),("2026","g"),("FF","k")], "C", 50, "2026 in any one suit"),
 ]),
 ("2468", [
   ("E-1", [("222","g"),("4444","g"),("666","g"),("8888","g")], "X", 25, "Any 1 suit"),
   ("E-2", [("FF","k"),("2222","g"),("44","r"),("66","r"),("8888","g")], "X", 25, "Any 2 suits"),
   ("E-3", [("22","g"),("44","g"),("666","r"),("888","r"),("DDDD","b")], "X", 30, "Any 3 suits. Dragons match the 3rd suit"),
   ("E-4", [("2468","g"),("DDD","g"),("2468","r"),("DDD","r")], "C", 35, "Any 2 suits. Each Dragon matches its suit"),
 ]),
 ("LIKE NUMBERS", [
   ("L-1", [("FFFF","k"),("1111","g"),("11","r"),("1111","b")], "X", 25, "Any 1 number in 3 suits"),
   ("L-2", [("FF","k"),("111","g"),("DDD","g"),("111","r"),("DDD","r")], "X", 30, "Any 1 number in 2 suits, with matching Dragons"),
 ]),
 ("CONSECUTIVE RUN", [
   ("R-1", [("11","g"),("222","g"),("3333","g"),("444","g"),("55","g")], "X", 25, "Any 5 consecutive numbers, any 1 suit"),
   ("R-2", [("111","g"),("2222","g"),("333","g"),("4444","g")], "X", 25, "Any 4 consecutive numbers, any 1 suit"),
   ("R-3", [("FFFF","k"),("1111","g"),("22","r"),("3333","b")], "X", 25, "Any 3 consecutive numbers in 3 suits"),
   ("R-4", [("112233","g"),("DDDD","r"),("DDDD","b")], "C", 30, "Any 3 consecutive pairs. Kongs of the other 2 Dragons"),
 ]),
 ("13579", [
   ("O-1", [("11","g"),("333","g"),("5555","g"),("777","g"),("99","g")], "X", 25, "Any 1 suit"),
   ("O-2", [("FFFF","k"),("1111","g"),("9999","r"),("DD","b")], "X", 30, "Any 3 suits. Dragons match the 3rd suit"),
   ("O-3", [("111","g"),("333","g"),("5555","r"),("DDDD","b")], "X", 25, "Any 3 suits. Dragons match the 3rd suit"),
 ]),
 ("WINDS – DRAGONS", [
   ("W-1", [("NNNN","k"),("EEE","k"),("WWW","k"),("SSSS","k")], "X", 25, ""),
   ("W-2", [("FF","k"),("DDDD","g"),("NEWS","k"),("DDDD","r")], "X", 30, "Any 2 Dragons"),
   ("W-3", [("EEE","k"),("WWW","k"),("DDDD","g"),("DDDD","r")], "X", 25, "Any 2 Dragons"),
 ]),
 ("369", [
   ("T-1", [("333","g"),("666","g"),("9999","g"),("DDDD","g")], "X", 25, "Any 1 suit with its matching Dragon"),
   ("T-2", [("FFFF","k"),("3333","g"),("66","r"),("9999","b")], "X", 30, "Any 3 suits"),
 ]),
 ("QUINTS", [
   ("Q-1", [("11111","g"),("22222","r"),("3333","b")], "X", 40, "Any 3 consecutive numbers in 3 suits"),
   ("Q-2", [("NNNNN","k"),("DDDD","g"),("77777","r")], "X", 45, "Any Wind, any Dragon, any number in another suit"),
 ]),
 ("SINGLES AND PAIRS", [
   ("P-1", [("11","g"),("33","g"),("55","g"),("77","g"),("99","g"),("DD","g"),("FF","k")], "C", 50, "Any 1 suit with its matching Dragon"),
   ("P-2", [("FF","k"),("2468","g"),("DD","g"),("2468","r"),("DD","r")], "C", 50, "Any 2 suits with matching Dragons"),
 ]),
]

CARD_COLORS = {"g": "#1E9E5A", "r": "#E0383E", "b": "#2C6FD6", "k": "#2A2340"}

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

def card_html():
    out = ['<div class="pcard full"><div class="pcard-head"><b>THE PRACTICE CARD</b><span>Training Edition · for use with this book only</span></div>']
    for sec, hands in CARD:
        out.append(f'<div class="csec">{sec}</div>')
        out += [hand_line_html(h) for h in hands]
    out.append('<div class="pcard-foot">X = exposures allowed · C = concealed (no exposures) · Values in points · '
               'Same color = same suit · F = Flower · D = Dragon · 0 = Soap (White Dragon) · Jokers never in singles or pairs</div></div>')
    return "".join(out)
