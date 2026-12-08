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

BOX = {"habit": "★ Strong Player Habit", "trap": "⚠ Beginner Trap", "key": "● Key Idea", "drill": "✎ Drill",
       "check": "✔ Checkpoint", "tip": "♥ Table Tip", "rule": "§ The Rule", "example": "▶ Example"}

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
    def tiles(m):
        size = int(m.group(1) or 34)
        body = m.group(2)
        codes, _, cap = body.partition("::")
        codes = codes.replace("/", "|")
        return f'\n<div class="fig tiles">{tile_row(codes.strip(), size, BACK, gap=3, group_gap=14, caption=H.escape(cap.strip()) if cap.strip() else None)}</div>\n'
    def rack(m):
        body = m.group(1)
        codes, _, cap = body.partition("::")
        codes = codes.replace("/", "|")
        c = f'<div class="tcap">{H.escape(cap.strip())}</div>' if cap.strip() else ""
        return f'\n<div class="fig"><div class="rack">{tile_row(codes.strip(), 29, BACK, gap=2, group_gap=9)}</div>{c}</div>\n'
    def fig(m):
        name, _, cap = m.group(1).partition("::")
        c = f'<div class="tcap">{H.escape(cap.strip())}</div>' if cap.strip() else ""
        return f'\n<div class="fig diagram">{FIGS[name.strip()]()}{c}</div>\n'
    def hand(m):
        ids = [x.strip() for x in m.group(1).split(",")]
        return '\n<div class="pcard mini">' + "".join(hand_line_html(hand_by_id(i)[1]) for i in ids) + '</div>\n'
    def itiles(m):
        size = int(m.group(1) or 26)
        return f'<span class="itiles">{tile_row(m.group(2).replace("/", "|").strip(), size, BACK, gap=2, group_gap=8).replace("<div", "<span").replace("</div>", "</span>")}</span>'
    text = re.sub(r"\{\{itiles(?:@(\d+))?:\s*(.+?)\}\}", itiles, text)
    text = re.sub(r"\{\{tiles(?:@(\d+))?:\s*(.+?)\}\}", tiles, text)
    text = re.sub(r"\{\{rack:\s*(.+?)\}\}", rack, text)
    text = re.sub(r"\{\{fig:\s*(.+?)\}\}", fig, text)
    text = re.sub(r"\{\{hand:\s*(.+?)\}\}", hand, text)
    text = text.replace("{{card}}", "\n" + card_html() + "\n")
    # boxes
    out, lines, i = [], text.split("\n"), 0
    for line in lines:
        m = re.match(r"^:::(\w+)\s*(.*)$", line)
        if m:
            kind, title = m.group(1), m.group(2).strip()
            label = BOX.get(kind, kind)
            t = f"{label}{': ' + title if title else ''}" if kind not in ("habit",) else (f"{label} {title}" if title else label)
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

def part_page(meta, idx):
    return (f'<section class="partpage" id="s{idx}"><div class="blob b1"></div><div class="blob b2"></div><div class="blob b4"></div>'
            f'<div class="pin"><span class="marker">§S{idx}§</span><div class="pill">PART {H.escape(meta.get("num",""))}</div>'
            f'<h1>{H.escape(meta.get("title",""))}</h1><p>{H.escape(meta.get("subtitle",""))}</p></div></section>')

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

def build_html(pages=None):
    HEADS.clear(); TAGS.clear()
    files = sorted(MS.glob("*.md"))
    sections, toc = [], []
    for idx, f in enumerate(files):
        meta, body = parse_front(f.read_text())
        kind = meta.get("kind", "chapter")
        if kind == "part":
            sections.append(part_page(meta, idx))
            toc.append(("part", f'Part {meta.get("num")} · {meta.get("title")}', idx))
            continue
        if kind == "chapter":
            sections.append(opener(meta, idx) + f'<section class="body">{keep_with_next(md(body), f.stem)}</section>')
            toc.append(("ch", f'{meta.get("num")}. {meta.get("title")}', idx))
        else:  # front/back matter with plain heading
            title = meta.get("title", "")
            sections.append(f'<section class="matter" id="s{idx}"><span class="marker">§S{idx}§</span><h1 class="mh">{H.escape(title)}</h1>{keep_with_next(md(body), f.stem)}</section>')
            if meta.get("toc", "yes") != "no":
                toc.append(("m", title, idx))
    pages = pages or {}
    toc_html = "".join(
        f'<div class="toc-{k}"><span>{H.escape(t)}</span><span class="dots"></span><span class="pg">{pages.get(i, "")}</span></div>' for k, t, i in toc)
    css = (ROOT / "design" / "book.css").read_text().replace("url(fonts/", f"url(file://{ROOT}/design/fonts/")
    css = f':root {{ --meander: url("data:image/svg+xml;utf8,{MEANDER}"); }}\n' + css
    front = (ROOT / "design" / "front.html").read_text().replace("{{TOC}}", toc_html)
    return f"<!doctype html><html><head><meta charset='utf-8'><title>American Mahjong for Beginners!</title><meta name='author' content='Claire V. Hollis'><style>{css}</style></head><body>{front}{''.join(sections)}</body></html>"

def render(html_path, pdf_path):
    js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();
    await p.goto('file://{html_path}');await p.waitForTimeout(500);
    await p.pdf({{path:'{pdf_path}',preferCSSPageSize:true,printBackground:true}});await b.close();}})();"""
    subprocess.run(["node", "-e", js], check=True)

def find_pages(pdf_path):
    n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pdf_path], capture_output=True, text=True).stdout).group(1))
    pages = {}
    for p in range(1, n + 1):
        t = subprocess.run(["pdftotext", "-f", str(p), "-l", str(p), pdf_path, "-"], capture_output=True, text=True).stdout
        for m in re.finditer(r"§S(\d+)§", t):
            pages.setdefault(int(m.group(1)), p)
    return pages, n

# A heading whose top is less than this far above the bottom of the text area,
# and whose section runs on to the next page, is "stranded": move it to the next page.
PAGE_H, TEXT_BOTTOM, MIN_ROOM = 648, 648 - 0.72 * 72, 1.55 * 72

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

if __name__ == "__main__":
    hp = OUT / "book.html"
    pdf = OUT / "American_Mahjong_for_Beginners_interior.pdf"
    hp.write_text(build_html()); render(hp, pdf)
    if "--fix-breaks" in sys.argv:
        for _ in range(40):
            bad = stranded(str(pdf))
            if not bad: break
            br = json.loads(BREAKS_FILE.read_text()) if BREAKS_FILE.exists() else []
            br += [k for k, _ in bad[:1] if k not in br]  # one at a time: each move shifts what follows
            BREAKS_FILE.write_text(json.dumps(br, indent=1))
            print("moved to next page:", bad)
            hp.write_text(build_html()); render(hp, pdf)
    pages, n = find_pages(str(pdf))
    hp.write_text(build_html(pages)); render(hp, pdf)
    pages2, n = find_pages(str(pdf))
    if pages2 != pages:
        hp.write_text(build_html(pages2)); render(hp, pdf)
    print("pages:", n, "| stranded headings left:", stranded(str(pdf)))
    from pypdf import PdfWriter
    w = PdfWriter(clone_from=str(pdf))
    w.add_metadata({'/Title': 'American Mahjong for Beginners!', '/Author': 'Claire V. Hollis',
                    '/Subject': 'Learn It Right. Play It Strong.'})
    w.write(str(pdf))
