"""Convert a finished RGB PDF to CMYK PDF/X-3 with Ghostscript, keep the page boxes, and report total ink coverage.
usage: python3 prepress.py in.pdf out.pdf [--title "..."]"""
import sys, re, subprocess, pathlib, tempfile
import numpy as np
from PIL import Image
from pypdf import PdfReader, PdfWriter

GSLIB = pathlib.Path("/usr/share/ghostscript/10.02.1")
ICC = GSLIB / "iccprofiles" / "default_cmyk.icc"

def pdfx_def(title, tmp):
    src = (GSLIB / "lib" / "PDFX_def.ps").read_text()
    src = src.replace("/ICCProfile (ISO Coated sb.icc) def", f"/ICCProfile ({ICC}) def")
    src = src.replace("/Title (Title)", f"/Title ({title})")
    src = src.replace("/OutputConditionIdentifier (CGATS TR 001)", "/OutputConditionIdentifier (CGATS TR 001)")
    p = pathlib.Path(tmp) / "PDFX_def.ps"; p.write_text(src); return p

def convert(inp, out, title, black_text=True):
    with tempfile.TemporaryDirectory() as tmp:
        d = pdfx_def(title, tmp)
        subprocess.run(["gs", "-q", "-dPDFX", "-dBATCH", "-dNOPAUSE", "-dNOSAFER", "-sDEVICE=pdfwrite",
                        "-sColorConversionStrategy=CMYK", "-sProcessColorModel=DeviceCMYK", f"-sOutputICCProfile={ICC}",
                        "-dRenderIntent=1","-dEmbedAllFonts=true", "-dSubsetFonts=true",
                        "-dAutoRotatePages=/None", "-dPDFSETTINGS=/prepress", "-dHaveTransparency=false",
                        f"-sOutputFile={out}", str(d), str(inp)], check=True)
    if black_text:
        k_only(out)
    # keep the original page boxes
    src = PdfReader(str(inp)); w = PdfWriter(clone_from=str(out))
    for a, b in zip(src.pages, w.pages):
        for box in ("mediabox", "bleedbox", "trimbox"):
            setattr(b, box, getattr(a, box))
    w.write(str(out))

RICH_BLACK = re.compile(rb"0\.7[12]\d* 0\.6[78]\d* 0\.6[67]\d* 0\.88\d* ([kK])")

def k_only(pdf):
    """Pure RGB black comes out of the CMYK conversion as a 4-color rich black (~295%).
    Rewrite it as 100% K, so black text and rules print with one ink."""
    from pypdf.generic import NameObject, NumberObject
    w = PdfWriter(clone_from=str(pdf)); n = 0
    seen = set()
    def fix(obj):
        nonlocal n
        if id(obj) in seen: return
        seen.add(id(obj))
        data = obj.get_data()
        new, k = RICH_BLACK.subn(rb"0 0 0 1 \1", data)
        if k:
            n += k; obj.set_data(new)
        res = obj.get("/Resources")
        if res:
            for ref in res.get_object().get("/XObject", {}).values():
                x = ref.get_object()
                if x.get("/Subtype") == "/Form": fix(x)
    for page in w.pages:
        c = page.get_contents()
        if c is None: continue
        data = c.get_data()
        new, k = RICH_BLACK.subn(rb"0 0 0 1 \1", data)
        if k:
            n += k; c.set_data(new); page.replace_contents(c)
        for ref in page["/Resources"].get("/XObject", {}).values():
            x = ref.get_object()
            if x.get("/Subtype") == "/Form": fix(x)
    w.write(str(pdf))
    print("rich black -> K:", n)

def limit_tac(cmyk, limit=238):
    """Limit total ink (percent). Remove cyan first (keeps reds red, adds a little black to hold the depth),
    then black, then scale C/M/Y as a last resort."""
    a = cmyk.astype(np.float32) / 255 * 100
    C, M, Y, K = (a[..., i] for i in range(4))
    over = np.clip(a.sum(axis=2) - limit, 0, None)
    dc = np.minimum(C, over); C -= dc; K += dc * 0.5; over -= dc * 0.5
    K = np.minimum(K, 100)
    dk = np.minimum(K, np.clip(over, 0, None)); K -= dk; over -= dk
    cmy = C + M + Y
    f = np.where(cmy > 0, np.clip(1 - np.clip(over, 0, None) / np.maximum(cmy, 1e-6), 0, 1), 1)
    out = np.stack([C * f, M * f, Y * f, K], axis=2)
    return (out / 100 * 255).round().astype(np.uint8)

def replace_background(pdf, png, limit=228):
    """Swap the largest image in a converted PDF for a CMYK, ink-limited version of the source PNG."""
    from PIL import ImageCms
    import io
    from pypdf.generic import NameObject, NumberObject, ArrayObject
    rgb = Image.open(png).convert("RGB")
    xf = ImageCms.buildTransform(ImageCms.createProfile("sRGB"), ImageCms.getOpenProfile(str(ICC)), "RGB", "CMYK",
                                 renderingIntent=ImageCms.Intent.RELATIVE_COLORIMETRIC)
    cmyk = np.asarray(ImageCms.applyTransform(rgb, xf))
    lim = Image.fromarray(limit_tac(cmyk, limit), "CMYK")
    buf = io.BytesIO(); lim.save(buf, "JPEG", quality=94, subsampling=0, dpi=(300, 300))
    w = PdfWriter(clone_from=str(pdf))
    best = None
    for page in w.pages:
        for name, ref in page["/Resources"].get("/XObject", {}).items():
            o = ref.get_object()
            if o.get("/Subtype") == "/Image" and (best is None or o["/Width"] * o["/Height"] > best[0]):
                best = (o["/Width"] * o["/Height"], o)
    o = best[1]
    o._data = buf.getvalue()
    o[NameObject("/Length")] = NumberObject(len(o._data))
    o[NameObject("/Filter")] = NameObject("/DCTDecode")
    o[NameObject("/ColorSpace")] = NameObject("/DeviceCMYK")
    o[NameObject("/Width")] = NumberObject(lim.width); o[NameObject("/Height")] = NumberObject(lim.height)
    o[NameObject("/BitsPerComponent")] = NumberObject(8)
    # Pillow writes Adobe-style inverted CMYK JPEGs
    o[NameObject("/Decode")] = ArrayObject([NumberObject(x) for x in (1, 0, 1, 0, 1, 0, 1, 0)])
    for k in ("/DecodeParms", "/SMask"):
        if k in o: del o[k]
    w.write(str(pdf))

def tac(pdf, res=40):
    """Max total area coverage per page, in percent (99.9th percentile, to ignore anti-aliasing)."""
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["gs", "-q", "-dBATCH", "-dNOPAUSE", "-sDEVICE=tiff32nc", f"-r{res}",
                        f"-sOutputFile={tmp}/p%04d.tif", str(pdf)], check=True)
        out = []
        for f in sorted(pathlib.Path(tmp).glob("p*.tif")):
            a = np.asarray(Image.open(f)).astype(np.uint16).sum(axis=2) / 255 * 100
            out.append(float(np.percentile(a, 99.9)))
        return out

if __name__ == "__main__":
    inp, out = sys.argv[1], sys.argv[2]
    title = sys.argv[sys.argv.index("--title") + 1] if "--title" in sys.argv else "American Mahjong for Beginners"
    convert(inp, out, title, black_text="--no-black-text" not in sys.argv)
    if "--bg" in sys.argv:
        replace_background(out, sys.argv[sys.argv.index("--bg") + 1])
    t = tac(out)
    worst = sorted(range(len(t)), key=lambda i: -t[i])[:5]
    print("max TAC %.0f%% | worst pages:" % max(t), [(i + 1, round(t[i])) for i in worst])
