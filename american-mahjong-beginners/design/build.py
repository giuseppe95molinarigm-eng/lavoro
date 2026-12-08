"""Build the book: manuscript/*.md  ->  HTML  ->  PDF (6 x 9 in), theme C Imperial."""
import re, sys, json, subprocess, pathlib, html as H
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import markdown
from tiles import tile_row, tile_svg
from figures import FIGS, ladder
from card import card_html, hand_by_id, hand_line_html

ROOT = pathlib.Path(__file__).resolve().parent.parent
MS = ROOT / "manuscript"
OUT = ROOT / "build"
OUT.mkdir(exist_ok=True)
BACK = "#1F6B43"
# one gold Greek-key (huiwen) cell, repeated horizontally on part pages
MEANDER = ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'>"
           "<rect width='24' height='24' fill='none'/>"
           "<path d='M1 1H23M1 23H23M4 20V4H20V17H8V8H16V13H12' fill='none' stroke='%23E8B21A' stroke-width='2'/></svg>")
LEVELS = ["Newcomer", "Player", "Contender", "Strong Player", "Shark"]

BOX = {"habit": "Strong Player Habit", "trap": "Beginner Trap", "key": "Key Idea", "drill": "Drill",
       "check": "Checkpoint", "tip": "Table Tip", "rule": "The Rule", "example": "Example"}
# usable row widths in CSS px (text block 4.7in = 451px)
AVAIL = {"body": 445, "box": 398, "list": 372}

def box_label(kind, title):
    label = BOX.get(kind, kind)
    if not title:
        return label
    if kind == "habit":
        return f"{label} {title}"
    if kind == "drill":
        return f"Drill {title}" if re.match(r"^[0-9A-Z]{1,2}\b", title) and not title.startswith("Part") else title
    return f"{label}: {title}"

def parse_front(txt):
    meta = {}
    if txt.startswith("---"):
        _, fm, body = txt.split("---", 2)
        key = None
        for line in fm.strip().splitlines():
            if line.startswith("  - ") and key:
                meta.setdefault(key, []).append(line[4:].strip())
            elif ":" in line:
                key, v = line.split(":", 1)
                key, v = key.strip(), v.strip()
                meta[key] = v if v else []
        return meta, body
    return meta, txt

def tokens(text):
    # work out, line by line, how wide a tile row may be (body, inside a box, inside a list in a box)
    ctx, out_lines = "body", []
    for line in text.split("\n"):
        if re.match(r"^:::\w+", line): ctx = "box"
        elif line.strip() == ":::": ctx = "body"
        here = "list" if ctx == "box" and re.match(r"^\s*(\d+\.|-)\s", line) else ctx
        out_lines.append(line.replace("{{", "{{" + here + "|") if "{{" in line else line)
        # lists need a blank line before them to be parsed as lists
        if len(out_lines) > 1 and re.match(r"^(\d+\.|-)\s", line) and out_lines[-2].strip() and not re.match(r"^(\d+\.|-)\s|^:::|^<", out_lines[-2]) and not out_lines[-2].startswith("    "):
            out_lines.insert(len(out_lines) - 1, "")
    text = "\n".join(out_lines)
    def tiles(m):
        av, size, body = AVAIL[m.group(1)], int(m.group(2) or 34), m.group(3)
        codes, _, cap = body.partition("::")
        codes = codes.replace("/", "|")
        return f'\n<div class="fig tiles">{tile_row(codes.strip(), size, BACK, gap=3, group_gap=12, caption=H.escape(cap.strip()) if cap.strip() else None, avail=av)}</div>\n'
    def rack(m):
        av, body = AVAIL[m.group(1)] - 22, m.group(2)
        codes, _, cap = body.partition("::")
        codes = codes.replace("/", "|")
        c = f'<div class="tcap">{H.escape(cap.strip())}</div>' if cap.strip() else ""
        return f'\n<div class="fig"><div class="rack">{tile_row(codes.strip(), 30, BACK, gap=2, group_gap=8, avail=av)}</div>{c}</div>\n'
    def fig(m):
        name, _, cap = m.group(2).partition("::")
        c = f'<div class="tcap">{H.escape(cap.strip())}</div>' if cap.strip() else ""
        return f'\n<div class="fig diagram">{FIGS[name.strip()]()}{c}</div>\n'
    def hand(m):
        ids = [x.strip() for x in m.group(2).split(",")]
        return '\n<div class="pcard mini">' + "".join(hand_line_html(hand_by_id(i)[1]) for i in ids) + '</div>\n'
    def itiles(m):
        av, size = AVAIL[m.group(1)], int(m.group(2) or 27)
        return f'<span class="itiles">{tile_row(m.group(3).replace("/", "|").strip(), size, BACK, gap=2, group_gap=7, avail=av).replace("<div", "<span").replace("</div>", "</span>")}</span>'
    C = r"\{\{(body|box|list)\|"
    text = re.sub(C + r"itiles(?:@(\d+))?:\s*(.+?)\}\}", itiles, text)
    text = re.sub(C + r"tiles(?:@(\d+))?:\s*(.+?)\}\}", tiles, text)
    text = re.sub(C + r"rack:\s*(.+?)\}\}", rack, text)
    text = re.sub(C + r"fig:\s*(.+?)\}\}", fig, text)
    text = re.sub(C + r"hand:\s*(.+?)\}\}", hand, text)
    text = re.sub(C + r"card\}\}", lambda m: "\n" + card_html() + "\n", text)
    text = re.sub(C + r"cardcut\}\}", lambda m: "\n" + card_html(cut=True) + "\n", text)
    # boxes
    out, lines, i = [], text.split("\n"), 0
    for line in lines:
        m = re.match(r"^:::(\w+)\s*(.*)$", line)
        if m:
            kind, title = m.group(1), m.group(2).strip()
            t = box_label(kind, title)
            out.append(f'\n<div class="box {kind}" markdown="1">\n<div class="bt">{H.escape(t)}</div>\n')
        elif line.strip() == ":::":
            out.append("\n</div>\n")
        else:
            out.append(line)
    return "\n".join(out)

def md(text):
    return markdown.markdown(tokens(text), extensions=["tables", "md_in_html", "attr_list", "sane_lists"])

def opener(meta, idx):
    num, title = meta.get("num", ""), meta.get("title", "")
    lvl = int(meta.get("level", "0") or 0)
    learn = meta.get("learn", [])
    rungs = "".join(f'<i class="{"on" if i < lvl else ""}"></i>' for i in range(5))
    lv = f'<div class="olvl"><span class="rungs">{rungs}</span>Mahj Ladder · Level {lvl} · {LEVELS[lvl-1]}</div>' if lvl else ""
    lrn = ("<div class='learn'><div class='bt'>In this chapter you'll learn</div><ul>" + "".join(f"<li>{H.escape(x)}</li>" for x in learn) + "</ul></div>") if learn else ""
    return (f'<section class="opener" id="s{idx}"><div class="blob b1"></div><div class="blob b2"></div><div class="blob b3"></div>'
            f'<div class="oin"><span class="marker">§S{idx}§</span><div class="pill">CHAPTER {num}</div><h1>{H.escape(title)}</h1>{lv}{lrn}</div></section>')

def _fret():
    # inline vector meander strip (a CSS pattern background makes Ghostscript rasterize the page)
    unit = "<path d='M{x1} 1H{x23}M{x1} 23H{x23}M{x4} 20V4H{x20}V17H{x8}V8H{x16}V13H{x12}'/>"
    n = 22
    paths = "".join(unit.format(x1=24*i+1, x23=24*i+23, x4=24*i+4, x20=24*i+20, x8=24*i+8, x16=24*i+16, x12=24*i+12) for i in range(n))
    return (f'<svg class="fret" viewBox="0 0 {24*n} 24" preserveAspectRatio="xMinYMid slice" '
            f'fill="none" stroke="#E8B21A" stroke-width="2">{paths}</svg>')
FRET = _fret()

def part_page(meta, idx):
    return (f'<section class="partpage" id="s{idx}"><div class="band"></div>{FRET}'
            f'<div class="ptitle"><span class="marker">§S{idx}§</span><div class="pill">PART {H.escape(meta.get("num",""))}</div>'
            f'<h1>{H.escape(meta.get("title",""))}</h1></div><div class="psub">{H.escape(meta.get("subtitle",""))}</div></section>')

# Index: term -> regex searched in the text of each page (book body only)
INDEX_TERMS = {
 "Answer Key": r"Answer Key", "Bams": r"\bBams?\b", "blind pass": r"blind pass", "calling a discard": r"\bcall(ing|ed|s)?\b",
 "Charleston": r"Charleston", "Charleston, Second": r"Second Charleston", "concealed (C) hands": r"\bconcealed\b",
 "courtesy pass": r"courtesy pass", "Craks": r"\bCraks?\b", "dead hand": r"dead hand|hand is dead", "dead tile": r"dead tile",
 "defense": r"\bdefense\b", "dice": r"\bdice\b", "discard": r"\bdiscard", "Dots": r"\bDots?\b", "Dragons": r"Dragon",
 "East (dealer)": r"\bEast\b", "exposed (X) hands": r"\bexposed\b", "exposure": r"\bexposures?\b", "Fit Count": r"Fit Count",
 "Flowers": r"Flowers?", "hot wall": r"hot wall", "house rules": r"house rules?", "jokerless": r"jokerless",
 "Joker exchange": r"swap|Joker exchange", "Jokers": r"Jokers?", "kong": r"\bkongs?\b", "Mahj Ladder": r"Mahj Ladder",
 "Mahjong in error": r"Mahjong in error|by mistake", "misnamed discards": r"misname|names? a discard wrongly",
 "NEWS": r"\bNEWS\b", "official card": r"official card", "pair": r"\bpairs?\b", "Pairs and Singles hands": r"Pairs and Singles",
 "payment": r"\bpays?\b|payment", "Practice Card": r"Practice Card", "pung": r"\bpungs?\b", "quint": r"\bquints?\b",
 "rack": r"\bracks?\b", "self-drawn": r"self-drawn|drew it yourself", "sextet": r"sextet", "Soap (White Dragon)": r"\bSoaps?\b",
 "solo game": r"solo game", "Strong Player Habits": r"Strong Player Habit", "Two-Hand Rule": r"Two-Hand Rule",
 "wall": r"\bwall\b", "wall game": r"wall game", "Winds": r"\bWinds?\b", "year hands": r"[Yy]ear hand",
}
BODY_RANGE = [0, 0]   # first and last page indexed (set in main)

def ranges(nums):
    out, i = [], 0
    while i < len(nums):
        j = i
        while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1: j += 1
        out.append(f"{nums[i]}–{nums[j]}" if j > i else str(nums[i])); i = j + 1
    return ", ".join(out)

def index_md(pages_text):
    lo, hi = BODY_RANGE
    rows, letter = [], ""
    for term in sorted(INDEX_TERMS, key=str.lower):
        rx = re.compile(INDEX_TERMS[term])
        hits = [p for p in sorted(pages_text) if lo <= p <= hi and rx.search(pages_text[p])]
        if len(hits) > 14:   # very common terms: keep the pages where they're used most
            cnt = {p: len(rx.findall(pages_text[p])) for p in hits}
            hits = sorted(sorted(hits, key=lambda p: -cnt[p])[:10])
        if term[0].upper() != letter:
            letter = term[0].upper(); rows.append(f'<p class="il">{letter}</p>')
        rows.append(f"<p>{H.escape(term)}, {ranges(hits) if hits else '–'}</p>")
    return '<div class="index" markdown="0">' + "\n".join(rows) + "</div>"

BREAKS_FILE = ROOT / "design" / "breaks.json"
TAGS = []    # tag of each marker (h2, h3, drill)
YS = {}
HEADS = []   # keys of headings / drill boxes, in document order (index = marker number)

def keep_with_next(html, fname):
    """Tag every h2/h3 and Drill box with an invisible marker so the PDF can be checked
    for headings stranded at the bottom of a page; force a page break on those listed in breaks.json."""
    breaks = set(json.loads(BREAKS_FILE.read_text())) if BREAKS_FILE.exists() else set()
    seen = {}
    def sub(m):
        tag, attrs, inner = m.group(1), m.group(2) or "", m.group(3)
        text = re.sub(r"<[^>]+>", "", inner)[:60]
        slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
        seen[slug] = seen.get(slug, 0) + 1
        key = f"{fname}#{slug}" + (f"~{seen[slug]}" if seen[slug] > 1 else "")
        n = len(HEADS); HEADS.append(key); TAGS.append(tag)
        pb = " pb" if key in breaks else ""
        mk = f'<span class="marker">§H{n}§</span>'
        if tag == "drill":
            return f'<div class="box drill{pb}"{attrs}>{mk}{inner}'
        return f'<{tag} class="kw{pb}"{attrs}>{mk}{inner}</{tag}>'
    html = re.sub(r'<(h2|h3)()>(.*?)</\1>', sub, html, flags=re.S)
    html = re.sub(r'<div class="box (drill)"()>(\s*<div class="bt">)', lambda m: sub(type("M", (), {"group": lambda self, i: (None, m.group(1), m.group(2), m.group(3))[i]})()), html)
    n = len(HEADS); HEADS.append(f"{fname}#END"); TAGS.append("end")
    return html + f'<span class="marker">§H{n}§</span>'

RECTO_KINDS = ("part", "chapter")
CARD_INTRO = ('<div class="cardintro"><div class="pill">THE PRACTICE CARD</div><h2>Your card, at a glance</h2>'
  '<p>The next two pages show the complete Practice Card: 25 hands in nine sections. Lay the book open on the table, '
  'and the whole card is in front of you.</p>'
  '<p>Every lesson, Drill, and exam question in this book uses this card. A cut-out copy is at the very back of the book, '
  'so you can keep it beside your rack while you practice.</p>'
  '<div class="ci-legend"><div><b>X</b> exposures allowed</div><div><b>C</b> concealed</div>'
  '<div><b style="color:#6A3FB0">purple</b> · <b style="color:#C2550A">orange</b> · <b style="color:#0B7C84">teal</b> = first, second, third suit</div>'
  '<div><b>black</b> = no suit (Winds, Flowers, Soap as zero)</div></div></div>')
RECTO_MATTER = ("how_to_use", "official", "glossary", "answers", "index", "cardcopy")
BLANKS = set()   # section indexes (or "card") preceded by a blank page, so they start on the correct side

def build_html(pages=None, pages_text=None, final=False):
    HEADS.clear(); TAGS.clear()
    files = sorted(MS.glob("*.md"))
    sections, toc = [], []
    for idx, f in enumerate(files):
        meta, body = parse_front(f.read_text())
        if idx in BLANKS:
            sections.append('<section class="blankpg"></section>')
        kind = meta.get("kind", "chapter")
        if kind == "part":
            sections.append(part_page(meta, idx))
            toc.append(("part", f'Part {meta.get("num","").title()} · {meta.get("title")}', idx))
            continue
        if kind == "chapter":
            sections.append(opener(meta, idx) + f'<section class="body m-{f.stem.split("_", 1)[1]}">{keep_with_next(md(body), f.stem)}</section>')
            toc.append(("ch", f'{meta.get("num")}. {meta.get("title")}', idx))
        elif kind == "cardcopy":
            sections.append(f'<section class="cardcopy" id="s{idx}"><span class="marker">§S{idx}§</span>{md(body)}</section>')
            toc.append(("m", meta.get("title", ""), idx))
        else:  # front/back matter with plain heading
            title = meta.get("title", "")
            if f.stem.endswith("_index"):
                body = index_md(pages_text or {})
            slug = f.stem.split("_", 1)[1]
            sections.append(f'<section class="matter m-{slug}" id="s{idx}"><span class="marker">§S{idx}§</span><h1 class="mh">{H.escape(title)}</h1>{keep_with_next(md(body), f.stem)}</section>')
            if meta.get("toc", "yes") != "no":
                toc.append(("m", title, idx))
    pages = pages or {}
    toc_html = "".join(
        f'<div class="toc-{k}"><span>{H.escape(t)}</span><span class="dots"></span><span class="pg">{pages.get(i, "")}</span></div>' for k, t, i in toc)
    css = (ROOT / "design" / "book.css").read_text().replace("url(fonts/", f"url(file://{ROOT}/design/fonts/")
    front = (ROOT / "design" / "front.html").read_text().replace("{{TOC}}", toc_html)
    sections = [x.replace("{{CARDBLANK}}", CARD_INTRO if "card" in BLANKS else "") for x in sections]
    if final:
        sections = [re.sub(r'<span class="marker">(?:§[SH]\d+§|§K§)</span>', "", x) for x in sections]
    return f"<!doctype html><html><head><meta charset='utf-8'><title>American Mahjong for Beginners</title><meta name='author' content='Claire V. Hollis'><style>{css}</style></head><body>{front}{''.join(sections)}</body></html>"

def render(html_path, pdf_path):
    js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();
    await p.goto('file://{html_path}');await p.waitForTimeout(500);
    await p.pdf({{path:'{pdf_path}',preferCSSPageSize:true,printBackground:true}});await b.close();}})();"""
    subprocess.run(["node", "-e", js], check=True)

def recto_targets(files):
    out = []
    for idx, f in enumerate(files):
        kind = parse_front(f.read_text())[0].get("kind", "chapter")
        if kind in RECTO_KINDS or kind == "cardcopy" or f.stem.split("_", 1)[1] in RECTO_MATTER:
            out.append(idx)
    return out

def fix_sides(pages, card_page, files):
    """Choose blank pages so every target starts recto (odd) and the card's first half starts verso (even)."""
    targets = [(pages[i], i, 1) for i in recto_targets(files) if i in pages]
    if card_page: targets.append((card_page, "card", 0))
    targets.sort(key=lambda t: t[0])
    # page each target would have with no blank pages at all
    P = lambda b: card_page if b == "card" else pages[b]
    base = [(pg - sum(1 for b in BLANKS if P(b) <= pg), key, want) for pg, key, want in targets]
    new, shift = set(), 0
    for pg, key, want in base:
        if (pg + shift) % 2 != want:
            new.add(key); shift += 1
    return new

def find_pages(pdf_path):
    n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pdf_path], capture_output=True, text=True).stdout).group(1))
    pages = {}
    for p in range(1, n + 1):
        t = subprocess.run(["pdftotext", "-f", str(p), "-l", str(p), pdf_path, "-"], capture_output=True, text=True).stdout
        for m in re.finditer(r"§S(\d+)§", t):
            pages.setdefault(int(m.group(1)), p)
        if "§K§" in t: pages.setdefault("card", p)
    return pages, n

# A heading whose top is less than this far above the bottom of the text area,
# and whose section runs on to the next page, is "stranded": move it to the next page.
PAGE_H, TEXT_BOTTOM, MIN_ROOM = 666, 666 - 0.86 * 72, 1.55 * 72

def stranded(pdf_path):
    out = subprocess.run(["pdftotext", "-bbox", pdf_path, "-"], capture_output=True, text=True).stdout
    pos = {}
    for pg, page in enumerate(out.split("<page ")[1:], start=1):
        for m in re.finditer(r'yMin="([\d.]+)"[^>]*>([^<]*)</word>', page):
            for k in re.finditer(r"§H(\d+)§", m.group(2)):
                pos.setdefault(int(k.group(1)), (pg, float(m.group(1))))
    bad = []
    for i, key in enumerate(HEADS):
        if key.endswith("#END") or i not in pos or i + 1 not in pos:
            continue
        (pg, y), (pg2, _) = pos[i], pos[i + 1]
        room = 0.9 * 72 if key.startswith("250_answers") else MIN_ROOM
        if pg2 > pg and TEXT_BOTTOM - y < room:
            # an h3 right under its h2 (same page, close above): move the h2 with it
            j = i - 1
            if TAGS[i] == "h3" and j in pos and TAGS[j] == "h2" and pos[j][0] == pg and y - pos[j][1] < 1.3 * 72:
                key = HEADS[j]
            bad.append((key, pg))
    return bad

def page_texts(pdf_path, n):
    t = subprocess.run(["pdftotext", pdf_path, "-"], capture_output=True, text=True).stdout
    return {i + 1: x for i, x in enumerate(t.split("\f")[:n])}

def finish(pdf):
    """Per-page TrimBox (bleed on the outside edge), blank pages without content, even page count, metadata."""
    from pypdf import PdfWriter
    from pypdf.generic import RectangleObject
    w = PdfWriter(clone_from=str(pdf))
    if len(w.pages) % 2:
        w.add_blank_page(width=441, height=666)
    for i, pg in enumerate(w.pages, start=1):
        pg.mediabox = RectangleObject([0, 0, 441, 666])
        pg.bleedbox = RectangleObject([0, 0, 441, 666])
        pg.trimbox = RectangleObject([0, 9, 432, 657] if i % 2 else [9, 9, 441, 657])
    w.add_metadata({'/Title': 'American Mahjong for Beginners', '/Author': 'Claire V. Hollis',
                    '/Subject': 'Learn It Right. Play to Win.'})
    w.write(str(pdf))
    return len(w.pages)

if __name__ == "__main__":
    hp = OUT / "book.html"
    pdf = OUT / "American_Mahjong_for_Beginners_interior.pdf"
    hp.write_text(build_html()); render(hp, pdf)
    if "--fix-breaks" in sys.argv:
        for _ in range(60):
            bad = stranded(str(pdf))
            if not bad: break
            br = json.loads(BREAKS_FILE.read_text()) if BREAKS_FILE.exists() else []
            br += [k for k, _ in bad[:1] if k not in br]  # one at a time: each move shifts what follows
            BREAKS_FILE.write_text(json.dumps(br, indent=1))
            print("moved to next page:", bad)
            hp.write_text(build_html()); render(hp, pdf)
    files = sorted(MS.glob("*.md"))
    first = next(i for i, f in enumerate(files) if f.stem.endswith("_ch01"))
    gloss = next(i for i, f in enumerate(files) if f.stem.endswith("_glossary"))
    prev = None
    for _ in range(10):
        pages, n = find_pages(str(pdf))
        texts = page_texts(str(pdf), n)
        BODY_RANGE[:] = [pages.get(first, 1), pages.get(gloss, n) - 1]
        nb = fix_sides(pages, pages.get("card"), files)
        if (pages, n) == prev and nb == BLANKS: break
        prev = (pages, n)
        BLANKS.clear(); BLANKS.update(nb)
        hp.write_text(build_html(pages, texts)); render(hp, pdf)
    print("pages:", n, "| stranded headings left:", stranded(str(pdf)))
    hp.write_text(build_html(pages, texts, final=True)); render(hp, pdf)
    print("final pages (even):", finish(pdf))
