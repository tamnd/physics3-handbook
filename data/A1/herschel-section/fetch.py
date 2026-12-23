"""Fetch Herschel's section of the Galaxy (Fig. 4 of Plate VIII of "On the Construction of the Heavens",
Philosophical Transactions 75, 1785) from a public-domain scan, and turn it into a small grid of ink, the outline of
the section, and the place of the Sun.

Sources, fetched on 2026-12-23:
1. The Internet Archive item paper-doi-10_1098_rstl_1785_0012 (the paper, 58 page images, scanned at 600 ppi): its
   metadata https://archive.org/metadata/paper-doi-10_1098_rstl_1785_0012 (checked for the title, the DOI, the
   licence URL of the Public Domain Mark and the 600 ppi), and the image of leaf 57, the whole of Plate VIII
   unfolded, https://archive.org/download/paper-doi-10_1098_rstl_1785_0012/page/n57.jpg (9617 x 5017 pixels, one
   band, SHA-256 checked).
2. The text of the paper, from the same item (_djvu.txt, the OCR), only to check that the sentence on the scale of
   the figure is there ("the diftance of Sirius is no more than the 80th part of an inch" reads in the OCR as
   "diftanceof Sirius is no more-than'the Both part of an inch").

What the script does (needs numpy and pillow):
- The plate is cut to the box of Fig. 4, x 2460 to 9180 and y 1300 to 3220 of the image (6720 x 1920 pixels). The
  corner of Fig. 3 that falls inside the box (x 7900 and up, y up to 1560) is set to white.
- Ink: i = 255 - L, with L the grey value of the scan (0 black to 255 white). The grid section-ink.csv is the mean
  of i over blocks of 10 x 10 pixels (pillow Image.reduce, rounded half up), 672 x 192, in the format of
  data/A1/jwst-images (row,first_col,hex). Grid pixel (I, J) covers x 2460 + 10 J to 2470 + 10 J and y 1300 + 10 I to
  1310 + 10 I of the plate.
- Outline: the ink grid is smoothed with the mean of 7 x 7 cells (pillow BoxBlur(3)); a cell with a mean of 28 or
  more is inside. The value 28 falls in the gap between the paper (0 to 12) and the field of dots (40 to 70). Holes
  (white cells that cannot be reached from the edge of the grid) are filled, and pieces of fewer than 50 cells are
  dropped. section-mask.csv gives the runs of inside cells: row, first_col, last_col.
- The Sun: Herschel drew it as a larger star near the middle ("the large star near the middle, representing our
  situation"). It is the darkest point of the ink smoothed with the mean of 13 x 13 pixels (BoxBlur(6)) within 80
  pixels of (6378, 2237), the place read off the plate by eye. The script checks that it is darker than every other
  point of that window more than 30 pixels from it.
- Sizes: the length of the section (the span in x of the outline) and its thickness on the column of the Sun (the
  span in y of the outline there), in pixels, in inches at 600 ppi, and in Herschel's unit, the distance of Sirius,
  at his scale of 1/80 inch (so 600 / 80 = 7.5 pixels of the scan, if the scan is at 600 ppi of the plate).

Run: python fetch.py  (needs numpy and pillow). The cache is $XDG_CACHE_HOME/physics3/herschel-section.
"""
import csv
import hashlib
import json
import os
import socket
import sys
import time
import urllib.error
import urllib.request

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "herschel-section")
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}
ITEM = "paper-doi-10_1098_rstl_1785_0012"
META = f"https://archive.org/metadata/{ITEM}"
PLATE = f"https://archive.org/download/{ITEM}/page/n57.jpg"
PLATE_SHA = "0fc05016cd9fe3dba2d78ca1b7b0ee5bab46329a604fe4184d06498aa5037d2c"
OCR = f"https://archive.org/download/{ITEM}/{ITEM}_djvu.txt"
SCALE_OCR = "diftanceof Sirius is no more-than'the Both part of an inch"
CROP = (2460, 1300, 9180, 3220)
FIG3 = (7900, 1300, 9180, 1560)          # the corner of Fig. 3 inside the box, set to white
B = 10
BLUR, INSIDE, MIN_PIECE = 3, 28, 50
SUN_GUESS, SUN_WIN, SUN_BLUR, SUN_CLEAR = (6378, 2237), 80, 6, 30
PPI, SIRIUS_IN = 600, 1 / 80

_getaddrinfo = socket.getaddrinfo
socket.getaddrinfo = lambda *a, **k: sorted(_getaddrinfo(*a, **k), key=lambda x: x[0] != socket.AF_INET)


def download(url: str) -> bytes:
    for attempt in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180) as r:
                return r.read()
        except (urllib.error.HTTPError, OSError):
            if attempt == 4:
                raise
        time.sleep(5 * (attempt + 1))
    raise OSError(url)


def get(url: str, name: str) -> bytes:
    path = os.path.join(RAW, name)
    if not os.path.exists(path):
        data = download(url)
        with open(path, "wb") as fh:
            fh.write(data)
    return open(path, "rb").read()


def fill_and_clean(mask: np.ndarray) -> np.ndarray:
    """Fill the holes of a mask (cells of 0 not reached from the edge) and drop pieces of fewer than MIN_PIECE
    cells (4-connected)."""
    h, w = mask.shape
    pad = Image.fromarray(np.pad(mask.astype(np.uint8) * 255, 1)).copy()   # a copy: fromarray may be read-only
    ImageDraw.floodfill(pad, (0, 0), 128)
    outside = np.asarray(pad)[1:-1, 1:-1] == 128
    filled = ~outside
    lab = np.zeros((h, w), dtype=int)
    keep = np.zeros((h, w), dtype=bool)
    n = 0
    for j0 in range(h):
        for i0 in range(w):
            if filled[j0, i0] and not lab[j0, i0]:
                n += 1
                stack, cells = [(j0, i0)], []
                lab[j0, i0] = n
                while stack:
                    j, i = stack.pop()
                    cells.append((j, i))
                    for dj, di in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        a, b = j + dj, i + di
                        if 0 <= a < h and 0 <= b < w and filled[a, b] and not lab[a, b]:
                            lab[a, b] = n
                            stack.append((a, b))
                if len(cells) >= MIN_PIECE:
                    for j, i in cells:
                        keep[j, i] = True
    return keep


def runs(mask: np.ndarray) -> list[tuple[int, int, int]]:
    out = []
    for j, row in enumerate(mask):
        i, w = 0, len(row)
        while i < w:
            if row[i]:
                e = i
                while e + 1 < w and row[e + 1]:
                    e += 1
                out.append((j, i, e))
                i = e + 1
            else:
                i += 1
    return out


def main() -> None:
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(EXTRACT, exist_ok=True)
    meta = json.loads(get(META, "metadata.json"))
    m = meta["metadata"]
    for key, want in (("title", "On the Construction of the Heavens. By William Herschel, Esq. F. R. S."),
                      ("licenseurl", "https://creativecommons.org/publicdomain/mark/1.0/"), ("ppi", "600"),
                      ("external-identifier", "urn:doi:10.1098/rstl.1785.0012"), ("pagerange", "213-266")):
        if m.get(key) != want:
            sys.exit(f"metadata {key}: {m.get(key)!r}, expected {want!r}")
    print("metadata: title, DOI, page range, licence (Public Domain Mark 1.0) and 600 ppi as expected")
    ocr = get(OCR, "djvu.txt").decode("utf-8", "replace")
    if SCALE_OCR not in ocr:
        sys.exit("the sentence on the scale is not in the OCR text")
    print("OCR: the sentence on the scale (1/80 inch for the distance of Sirius) is there")
    data = get(PLATE, "n57.jpg")
    got = hashlib.sha256(data).hexdigest()
    if got != PLATE_SHA:
        sys.exit(f"n57.jpg: SHA-256 {got}, expected {PLATE_SHA}")
    Image.MAX_IMAGE_PIXELS = None
    im = Image.open(os.path.join(RAW, "n57.jpg"))
    if im.size != (9617, 5017) or im.mode != "L":
        sys.exit(f"plate: {im.size} {im.mode}")
    im.paste(255, FIG3)
    ink = ImageChops.invert(im.crop(CROP))
    g = ink.reduce(B)
    a = np.asarray(g, dtype=int)
    h, w = a.shape
    blur = np.asarray(g.filter(ImageFilter.BoxBlur(BLUR)), dtype=int)
    mask = fill_and_clean(blur >= INSIDE)
    r = runs(mask)

    # the Sun, at full resolution
    x0, y0 = SUN_GUESS[0] - CROP[0] - SUN_WIN, SUN_GUESS[1] - CROP[1] - SUN_WIN
    win = np.asarray(ink.crop((x0, y0, x0 + 2 * SUN_WIN + 1, y0 + 2 * SUN_WIN + 1))
                     .filter(ImageFilter.BoxBlur(SUN_BLUR)), dtype=int)
    j, i = np.unravel_index(np.argmax(win), win.shape)
    yy, xx = np.mgrid[0:win.shape[0], 0:win.shape[1]]
    other = win[(xx - i) ** 2 + (yy - j) ** 2 > SUN_CLEAR ** 2].max()
    if not win[j, i] > other:
        sys.exit(f"the Sun is not the darkest point: {win[j, i]} against {other}")
    sx, sy = x0 + i + CROP[0], y0 + j + CROP[1]
    gx, gy = (sx - CROP[0]) / B, (sy - CROP[1]) / B           # in grid units (0 at the left and top edge)
    cols = np.nonzero(mask.any(axis=0))[0]
    col = int(gx)
    rows_sun = np.nonzero(mask[:, col])[0]
    length_px = (cols[-1] + 1 - cols[0]) * B
    thick_px = (rows_sun[-1] + 1 - rows_sun[0]) * B
    print(f"grid {w} x {h}; inside cells {int(mask.sum())}, runs {len(r)}; the Sun at plate ({sx}, {sy}), "
          f"smoothed ink {win[j, i]} against {other} elsewhere in the window")
    print(f"length {length_px} px, thickness at the Sun {thick_px} px; in Sirius units "
          f"{length_px / PPI / SIRIUS_IN:.0f} and {thick_px / PPI / SIRIUS_IN:.0f}")

    comment = (f"Herschel 1785, Plate VIII, Fig. 4, from the scan {ITEM} leaf 57 (archive.org, Public Domain Mark "
               f"1.0). Ink = 255 - grey, means of {B}x{B} blocks of the box x {CROP[0]} to {CROP[2] - 1}, y "
               f"{CROP[1]} to {CROP[3] - 1} of the plate image (the corner of Fig. 3, x >= {FIG3[0]} and y < "
               f"{FIG3[3]}, set to white); {w}x{h} pixels, {B} scan pixels = {B / PPI:.4f} inch at 600 ppi")
    out = []
    with open(os.path.join(EXTRACT, "section-ink.csv"), "w", newline="") as fh:
        fh.write(f"# {comment}\n")
        wr = csv.writer(fh, lineterminator="\n")
        wr.writerow(["row", "first_col", "hex"])
        for k, row in enumerate(a):
            wr.writerow([k, 0, "".join(f"{int(v):02x}" for v in row)])
    out.append("section-ink.csv")
    with open(os.path.join(EXTRACT, "section-mask.csv"), "w", newline="") as fh:
        wr = csv.writer(fh, lineterminator="\n")
        wr.writerow(["row", "first_col", "last_col"])
        wr.writerows(r)
    out.append("section-mask.csv")
    table = [
        ("grid_w", w, "cells"), ("grid_h", h, "cells"), ("block", B, "scan pixels a cell"),
        ("crop_x0", CROP[0], "scan pixel"), ("crop_y0", CROP[1], "scan pixel"),
        ("ppi", PPI, "scan pixels an inch (archive.org metadata)"),
        ("sirius_inch", "0.0125", "inch of the plate for the distance of Sirius (Herschel, p. 254)"),
        ("smooth_cells", 2 * BLUR + 1, "the side of the square mean for the outline"),
        ("inside_level", INSIDE, "smoothed ink at or above which a cell is inside"),
        ("sun_x_scan", sx, "scan pixel"), ("sun_y_scan", sy, "scan pixel"),
        ("sun_x_grid", f"{gx:.2f}", "grid units from the left edge"),
        ("sun_y_grid", f"{gy:.2f}", "grid units from the top edge"),
        ("left_col", int(cols[0]), "first column of the outline"), ("right_col", int(cols[-1]), "last column"),
        ("sun_col_top", int(rows_sun[0]), "first row of the outline on the column of the Sun"),
        ("sun_col_bottom", int(rows_sun[-1]), "last row of the outline on the column of the Sun"),
        ("sun_from_left", f"{(gx - cols[0]) / (cols[-1] + 1 - cols[0]):.3f}", "fraction of the length"),
        ("length_px", length_px, "scan pixels"), ("thickness_sun_px", thick_px, "scan pixels"),
        ("length_inch", f"{length_px / PPI:.2f}", "inch at 600 ppi"),
        ("thickness_sun_inch", f"{thick_px / PPI:.2f}", "inch at 600 ppi"),
        ("length_sirius", f"{length_px / PPI / SIRIUS_IN:.0f}", "distances of Sirius at 600 ppi"),
        ("thickness_sun_sirius", f"{thick_px / PPI / SIRIUS_IN:.0f}", "distances of Sirius at 600 ppi"),
    ]
    with open(os.path.join(EXTRACT, "section.csv"), "w", newline="") as fh:
        wr = csv.writer(fh, lineterminator="\n")
        wr.writerow(["quantity", "value", "unit"])
        wr.writerows(table)
    out.append("section.csv")
    sums = "".join(f"{hashlib.sha256(open(os.path.join(EXTRACT, p), 'rb').read()).hexdigest()}  extract/{p}\n"
                   for p in sorted(out))
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as fh:
        fh.write(sums)
    print(sums, end="")


if __name__ == "__main__":
    main()
