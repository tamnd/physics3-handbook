"""Fetch the pictures of the Milky Way for A1 Chapter 10 and turn them into small grey grids: a photograph of the
Milky Way over the ESO Paranal Observatory with a person on a staircase (potw2509a), the whole sky in visible light
in galactic coordinates (eso0932a), the whole sky at 2.2 microns from COBE DIRBE put on the same grid, and the dark
cloud Barnard 68 in visible light (VLT FORS1, eso0102a) and in the near infrared (NTT SOFI, eso9934a).

Sources, fetched on 2026-12-23:
1. The ESO image pages https://www.eso.org/public/images/<id>/ for potw2509a, eso0932a, eso0102a and eso9934a, and
   the ESO copyright page https://www.eso.org/public/outreach/copyright/ (to check that the credit line, the facts
   quoted in CITATION.md and the licence sentences quoted in LICENSE.md are on them).
2. The "large" JPEG of each ESO image, https://cdn.eso.org/images/large/<id>.jpg. Their SHA-256 is checked. The
   credit line is read from the AVM metadata of the file (photoshop:Credit), and for the two Barnard 68 images the
   world coordinates (reference value and pixel, scale, rotation).
3. COBE DIRBE, the Zodi-Subtracted Mission Average (ZSMA) map of band 2A (2.2 microns), and the table of the pixel
   coordinates, from LAMBDA (NASA GSFC):
   https://lambda.gsfc.nasa.gov/data/cobe/dirbe/zsma/DIRBE_BAND2A_ZSMA.FITS and
   https://lambda.gsfc.nasa.gov/data/cobe/dirbe/ancil/skyinfo/DIRBE_SKYMAP_INFO.FITS, SHA-256 checked. The
   SkyView survey page https://skyview.gsfc.nasa.gov/current/cgi/survey.pl (section COBEZSMA) is read for the
   copyright, the resolution and the pixel scale, and the NASA media page
   https://www.nasa.gov/nasa-brand-center/images-and-media/ for the sentences quoted in LICENSE.md.
4. The Bright Star Catalogue, 5th edition (VizieR V/50/catalog, the CfA mirror first, then CDS): the stars of
   V < 3 with their galactic coordinates, to find the projection of eso0932a.

What the script does (needs numpy and pillow):
- Grey value: the luma of pillow, L = 0.299 R + 0.587 G + 0.114 B (0 to 255), of a picture made for show.
- Grids: the mean of each block of b x b pixels, rounded half up (pillow Image.reduce); the pixels left over at the
  right and bottom are dropped.
  Grid pixel (I, J) (row I, column J, from the top left) has its centre at x = b J + (b - 1) / 2, y = b I + (b - 1) /
  2 of the source (pixel centres at integers). Format as in data/A1/jwst-images: a comment line (#), then
  row,first_col,hex, two hex digits per pixel.
- potw2509a: b = 24, grey and the red, green and blue channels.
- eso0932a: the page says the projection puts the Galactic plane across the middle. The projection is measured:
  the grey image is filtered (mean of 5 x 5 minus mean of 25 x 25 pixels, pillow BoxBlur), the BSC stars of V < 3 and |b| < 80 are put
  where a plate carree map with l = 0 at the centre would put them, the shift (to 2 pixels, up to 100) that puts
  the most light under them is taken, each star is looked for within 15 pixels of its place, and an affine map from
  (l', b) to (x, y) is fitted, l' = l in (-180, 180]. Stars more than 3 times the median distance (and more than 1
  pixel) are dropped and the fit is done again until nothing changes. A place with x > W - 0.5 is taken with
  l' + 360 (the left edge of the image is near l = 183). b = 20 gives the 300 x 150 grid. sky-axes.csv gives l for
  each column (on the row of b = 0) and b for each row (on the column of l = 0) from the fit.
- DIRBE: the pixels with Resid > -16375 (smaller values are flags) are put through the same map, and the mean of
  the intensities in each cell of the 300 x 150 grid is taken. A cell that gets no pixel (near the poles, where the
  cells are small) takes the pixel nearest on the sphere to its centre (with b clipped to -90 to 90). The grey value
  is g = 255 (log10 I - lo) / (hi - lo), rounded and clipped to 0 to 255, with lo and hi the 1st and 99.9th
  percentile of log10 I over the cells (rounded to 3 decimals); so I = 10^(lo + g (hi - lo) / 255) MJy/sr.
- Barnard 68: eso0102a with b = 21 (the whole field); eso9934a with b = 15 (3000 x 3000 pixels, the last 8 rows
  dropped); and a cut of eso0102a of 3000 x 3000 pixels around the place of the centre of the eso9934a grid (from
  the AVM of both files), with b = 15, so that the two grids show nearly the same field at nearly the same scale.
  The shift between the two is measured by cross correlation (each grid minus its mean of 9 x 9 pixels).

Run: python fetch.py  (needs numpy and pillow). The cache is $XDG_CACHE_HOME/physics3/milky-way-images.
"""
import csv
import hashlib
import html
import math
import os
import re
import socket
import sys
import time
import urllib.error
import urllib.request

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "milky-way-images")
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}
VIZIER = ["https://vizier.cfa.harvard.edu/viz-bin/asu-tsv", "https://vizier.cds.unistra.fr/viz-bin/asu-tsv"]
BSC_Q = "-source=V/50/catalog&-out=HR,GLON,GLAT,Vmag&Vmag=%3C3&-out.max=1000&-sort=Vmag"
CC = "CC BY 4.0"
ESO_PAGE = "https://www.eso.org/public/images/{}/"
ESO_JPG = "https://cdn.eso.org/images/large/{}.jpg"
IMAGES = {
    "potw2509a": dict(sha="7120b4a4a9dc7c74585ae74290b77845d4c4f177aa6589b0cc6651e278de2346", date="2025-03-03",
                      facts=["From the stairs to the stars", "Release date: 3 March 2025",
                             "Size: 6000 x 3934 px", "the top of the staircase at ESO\u2019s Paranal Observatory",
                             "The bright yellow beams are the VLT\u2019s laser guide stars"]),
    "eso0932a": dict(sha="60400c92c54b7c1bd12299c69e83b16e5b6256e7dabacc478c021758ecd28179", date="2009-09-14",
                     facts=["The Milky Way panorama", "Release date: 14 September 2009", "Size: 6000 x 3000 px",
                            "This magnificent 360-degree panoramic image, covering the entire southern and northern "
                            "celestial sphere",
                            "with the Galactic Plane running horizontally through the image",
                            "For copyright reasons, we cannot provide here the full 800-million-pixel original "
                            "image, which can be requested from Serge Brunier",
                            "The high resolution image provided here contains 18 million pixels."]),
    "eso0102a": dict(sha="97f8bf6af6e0682e9b88f9503957b6a46078170d00e9ae4cab054b764d0a2c3f", date="2001-01-10",
                     facts=["How to become a star", "Release date: 10 January 2001", "Size: 4193 x 4193 px",
                            "It was obtained with the 8.2-m VLT ANTU telescope and the multimode FORS1 instrument in "
                            "March 1999.",
                            "Field of view: 6.83 x 6.83 arcminutes", "Orientation: North is 0.1\u00b0 right of vertical",
                            "Position (RA): 17 22 38.23", "Position (Dec): -23\u00b0 49' 34.19\"",
                            "Optical B 440 nm", "Optical V 557 nm", "Infrared I 768 nm"]),
    "eso9934a": dict(sha="b1dfa84ae560cd2524799e4094695d41cab90c14573dd1f7d13f14d26f7dc55b", date="1999-07-02",
                     facts=["Looking through the Dark Cloud B68", "Release date: 2 July 1999", "Size: 3000 x 3008 px",
                            "obtained on March 8-9, 1999, with the SOFI instrument at the ESO 3.5-m New Technology "
                            "Telescope (NTT) at La Silla",
                            "The sky field measures about 4.9 x 4.9 arcmin 2 (1024x1024 pixels).",
                            "The pixel size is 0.29/arcsec. North is up and East is left.",
                            "Field of view: 4.87 x 4.89 arcminutes", "Orientation: North is 0.1\u00b0 left of vertical",
                            "Position (RA): 17 22 38.21", "Position (Dec): -23\u00b0 49' 34.93\""]),
}
DIRBE = [("https://lambda.gsfc.nasa.gov/data/cobe/dirbe/zsma/DIRBE_BAND2A_ZSMA.FITS", "DIRBE_BAND2A_ZSMA.FITS",
          "7c4340c7345a7476c94e060c9ceffd9061492607aa0f3bd6cc6b2657d0e84ea8"),
         ("https://lambda.gsfc.nasa.gov/data/cobe/dirbe/ancil/skyinfo/DIRBE_SKYMAP_INFO.FITS",
          "DIRBE_SKYMAP_INFO.FITS", "391a2f839e67c8b074c1666eeb29928c7dcfcaab5b12a10be1dedae75bb67cc4")]
SKYVIEW = "https://skyview.gsfc.nasa.gov/current/cgi/survey.pl"
SKYVIEW_FACTS = ["Provenance COBE Team", "Copyright Public Domain", "Scale 0.32 deg/pix", "Units MJy/sr",
                 "Resolution ca. .75 deg", "Band 2 - 2.2 \u00b5m"]
COPYRIGHT = [
    ("https://www.eso.org/public/outreach/copyright/", "copyright-eso.html", [
        "are licensed under a Creative Commons Attribution 4.0 International License , and may on a non-exclusive "
        "basis be reproduced without fee provided the credit is clear and visible.",
        "The license allows to modify ESO material, provided that you indicate what those modifications are."]),
    ("https://www.nasa.gov/nasa-brand-center/images-and-media/", "nasa-media.html", [
        "generally are not subject to copyright in the United States.",
        "You may use this material for educational or informational purposes, including photo collections, "
        "textbooks, public exhibits, computer graphical simulations and Internet Web pages."]),
]

# Where IPv6 does not work, urllib waits for its time-out before it tries IPv4. So try IPv4 first.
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


def get(urls: list[str], name: str) -> bytes:
    path = os.path.join(RAW, name)
    if not os.path.exists(path):
        for url in urls:
            try:
                data = download(url)
                break
            except OSError:
                continue
        else:
            sys.exit(f"no answer for {name}")
        with open(path, "wb") as fh:
            fh.write(data)
    return open(path, "rb").read()


def text(page: bytes) -> str:
    t = page.decode("utf-8", "replace")
    t = re.sub(r"(?s)<(script|style|svg)[^>]*>.*?</\1>", " ", t)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]*>", " ", t)))


def must_have(t: str, quotes: list[str], where: str) -> None:
    for q in quotes:
        if q not in t:
            sys.exit(f"{where}: not found: {q[:70]}")
    print(f"{where}: the {len(quotes)} quoted pieces are on the page")


def checked(data: bytes, sha: str, name: str) -> None:
    got = hashlib.sha256(data).hexdigest()
    if got != sha:
        sys.exit(f"{name}: SHA-256 {got}, expected {sha}")


def xmp(data: bytes) -> str:
    i = data.find(b"<x:xmpmeta")
    j = data.find(b"</x:xmpmeta>", i)
    if i < 0 or j < 0:
        sys.exit("no XMP in the image")
    return data[i:j].decode("utf-8", "replace")


def xmp_attr(x: str, key: str) -> str | None:
    m = re.search(r'%s="([^"]*)"' % re.escape(key), x)
    return html.unescape(m.group(1)) if m else None


def xmp_seq(x: str, key: str) -> list[float] | None:
    m = re.search(r"<%s>(.*?)</%s>" % (re.escape(key), re.escape(key)), x, re.S)
    return [float(v) for v in re.findall(r"<rdf:li[^>]*>([^<]*)</rdf:li>", m.group(1))] if m else None


def grid(im: Image.Image, b: int, crop: tuple | None = None) -> np.ndarray:
    """Means of b x b blocks of a one-band image (pillow reduce, rounded half up), over the crop box (x0, y0, x1, y1)
    or over the whole image less the pixels left over at the right and bottom."""
    if crop is None:
        crop = (0, 0, im.size[0] // b * b, im.size[1] // b * b)
    if (crop[2] - crop[0]) % b or (crop[3] - crop[1]) % b:
        sys.exit(f"crop {crop} is not a multiple of {b}")
    return np.asarray(im.crop(crop).reduce(b), dtype=int)


def write_grid(path: str, img: np.ndarray, comment: str) -> None:
    with open(path, "w", newline="") as fh:
        fh.write(f"# {comment}\n")
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["row", "first_col", "hex"])
        for i, row in enumerate(img):
            w.writerow([i, 0, "".join(f"{int(v):02x}" for v in row)])


def write_table(name: str, table: list[dict], out: list[str]) -> None:
    with open(os.path.join(EXTRACT, name), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(table[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(table)
    out.append(name)


def to_grid(x: float, b: int) -> float:
    return (x - (b - 1) / 2) / b


def f(v: float, n: int) -> str:
    return f"{v:.{n}f}"


def box(a: np.ndarray, k: int) -> np.ndarray:
    """Mean over (2k + 1) x (2k + 1) pixels of a small array; 0 within k of the edge."""
    c = np.zeros((a.shape[0] + 1, a.shape[1] + 1))
    c[1:, 1:] = np.cumsum(np.cumsum(a, 0), 1)
    o = np.zeros_like(a)
    n = 2 * k + 1
    o[k:-k, k:-k] = (c[n:, n:] - c[:-n, n:] - c[n:, :-n] + c[:-n, :-n]) / n ** 2
    return o


def star_filter(grey: Image.Image) -> np.ndarray:
    """The grey image as the mean of 5 x 5 pixels minus the mean of 25 x 25 (pillow BoxBlur, rounded to whole grey
    levels), as int16. Pillow keeps the memory small on a busy server."""
    from PIL import ImageFilter
    a = np.asarray(grey.filter(ImageFilter.BoxBlur(2)), dtype=np.int16)
    return a - np.asarray(grey.filter(ImageFilter.BoxBlur(12)), dtype=np.int16)


def image(key: str) -> tuple[bytes, str, Image.Image]:
    spec = IMAGES[key]
    data = get([ESO_JPG.format(key)], key + ".jpg")
    checked(data, spec["sha"], key + ".jpg")
    page = text(get([ESO_PAGE.format(key)], key + ".html"))
    credit = xmp_attr(xmp(data), "photoshop:Credit")
    if not credit or f"Credit: {credit}" not in page:
        sys.exit(f"{key}: the credit of the file is not on the page")
    must_have(page, spec["facts"], ESO_PAGE.format(key))
    return data, credit, Image.open(os.path.join(RAW, key + ".jpg"))


def row(file: str, key: str, im: Image.Image, crop: tuple, b: int, g: np.ndarray, credit: str, licence: str,
        what: str, sx: str, sy: str, unit: str, north: str, scale_from: str, note: str) -> dict:
    return dict(file=file, image_id=key, page=ESO_PAGE.format(key), source_url=ESO_JPG.format(key),
                source_size=f"{im.size[0]}x{im.size[1]}", crop_box=" ".join(map(str, crop)), block=b,
                grid_w=g.shape[1], grid_h=g.shape[0], values=what, credit=credit, licence=licence,
                date=IMAGES[key]["date"] if key in IMAGES else "", scale_x=sx, scale_y=sy, scale_unit=unit,
                north_deg=north, scale_from=scale_from, note=note)


def opening(out: list[str], rows: list[dict]) -> None:
    key, b = "potw2509a", 24
    _, credit, im = image(key)
    w, h = im.size
    crop = (0, 0, w // b * b, h // b * b)
    bands = im.convert("RGB").split()
    for suffix, band, what in [("", im.convert("L"), "grey (pillow luma)")] + [
            (f"-{n}", bands[i], f"{n} channel") for i, n in enumerate(["red", "green", "blue"])]:
        g = grid(band, b, crop)
        name = f"opening-{key}{suffix}.csv"
        write_grid(os.path.join(EXTRACT, name), g,
                   f"Credit: {credit}. {key}, {ESO_PAGE.format(key)}, {CC}. Large JPEG {w}x{h}, {what}, means of "
                   f"{b}x{b} blocks, {g.shape[1]}x{g.shape[0]} pixels. A photograph (wide angle lens), no sky scale")
        out.append(name)
        rows.append(row(name, key, im, crop, b, g, credit, CC, what, "", "", "", "",
                        "not stated (a photograph from the ground, no coordinates in the file)",
                        "the Milky Way over a staircase to the Auxiliary Telescopes at Paranal, with laser guide "
                        "stars"))
    print(f"{key}: {w}x{h}, grid {g.shape[1]}x{g.shape[0]}")


def bsc() -> np.ndarray:
    raw = get([base + "?" + BSC_Q for base in VIZIER], "bsc-v3.tsv").decode("utf-8", "replace")
    st = []
    for line in raw.splitlines():
        p = [v.strip() for v in line.split("\t")]
        if len(p) == 4 and p[0].isdigit() and all(p[1:]):
            st.append((int(p[0]), float(p[1]), float(p[2]), float(p[3])))
    if len(st) < 150:
        sys.exit(f"BSC: only {len(st)} stars")
    return np.array(st)


def sky_fit(grey: Image.Image, st: np.ndarray) -> tuple[np.ndarray, np.ndarray, list]:
    w, h = grey.size
    s = star_filter(grey)
    lp = np.where(st[:, 1] > 180, st[:, 1] - 360, st[:, 1])
    x0 = (180 - lp) / 360 * w - 0.5
    y0 = (90 - st[:, 2]) / 180 * h - 0.5
    ok = np.abs(st[:, 2]) < 80
    best = None
    for dx in range(-100, 101, 2):
        for dy in range(-100, 101, 2):
            xi = np.clip(np.rint(x0 + dx).astype(int), 0, w - 1)
            yi = np.clip(np.rint(y0 + dy).astype(int), 0, h - 1)
            v = float(s[yi[ok], xi[ok]].astype(float).sum())
            if best is None or v > best[0]:
                best = (v, dx, dy)
    _, dx, dy = best
    meas = []
    r = 15
    for i in np.nonzero(ok)[0]:
        xi, yi = int(round(x0[i] + dx)), int(round(y0[i] + dy))
        if not (r + 3 <= xi < w - r - 3 and r + 3 <= yi < h - r - 3):
            continue
        sub = s[yi - r:yi + r + 1, xi - r:xi + r + 1]
        q = np.unravel_index(int(np.argmax(sub)), sub.shape)
        meas.append((st[i, 0], st[i, 3], st[i, 1], st[i, 2], lp[i], xi - r + int(q[1]), yi - r + int(q[0])))
    m = np.array(meas)
    a = np.column_stack([np.ones(len(m)), m[:, 4], m[:, 3]])
    keep = np.ones(len(m), bool)
    for _ in range(50):
        coef = np.linalg.lstsq(a[keep], m[keep][:, 5:7], rcond=None)[0]
        res = np.hypot(*(m[:, 5:7] - a @ coef).T)
        new = res <= max(3 * float(np.median(res[keep])), 1.0)
        if (new == keep).all():
            break
        keep = new
    print(f"eso0932a: shift ({dx}, {dy}), {int(keep.sum())} of {len(m)} BSC stars in the fit, rms "
          f"{math.sqrt(float(np.mean(res[keep] ** 2))):.2f} px")
    return coef, keep, [m, res]


def lb_to_xy(coef: np.ndarray, l: np.ndarray, b: np.ndarray, w: int) -> tuple[np.ndarray, np.ndarray]:
    lp = np.where(l > 180, l - 360, l)
    x = coef[0, 0] + coef[1, 0] * lp + coef[2, 0] * b
    lp = np.where(x > w - 0.5, lp + 360, lp)
    x = coef[0, 0] + coef[1, 0] * lp + coef[2, 0] * b
    y = coef[0, 1] + coef[1, 1] * lp + coef[2, 1] * b
    return x, y


def xy_to_lb(coef: np.ndarray, x: np.ndarray, y: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    m = coef[1:].T
    p = np.linalg.solve(m, np.vstack([np.ravel(x) - coef[0, 0], np.ravel(y) - coef[0, 1]]))
    return p[0].reshape(np.shape(x)), p[1].reshape(np.shape(x))


def hdus(data: bytes) -> list[tuple[dict, bytes]]:
    pos, out = 0, []
    while pos + 2880 <= len(data):
        k, h = pos, {}
        while True:
            c = data[k:k + 80].decode("ascii", "replace")
            k += 80
            if c[:8].strip() == "END":
                break
            if c[8:10] == "= ":
                s = c[10:].strip()
                h.setdefault(c[:8].strip(), s.split("'")[1].strip() if s.startswith("'") else s.split("/")[0].strip())
        hlen = -(-(k - pos) // 2880) * 2880
        n = int(h.get("NAXIS", 0))
        size = abs(int(h["BITPIX"])) // 8 * int(np.prod([int(h[f"NAXIS{i}"]) for i in range(1, n + 1)])) if n else 0
        size += int(h.get("PCOUNT", 0))
        out.append((h, data[pos + hlen:pos + hlen + size]))
        pos += hlen + -(-size // 2880) * 2880
    return out


def bintable(h: dict, d: bytes) -> np.ndarray:
    kinds = {"J": ">i4", "E": ">f4", "B": "u1", "I": ">i2", "D": ">f8"}
    fields = []
    for i in range(1, int(h["TFIELDS"]) + 1):
        form = h[f"TFORM{i}"].strip()
        if form[:-1] not in ("", "1") or form[-1] not in kinds:
            sys.exit(f"FITS column {h[f'TTYPE{i}']}: form {form} not handled")
        fields.append((h[f"TTYPE{i}"].strip(), kinds[form[-1]]))
    dt = np.dtype(fields)
    if dt.itemsize != int(h["NAXIS1"]):
        sys.exit("FITS row size does not match")
    return np.frombuffer(d, dtype=dt, count=int(h["NAXIS2"]))


def dirbe(coef: np.ndarray, w: int, h: int, b: int) -> tuple[np.ndarray, dict]:
    raw = []
    for url, name, sha in DIRBE:
        data = get([url], name)
        checked(data, sha, name)
        raw.append(hdus(data))
    head0, (head1, d1) = raw[0][0][0], raw[0][1]
    if head0.get("WAVE2") != "2.2 microns" or head0.get("PRODUCT") != "B2A_ZSMA" or head1.get("TUNIT2") != "MJy/sr":
        sys.exit("DIRBE: not the band 2A ZSMA map in MJy/sr")
    zs = bintable(head1, d1)
    info = [(hh, dd) for hh, dd in raw[1] if hh.get("XTENSION") == "BINTABLE"]
    if len(info) != 1:
        sys.exit("DIRBE: no single table in SKYMAP_INFO")
    pc = bintable(*info[0])
    if not (np.array_equal(zs["Pixel_no"], np.arange(len(zs))) and np.array_equal(pc["QSPIXEL"], np.arange(len(pc)))):
        sys.exit("DIRBE: pixel numbers are not 0 to N - 1 in order")
    gl = pc["GLON-CSC"].astype(float)
    gb = pc["GLAT-CSC"].astype(float)
    val = zs["Resid"].astype(float)
    good = val > -16375
    x, y = lb_to_xy(coef, gl, gb, w)
    jj = np.floor((x + 0.5) / b).astype(int)
    ii = np.floor((y + 0.5) / b).astype(int)
    gw, gh = w // b, h // b
    inside = good & (jj >= 0) & (jj < gw) & (ii >= 0) & (ii < gh)
    cell = ii[inside] * gw + jj[inside]
    s = np.bincount(cell, weights=val[inside], minlength=gw * gh)
    n = np.bincount(cell, minlength=gw * gh)
    mean = np.where(n > 0, s / np.maximum(n, 1), np.nan)
    empty = np.nonzero(n == 0)[0]
    vec = np.column_stack([np.cos(np.radians(gb)) * np.cos(np.radians(gl)),
                           np.cos(np.radians(gb)) * np.sin(np.radians(gl)), np.sin(np.radians(gb))])[good]
    gv = val[good]
    if len(empty):
        ci, cj = np.divmod(empty, gw)
        el, eb = xy_to_lb(coef, cj * b + (b - 1) / 2, ci * b + (b - 1) / 2)
        eb = np.clip(eb, -90, 90)
        for k, (l0, b0) in enumerate(zip(el, eb)):
            u = np.array([math.cos(math.radians(b0)) * math.cos(math.radians(l0)),
                          math.cos(math.radians(b0)) * math.sin(math.radians(l0)), math.sin(math.radians(b0))])
            mean[empty[k]] = gv[int(np.argmax(vec @ u))]
    mean = mean.reshape(gh, gw)
    pos = mean > 0
    logi = np.log10(np.where(pos, mean, np.nan))
    lo = round(float(np.nanpercentile(logi, 1)), 3)
    hi = round(float(np.nanpercentile(logi, 99.9)), 3)
    g = np.clip(np.rint(255 * (np.where(pos, logi, lo) - lo) / (hi - lo)), 0, 255).astype(int)
    stats = dict(n_pix=len(zs), n_flag=int((~good).sum()), n_used=int(inside.sum()), n_empty=len(empty),
                 n_nonpos=int((~pos).sum()), lo=lo, hi=hi, i_min=float(np.min(mean)), i_max=float(np.max(mean)),
                 per_cell=float(np.median(n[n > 0])), dates=(head0.get("DATE-BEG"), head0.get("DATE-END")))
    print(f"DIRBE: {stats}")
    return g, stats


def sky(out: list[str], rows: list[dict]) -> None:
    key, b = "eso0932a", 20
    _, credit, im = image(key)
    w, h = im.size
    grey = im.convert("L")
    st = bsc()
    coef, keep, (m, res) = sky_fit(grey, st)
    rms = math.sqrt(float(np.mean(res[keep] ** 2)))
    sx, sy = -coef[1, 0], -coef[2, 1]  # pixels per degree, l to the left, b up
    l_c, b_c = xy_to_lb(coef, np.array([(w - 1) / 2]), np.array([(h - 1) / 2]))
    l_left, _ = xy_to_lb(coef, np.array([-0.5]), np.array([coef[0, 1]]))
    l_right, _ = xy_to_lb(coef, np.array([w - 0.5]), np.array([coef[0, 1]]))
    _, b_top = xy_to_lb(coef, np.array([coef[0, 0]]), np.array([-0.5]))
    _, b_bot = xy_to_lb(coef, np.array([coef[0, 0]]), np.array([h - 0.5]))
    for lo_b, hi_b in [(0, 20), (20, 40), (40, 60), (60, 80)]:
        sel = keep & (np.abs(m[:, 3]) >= lo_b) & (np.abs(m[:, 3]) < hi_b)
        print(f"  |b| {lo_b} to {hi_b}: {int(sel.sum())} stars, rms {math.sqrt(float(np.mean(res[sel] ** 2))):.2f} px")
    print(f"  x = {coef[0, 0]:.2f} {coef[1, 0]:+.4f} l' {coef[2, 0]:+.4f} b, y = {coef[0, 1]:.2f} {coef[1, 1]:+.4f} l' "
          f"{coef[2, 1]:+.4f} b; centre l {l_c[0]:.2f}, b {b_c[0]:.2f}; left edge l' {l_left[0]:.2f}, right edge l' "
          f"{l_right[0]:.2f}; top b {b_top[0]:.2f}, bottom b {b_bot[0]:.2f}")
    proj = (f"affine fit to {int(keep.sum())} BSC stars of V < 3 (rms {rms:.1f} JPEG px = {rms / sx:.2f} deg): "
            f"x = {coef[0, 0]:.2f} {coef[1, 0]:+.4f} l' {coef[2, 0]:+.4f} b, y = {coef[0, 1]:.2f} {coef[1, 1]:+.4f} l' "
            f"{coef[2, 1]:+.4f} b (JPEG pixels, l' = l in (-180, 180], l' + 360 where x > {w - 0.5})")
    g = grid(grey, b)
    name = f"sky-visible-{key}.csv"
    write_grid(os.path.join(EXTRACT, name), g,
               f"Credit: {credit}. {key}, {ESO_PAGE.format(key)}, {CC}. Large JPEG {w}x{h}, grey (pillow luma), "
               f"means of {b}x{b} blocks, {g.shape[1]}x{g.shape[0]} pixels. Galactic longitude l to the left, latitude "
               f"b up, {b / sx:.4f} deg per pixel in l and {b / sy:.4f} in b; l = {l_c[0] % 360:.2f}, b = {b_c[0]:.2f} "
               f"at the centre; see sky-axes.csv")
    out.append(name)
    note = (f"{proj}; centre l = {l_c[0] % 360:.2f}, b = {b_c[0]:.2f}; left edge l = {l_left[0] % 360:.2f}, right edge "
            f"l = {l_right[0] % 360:.2f}; top b = {b_top[0]:.2f}, bottom b = {b_bot[0]:.2f}")
    rows.append(row(name, key, im, (0, 0, w, h), b, g, credit, CC, "grey (pillow luma)", f(b / sx, 4), f(b / sy, 4),
                    "deg per grid pixel (l, b)", "", "the fit to the BSC", note))

    gd, stx = dirbe(coef, w, h, b)
    name_ir = "sky-nir-dirbe-2p2um.csv"
    write_grid(os.path.join(EXTRACT, name_ir), gd,
               f"COBE DIRBE, ZSMA map of band 2A (2.2 microns), NASA LAMBDA, public domain. Mean intensity of the "
               f"DIRBE pixels in each cell of the grid of {name}, g = 255 (log10 I - lo) / (hi - lo) clipped to 0 to "
               f"255 with lo = {stx['lo']} and hi = {stx['hi']}, so I = 10^(lo + g (hi - lo) / 255) MJy/sr; "
               f"{gd.shape[1]}x{gd.shape[0]} pixels; cells with no DIRBE pixel take the nearest one")
    out.append(name_ir)
    rows.append(dict(file=name_ir, image_id="DIRBE B2A_ZSMA", page="https://lambda.gsfc.nasa.gov/product/cobe/c_zsma.html",
                     source_url=DIRBE[0][0], source_size=f"{stx['n_pix']} DIRBE pixels", crop_box="", block="",
                     grid_w=gd.shape[1], grid_h=gd.shape[0],
                     values=f"log10 of the mean intensity, lo {stx['lo']}, hi {stx['hi']} (log10 MJy/sr)",
                     credit="COBE/DIRBE (NASA)", licence="public domain (SkyView: Copyright Public Domain)",
                     date=f"{stx['dates'][0]} to {stx['dates'][1]} (dd/mm/yy)", scale_x=f(b / sx, 4),
                     scale_y=f(b / sy, 4), scale_unit="deg per grid pixel (l, b)", north_deg="",
                     scale_from=f"the grid of {name}",
                     note=f"{stx['n_used']} of {stx['n_pix'] - stx['n_flag']} unflagged pixels in the grid "
                          f"({stx['n_flag']} flagged), median {stx['per_cell']:.0f} per cell, {stx['n_empty']} cells "
                          f"filled from the nearest pixel, {stx['n_nonpos']} cells with mean <= 0 set to lo; cell "
                          f"means {stx['i_min']:.4f} to {stx['i_max']:.2f} MJy/sr; resolution about 0.75 deg "
                          f"(SkyView), DIRBE pixels 0.32 deg"))

    gw, gh = g.shape[1], g.shape[0]
    axes = []
    for j in range(gw):
        x = j * b + (b - 1) / 2
        lj, _ = xy_to_lb(coef, np.array([x]), np.array([coef[0, 1]]))
        axes.append(dict(axis="col", index=j, value_deg=f(lj[0] % 360, 3)))
    for i in range(gh):
        y = i * b + (b - 1) / 2
        _, bi = xy_to_lb(coef, np.array([coef[0, 0]]), np.array([y]))
        axes.append(dict(axis="row", index=i, value_deg=f(bi[0], 3)))
    write_table("sky-axes.csv", axes, out)

    stars = []
    for (hr, vmag, l, bb, lp, xm, ym), r, k in sorted(zip(m.tolist(), res.tolist(), keep.tolist()), key=lambda t: t[0][1]):
        xf, yf = lb_to_xy(coef, np.array([l]), np.array([bb]), w)
        stars.append(dict(hr=int(hr), vmag=f(vmag, 2), l_deg=f(l, 2), b_deg=f(bb, 2), x_grid=f(to_grid(xm, b), 2),
                          y_grid=f(to_grid(ym, b), 2), x_fit=f(to_grid(float(xf[0]), b), 2),
                          y_fit=f(to_grid(float(yf[0]), b), 2), offset_deg=f(r / sx, 2), in_fit=int(k)))
    write_table("sky-stars.csv", stars, out)


def avm(data: bytes, im: Image.Image) -> dict:
    x = xmp(data)
    a = dict(ref=xmp_seq(x, "avm:Spatial.ReferenceValue"), rpix=xmp_seq(x, "avm:Spatial.ReferencePixel"),
             dim=xmp_seq(x, "avm:Spatial.ReferenceDimension"), cdelt=xmp_seq(x, "avm:Spatial.Scale"),
             rot=float(xmp_attr(x, "avm:Spatial.Rotation")))
    if None in a.values() or a["dim"] != [float(v) for v in im.size]:
        sys.exit(f"AVM incomplete or not for this size: {a}")
    r = math.radians(a["rot"])
    c1, c2 = a["cdelt"]
    a["cd"] = np.array([[c1 * math.cos(r), -c2 * math.sin(r)], [c1 * math.sin(r), c2 * math.cos(r)]])
    return a


def pix_to_sky(a: dict, c: float, r: float, h: int) -> tuple[float, float]:
    """JPEG pixel (column, row from the top, centres at integers) to RA, Dec (TAN)."""
    fx, fy = c + 1, h - r  # FITS pixel, 1-based, y up
    xi, eta = np.radians(a["cd"] @ np.array([fx - a["rpix"][0], fy - a["rpix"][1]]))
    a0, d0 = map(math.radians, a["ref"])
    rho = math.hypot(xi, eta)
    cc = math.atan(rho)
    if rho == 0:
        return a["ref"][0], a["ref"][1]
    dec = math.asin(math.cos(cc) * math.sin(d0) + eta * math.sin(cc) * math.cos(d0) / rho)
    ra = a0 + math.atan2(xi * math.sin(cc), rho * math.cos(d0) * math.cos(cc) - eta * math.sin(d0) * math.sin(cc))
    return math.degrees(ra) % 360, math.degrees(dec)


def sky_to_pix(a: dict, ra: float, dec: float, h: int) -> tuple[float, float]:
    r, d, r0, d0 = map(math.radians, (ra, dec, a["ref"][0], a["ref"][1]))
    cc = math.sin(d0) * math.sin(d) + math.cos(d0) * math.cos(d) * math.cos(r - r0)
    xi = math.degrees(math.cos(d) * math.sin(r - r0) / cc)
    eta = math.degrees((math.cos(d0) * math.sin(d) - math.sin(d0) * math.cos(d) * math.cos(r - r0)) / cc)
    p = np.linalg.solve(a["cd"], np.array([xi, eta]))
    fx, fy = a["rpix"][0] + p[0], a["rpix"][1] + p[1]
    return fx - 1, h - fy


def barnard(out: list[str], rows: list[dict]) -> None:
    dv, cv, iv = image("eso0102a")
    di, ci, ii = image("eso9934a")
    av, ai = avm(dv, iv), avm(di, ii)
    gv_full = iv.convert("L")
    gi_full = ii.convert("L")
    sv, si = abs(av["cdelt"][0]) * 3600, abs(ai["cdelt"][0]) * 3600
    north_v = "0.1 (right of vertical, ESO page)"
    north_i = "-0.1 (left of vertical, ESO page)"
    specs = []
    b = 21
    n = iv.size[0] // b * b
    specs.append(("barnard68-visible-eso0102a.csv", "eso0102a", iv, cv, gv_full, (0, 0, n, n), b, sv, north_v,
                  "the whole field"))
    b = 15
    crop_i = (0, 0, 3000, 3000)
    ra, dec = pix_to_sky(ai, 1499.5, 1499.5, ii.size[1])
    xc, yc = sky_to_pix(av, ra, dec, iv.size[1])
    x0, y0 = int(round(xc - 1499.5)), int(round(yc - 1499.5))
    crop_v = (x0, y0, x0 + 3000, y0 + 3000)
    if x0 < 0 or y0 < 0 or x0 + 3000 > iv.size[0] or y0 + 3000 > iv.size[1]:
        sys.exit(f"the cut of eso0102a {crop_v} does not fit")
    print(f"Barnard 68: centre of the eso9934a grid RA {ra:.5f} Dec {dec:.5f}, at ({xc:.1f}, {yc:.1f}) on eso0102a; "
          f"AVM scales {sv:.5f} and {si:.5f} arcsec/px, rotations {av['rot']:.3f} and {ai['rot']:.3f} deg")
    specs.append(("barnard68-visible-cut-eso0102a.csv", "eso0102a", iv, cv, gv_full, crop_v, b, sv, north_v,
                  f"cut of 3000 x 3000 pixels around the centre of the eso9934a grid (RA {ra:.5f}, Dec {dec:.5f})"))
    specs.append(("barnard68-infrared-eso9934a.csv", "eso9934a", ii, ci, gi_full, crop_i, b, si, north_i,
                  "the whole field but the last 8 rows"))
    grids = {}
    for name, key, im, credit, grey, crop, b, s, north, what in specs:
        g = grid(grey, b, crop)
        grids[name] = g
        write_grid(os.path.join(EXTRACT, name), g,
                   f"Credit: {credit}. {key}, {ESO_PAGE.format(key)}, {CC}. Large JPEG {im.size[0]}x{im.size[1]}, "
                   f"crop x {crop[0]} to {crop[2] - 1}, y {crop[1]} to {crop[3] - 1}, grey (pillow luma), means of "
                   f"{b}x{b} blocks, {g.shape[1]}x{g.shape[0]} pixels, {s * b:.4f} arcsec per pixel (AVM), north up "
                   f"({north.split(' (')[0]} deg), east left")
        out.append(name)
        rows.append(row(name, key, im, crop, b, g, credit, CC, "grey (pillow luma)", f(s * b, 4), f(s * b, 4),
                        "arcsec per grid pixel", north.split(" (")[0],
                        f"AVM scale of the file ({s:.5f} arcsec per JPEG pixel); ESO page field of view as a check",
                        what + f"; orientation {north}; east is left"))
        print(f"  {name}: grid {g.shape[1]}x{g.shape[0]}, {s * b:.4f} arcsec per pixel, {g.shape[1] * s * b / 60:.3f} "
              f"arcmin across")
    a = grids["barnard68-visible-cut-eso0102a.csv"].astype(float)
    c = grids["barnard68-infrared-eso9934a.csv"].astype(float)
    a, c = a - box(a, 4), c - box(c, 4)
    a[:5], a[-5:], a[:, :5], a[:, -5:] = 0, 0, 0, 0
    c[:5], c[-5:], c[:, :5], c[:, -5:] = 0, 0, 0, 0
    best = None
    for dy in range(-10, 11):
        for dx in range(-10, 11):
            v = float((np.roll(np.roll(c, dy, 0), dx, 1) * a).sum())
            if best is None or v > best[0]:
                best = (v, dx, dy)
    print(f"  cross correlation: the infrared grid must move by ({best[1]}, {best[2]}) grid pixels to match the cut")
    rows[-1]["note"] += (f"; the cross correlation with barnard68-visible-cut-eso0102a.csv peaks at a shift of "
                         f"({best[1]}, {best[2]}) grid pixels")


def main() -> None:
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(EXTRACT, exist_ok=True)
    for url, name, quotes in COPYRIGHT:
        must_have(text(get([url], name)), quotes, url)
    t = text(get([SKYVIEW], "skyview-surveys.html"))
    i = t.find("Short name[s] used to specify survey: COBEZSMA")
    j = t.find("Short name[s] used to specify survey", i + 40)
    if i < 0:
        sys.exit("SkyView: no COBEZSMA section")
    must_have(t[i:j if j > 0 else len(t)], SKYVIEW_FACTS, SKYVIEW + " (COBEZSMA)")
    out, rows = [], []
    opening(out, rows)
    sky(out, rows)
    barnard(out, rows)
    write_table("images.csv", rows, out)
    sums = os.path.join(HERE, "SHA256SUMS")
    new = "".join(f"{hashlib.sha256(open(os.path.join(EXTRACT, p), 'rb').read()).hexdigest()}  extract/{p}\n"
                  for p in sorted(out))
    if os.path.exists(sums):
        old = open(sums).read()
        print("the extract is as before" if old == new else f"a checksum changed:\nnow\n{new}before\n{old}")
    else:
        with open(sums, "w") as fh:
            fh.write(new)


if __name__ == "__main__":
    main()
