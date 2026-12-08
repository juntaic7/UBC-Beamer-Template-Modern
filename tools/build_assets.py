#!/usr/bin/env python3
"""Rebuild the logo files in assets/ from UBC's official design packages.

The official publication bar / publication tab PDFs are CMYK print files.
On screen a CMYK blue never matches an RGB slide background, so this script
re-emits the *unchanged vector outlines* with the official RGB values
(UBC Blue = R0 G33 B69 = #002145, white = #FFFFFF) and nothing else:
no path of the logo artwork is moved, scaled or redrawn.

  bar  -> assets/ubc-bar-{blue,white}.pdf              publication bar, intact
  tab  -> assets/ubc-tab-{top,bottom}-{blue,white}.pdf publication tab, intact
  tab  -> assets/ubc-crest-{blue,white}.pdf            the crest inside the tab,
                                                       without its background box
  pptx -> assets/ubc-signature-{white,blue}.png        Full Signature artwork that
                                                       ships in UBC's PowerPoint
                                                       template (the blue one is
                                                       set to #002145)

Usage:
  python3 tools/build_assets.py BAR_PACKAGE_DIR TAB_PACKAGE_DIR TEMPLATE.pptx

Needs pikepdf, pillow, numpy, and pdftoppm (poppler) on PATH.
If you have the official RGB logo files from https://brand.ubc.ca, you can
simply drop them into assets/ under the same file names instead.
"""
import io
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

import numpy as np
import pikepdf
from PIL import Image

OUT = Path(__file__).resolve().parent.parent / "assets"
BLUE = "0 0.12941 0.27059 rg"      # 0/255, 33/255, 69/255
WHITE = "1 1 1 rg"
NUM = r"[-+]?\d*\.?\d+"
COLOUR_OP = re.compile(rf"(?:{NUM}\s+){{4}}k\b|/CS\d+\s+cs\s+{NUM}\s+scn\b")
BOX_FILL = re.compile(rf"{NUM}\s+{NUM}\s+{NUM}\s+{NUM}\s+re\s+f\s*")


def stream_of(path):
    """Return (content stream, [x0, y0, x1, y1]) of the first page."""
    with pikepdf.open(path) as pdf:
        page = pdf.pages[0]
        box = [float(v) for v in page.MediaBox]
        c = page.Contents
        data = (b"\n".join(s.read_bytes() for s in c)
                if isinstance(c, pikepdf.Array) else c.read_bytes())
    return data.decode("latin1"), box


def clean(s):
    """Drop optional-content markers and print-only graphics states."""
    s = re.sub(r"/OC\s+/MC\d+\s+BDC\s*", "", s)
    s = re.sub(r"\bEMC\s*", "", s)
    s = re.sub(r"/GS\d+\s+gs\s*", "", s)
    return s


def recolour(s, box_rgb, logo_rgb):
    """The first colour operator paints the box, the second paints the logo."""
    found = COLOUR_OP.findall(s)
    if len(found) != 2:
        raise SystemExit(f"expected 2 colour operators, found {found}")
    it = iter([box_rgb, logo_rgb])
    return COLOUR_OP.sub(lambda m: next(it), s)


def write_pdf(path, content, w, h):
    pdf = pikepdf.new()
    pdf.add_blank_page(page_size=(round(float(w), 3), round(float(h), 3)))
    pdf.pages[0].Contents = pdf.make_stream(content.encode("latin1"))
    pdf.docinfo["/Title"] = Path(path).name
    pdf.docinfo["/Subject"] = ("UBC logo artwork (c) The University of British "
                               "Columbia. RGB screen version of the official file.")
    pdf.save(path, compress_streams=True, deterministic_id=True)


def ink_bbox(pdf_path, dpi=1200):
    """Bounding box (PDF points, origin bottom-left) of everything not white."""
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["pdftoppm", "-r", str(dpi), "-png", "-singlefile",
                        str(pdf_path), f"{tmp}/p"], check=True,
                       stderr=subprocess.DEVNULL)
        a = np.array(Image.open(f"{tmp}/p.png").convert("L")) < 250
    ys, xs = np.where(a.any(1))[0], np.where(a.any(0))[0]
    k = 72.0 / dpi
    height = a.shape[0] * k
    return (float(xs.min() * k), float(height - (ys.max() + 1) * k),
            float((xs.max() + 1) * k), float(height - ys.min() * k))


def find(root, pattern):
    hits = sorted(p for p in Path(root).rglob(pattern) if "__MACOSX" not in p.parts)
    if not hits:
        raise SystemExit(f"{pattern} not found under {root}")
    return hits[0]


def main(bar_dir, tab_dir, pptx):
    OUT.mkdir(exist_ok=True)

    # --- publication bar: blue, and white ("reverse") -------------------------
    s, (_, _, w, h) = stream_of(find(bar_dir, "non_bleed/**/*Bar_Blue282CMYK.pdf"))
    s = clean(s)
    write_pdf(OUT / "ubc-bar-blue.pdf", recolour(s, BLUE, WHITE), w, h)
    write_pdf(OUT / "ubc-bar-white.pdf", recolour(s, WHITE, BLUE), w, h)

    # --- publication tab: top / bottom placement, blue / white ----------------
    for pos, tag in (("top", "_t_"), ("bottom", "_b_")):
        s, (_, _, w, h) = stream_of(find(tab_dir, f"*cmyk{tag}blue282.pdf"))
        s = clean(s)
        write_pdf(OUT / f"ubc-tab-{pos}-blue.pdf", recolour(s, BLUE, WHITE), w, h)
        write_pdf(OUT / f"ubc-tab-{pos}-white.pdf", recolour(s, WHITE, BLUE), w, h)

    # --- crest on its own: the tab artwork minus its background box -----------
    s, (_, _, w, h) = stream_of(find(tab_dir, "*cmyk_t_blue282.pdf"))
    s = clean(s)
    if len(BOX_FILL.findall(s)) != 1:
        raise SystemExit("could not isolate the tab background box")
    with tempfile.TemporaryDirectory() as tmp:          # measure the crest only
        probe = Path(tmp) / "probe.pdf"
        write_pdf(probe, recolour(s, WHITE, "0 0 0 rg"), w, h)
        x0, y0, x1, y1 = ink_bbox(probe)
    pad = 0.25
    x0, y0, x1, y1 = x0 - pad, y0 - pad, x1 + pad, y1 + pad
    shift = f"q\n1 0 0 1 {-x0:.4f} {-y0:.4f} cm\n"
    for name, rgb in (("blue", BLUE), ("white", WHITE)):
        body = BOX_FILL.sub("", recolour(s, "", rgb), count=1)
        write_pdf(OUT / f"ubc-crest-{name}.pdf", shift + body + "\nQ\n",
                  x1 - x0, y1 - y0)

    # --- Full Signature bitmaps from the official PowerPoint template ---------
    with zipfile.ZipFile(pptx) as z:
        imgs = [Image.open(io.BytesIO(z.read(n))).convert("RGBA")
                for n in sorted(z.namelist())
                if n.startswith("ppt/media/") and n.lower().endswith(".png")]
    for im in imgs:
        if not (im.width > 5 * im.height and im.width > 900):
            continue                                    # not a signature
        a = np.array(im)
        if a[a[..., 3] > 200][:, :3].mean() > 200:      # white artwork: as is
            im.save(OUT / "ubc-signature-white.png", optimize=True)
        else:                                           # blue artwork: #002145
            a[..., 0], a[..., 1], a[..., 2] = 0, 33, 69
            Image.fromarray(a).save(OUT / "ubc-signature-blue.png", optimize=True)

    for p in sorted(OUT.iterdir()):
        print(f"{p.stat().st_size:8d}  {p.name}")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        raise SystemExit(__doc__)
    main(*sys.argv[1:])
