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

def convert(inp, out, title):
    with tempfile.TemporaryDirectory() as tmp:
        d = pdfx_def(title, tmp)
        subprocess.run(["gs", "-q", "-dPDFX", "-dBATCH", "-dNOPAUSE", "-dNOSAFER", "-sDEVICE=pdfwrite",
                        "-sColorConversionStrategy=CMYK", "-sProcessColorModel=DeviceCMYK", f"-sOutputICCProfile={ICC}",
                        "-dRenderIntent=1", "-dBlackText", "-dEmbedAllFonts=true", "-dSubsetFonts=true",
                        "-dAutoRotatePages=/None", "-dPDFSETTINGS=/prepress", "-dHaveTransparency=false",
                        f"-sOutputFile={out}", str(d), str(inp)], check=True)
    # keep the original page boxes
    src = PdfReader(str(inp)); w = PdfWriter(clone_from=str(out))
    for a, b in zip(src.pages, w.pages):
        for box in ("mediabox", "bleedbox", "trimbox"):
            setattr(b, box, getattr(a, box))
    w.write(str(out))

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
    convert(inp, out, title)
    t = tac(out)
    worst = sorted(range(len(t)), key=lambda i: -t[i])[:5]
    print("max TAC %.0f%% | worst pages:" % max(t), [(i + 1, round(t[i])) for i in worst])
