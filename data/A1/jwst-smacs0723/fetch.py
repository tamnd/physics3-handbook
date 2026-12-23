"""Fetch Webb's First Deep Field, the galaxy cluster SMACS 0723 by NIRCam on the James Webb Space Telescope (image
weic2209a of esawebb.org, released 12 July 2022), for the opening of A1 Chapter 11; turn it into small grey grids,
and find on it the galaxy 4590 of Carnall et al. (2023), at redshift z = 8.498.

Sources, fetched on 2026-12-23:
1. The image page https://esawebb.org/images/weic2209a/ and the copyright page https://esawebb.org/copyright/ (only
   to check that the credit line of the file and the licence sentences quoted in LICENSE.md are on them).
2. The "Publication JPEG" (3920 x 4000 pixels) https://cdn.esawebb.org/archives/images/publicationjpg/weic2209a.jpg;
   its SHA-256 is checked. Its AVM metadata (XMP) give the credit line (photoshop:Credit) and the world coordinates
   of the full-size image (4537 x 4630): a TAN projection with reference value, reference pixel, scale and rotation.
3. Gaia DR3 (VizieR I/355/gaiadr3; the CfA mirror first, then CDS): the stars of G < 19 within the half-diagonal of
   the image plus 5 arcsec around the AVM reference value, to check the AVM places on the image.
4. The place of the galaxy: A. C. Carnall et al., "A first look at the SMACS0723 JWST ERO: spectroscopic redshifts,
   stellar masses, and star-formation histories", MNRAS 518, L45 (2023), arXiv:2207.08778, Table 2: ID 4590,
   z = 8.498, RA 110.85933 deg, Dec -73.44916 deg (typed here from the table).

What the script does (needs numpy and pillow), as data/A1/jwst-images/fetch.py does for the images of Chapter 9:
- Grey value: the luma of pillow, L = 0.299 R + 0.587 G + 0.114 B (0 to 255), the brightness of a colour picture
  made for show, not a calibrated intensity.
- Grids: the mean of each block of b x b pixels, rounded; the pixels left over at the right and at the bottom are
  dropped. Grid pixel (I, J) has its centre at x = x0 + b J + (b - 1) / 2, y = y0 + b I + (b - 1) / 2 of the JPEG,
  where (x0, y0) is the top left corner of the crop. The whole image with b = 16 (245 x 250), and a crop of
  200 x 200 pixels centred on the galaxy with b = 2 (100 x 100). Format as in data/A1/jwst-images: a comment line
  (#) with the credit, then row,first_col,hex, two hex digits per pixel.
- World coordinates on the JPEG: the AVM numbers are for the full-size image, larger than the JPEG by
  s_x = 4537 / 3920 and s_y = 4630 / 4000. The CD matrix is built from the scale (cdelt1, cdelt2) and the rotation
  r: CD = [cdelt1 cos r, -cdelt2 sin r; cdelt1 sin r, cdelt2 cos r]. A place (RA, Dec) has the gnomonic offsets
  (xi, eta) from the reference value, the full-size FITS pixel (x, y) = reference pixel + CD^-1 (xi, eta), the JPEG
  column (x - 0.5) / s_x - 0.5 and row H - ((y - 0.5) / s_y + 0.5) (pixel centres at integers, rows from the top).
- The check with Gaia: the core of each Gaia star on the JPEG is measured near its AVM place as data/A1/jwst-images
  measures the Crab pulsar (most of these stars are saturated): the background is the median of the pixels 10 to 15
  pixels away, the peak the brightest pixel within 4 pixels, T = background + 0.85 (peak - background), and the
  place is the centroid, weighted by grey - T, of the pixels at least T that touch the peak. A star is kept if its
  peak is at least 60 grey levels above the background. The median offset
  between the measured and the AVM places is printed and must be below 3 pixels. The galaxy is placed from the AVM
  numbers alone, and the centroid of the red channel within 4 pixels of that place is printed as a check.

Run: python fetch.py  (needs numpy and pillow). The cache is $XDG_CACHE_HOME/physics3/jwst-smacs0723.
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
import urllib.parse
import urllib.request

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "jwst-smacs0723")
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}
VIZIER = ["https://vizier.cfa.harvard.edu/viz-bin/asu-tsv", "https://vizier.cds.unistra.fr/viz-bin/asu-tsv"]
GAIA_OUT = "Source,RA_ICRS,DE_ICRS,Gmag"
CC = "CC BY 4.0"
ID = "weic2209a"
PAGE = "https://esawebb.org/images/weic2209a/"
URL = "https://cdn.esawebb.org/archives/images/publicationjpg/weic2209a.jpg"
SHA = "8d22f4c7aabba77dac2e7cbf556d0df14f8457f7c1b8f7bd9c3dafae4740319e"
DATE = "2022-07-12 (release)"
GALAXY = dict(name="galaxy 4590 (Carnall et al. 2023)", ra=110.85933, dec=-73.44916, z="8.498")
BLOCK, ZOOM_BLOCK, ZOOM = 16, 2, 200
COPYRIGHT = ("https://esawebb.org/copyright/", [
    "Unless explicitly stated otherwise, all the images and videos on ESAWebb.org are available for use without "
    "prior permission and without charge.",
    "ESA/Webb images, videos and web texts are released under the Creative Commons Attribution 4.0 International "
    "license and may on a non-exclusive basis be reproduced without fee provided they are clearly and visibly "
    "credited.",
    "If images or visuals are changed significantly from the original work (apart from resizing, cropping), we "
    "suggest that the changes are mentioned after the credit line."])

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
        with open(path, "wb") as f:
            f.write(data)
    return open(path, "rb").read()


def text(page: bytes) -> str:
    t = page.decode("utf-8", "replace")
    t = re.sub(r"(?s)<(script|style|svg)[^>]*>.*?</\1>", " ", t)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]*>", " ", t)))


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


def tangent(ra: float, dec: float, ra0: float, dec0: float) -> tuple[float, float]:
    """Gnomonic offsets (xi to the east, eta to the north) in arcsec."""
    a, d, a0, d0 = map(math.radians, (ra, dec, ra0, dec0))
    c = math.sin(d0) * math.sin(d) + math.cos(d0) * math.cos(d) * math.cos(a - a0)
    xi = math.cos(d) * math.sin(a - a0) / c
    eta = (math.cos(d0) * math.sin(d) - math.sin(d0) * math.cos(d) * math.cos(a - a0)) / c
    return math.degrees(xi) * 3600, math.degrees(eta) * 3600


def core_centroid(g: np.ndarray, c: float, r: float) -> tuple[float, float, float, float] | None:
    """Centroid of the core of a star near (c, r), as data/A1/jwst-images/fetch.py measures the Crab pulsar: bg is the
    median of the pixels 10 to 15 pixels from (c, r), the peak the brightest pixel within 4 pixels,
    T = bg + 0.85 (peak - bg); the pixels at least T that touch the peak (within 8 pixels), weighted by grey - T."""
    h, w = g.shape
    ci, ri = int(round(c)), int(round(r))
    if not (16 <= ci < w - 16 and 16 <= ri < h - 16):
        return None
    yy, xx = np.mgrid[-15:16, -15:16]
    d = np.hypot(xx, yy)
    sub = g[ri - 15:ri + 16, ci - 15:ci + 16]
    bg = float(np.median(sub[(d >= 10) & (d <= 15)]))
    k = int(np.argmax(np.where(d <= 4, sub, -1)))
    py, px = divmod(k, 31)
    peak = float(sub[py, px])
    t = bg + 0.85 * (peak - bg)
    reg = np.zeros(sub.shape, bool)
    reg[py, px] = True
    stack = [(py, px)]
    while stack:
        y, x = stack.pop()
        for yn, xn in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
            if 0 <= yn < 31 and 0 <= xn < 31 and not reg[yn, xn] and sub[yn, xn] >= t and d[yn, xn] <= 8:
                reg[yn, xn] = True
                stack.append((yn, xn))
    wt = np.where(reg, sub - t + 1e-9, 0)
    cx = ci - 15 + float((wt * np.arange(31)[None, :]).sum() / wt.sum())
    cy = ri - 15 + float((wt * np.arange(31)[:, None]).sum() / wt.sum())
    return cx, cy, bg, peak


def angles(a: np.ndarray) -> tuple[float, float, float]:
    """a: d(column, row)/d(xi, eta) in pixels per arcsec. Scale, north and east (clockwise from up)."""
    scale = 1 / math.sqrt(abs(np.linalg.det(a)))
    north = math.degrees(math.atan2(a[0, 1], -a[1, 1])) % 360
    east = math.degrees(math.atan2(a[0, 0], -a[1, 0])) % 360
    return scale, north, east


def grid(a: np.ndarray, b: int) -> np.ndarray:
    h, w = a.shape[0] // b, a.shape[1] // b
    return np.rint(a[:h * b, :w * b].reshape(h, b, w, b).mean(axis=(1, 3))).astype(int)


def write_grid(path: str, img: np.ndarray, comment: str) -> None:
    with open(path, "w", newline="") as f:
        f.write(f"# {comment}\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["row", "first_col", "hex"])
        for i, row in enumerate(img):
            w.writerow([i, 0, "".join(f"{int(v):02x}" for v in row)])


def to_grid(x: float, x0: int, b: int) -> float:
    return (x - x0 - (b - 1) / 2) / b


def main() -> None:
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(EXTRACT, exist_ok=True)
    url, quotes = COPYRIGHT
    t = text(get([url], "copyright-webb.html"))
    for q in quotes:
        if q not in t:
            sys.exit(f"{url}: quoted sentence not found: {q[:60]}")
    print(f"{url}: the quoted licence sentences are on the page")
    data = get([URL], ID + ".jpg")
    got = hashlib.sha256(data).hexdigest()
    if got != SHA:
        sys.exit(f"{ID}.jpg: SHA-256 {got}, expected {SHA}")
    page = text(get([PAGE], ID + ".html"))
    x = xmp(data)
    credit = xmp_attr(x, "photoshop:Credit")
    if not credit or credit not in page:
        sys.exit(f"{ID}: the credit of the file is not on the page")
    ref = xmp_seq(x, "avm:Spatial.ReferenceValue")
    dim = xmp_seq(x, "avm:Spatial.ReferenceDimension")
    rpix = xmp_seq(x, "avm:Spatial.ReferencePixel")
    cdelt = xmp_seq(x, "avm:Spatial.Scale")
    r = math.radians(float(xmp_attr(x, "avm:Spatial.Rotation")))
    cd = [cdelt[0] * math.cos(r), -cdelt[1] * math.sin(r), cdelt[0] * math.sin(r), cdelt[1] * math.cos(r)]
    cdi = np.linalg.inv(np.array(cd).reshape(2, 2)) / 3600  # full-size FITS pixels per arcsec
    im = Image.open(os.path.join(RAW, ID + ".jpg"))
    w, h = im.size
    sx, sy = dim[0] / w, dim[1] / h
    a_avm = np.array([[cdi[0, 0] / sx, cdi[0, 1] / sx], [-cdi[1, 0] / sy, -cdi[1, 1] / sy]])
    scale, north, east = angles(a_avm)

    def avm_place(ra: float, dec: float) -> tuple[float, float]:
        xi, eta = tangent(ra, dec, ref[0], ref[1])
        p = cdi @ np.array([xi, eta])
        return (rpix[0] + p[0] - 0.5) / sx - 0.5, h - ((rpix[1] + p[1] - 0.5) / sy + 0.5)

    grey = np.asarray(im.convert("L"), dtype=float)
    red = np.asarray(im.convert("RGB"), dtype=float)[..., 0]
    radius = math.ceil(math.hypot(dim[0] * cdelt[0], dim[1] * cdelt[1]) * 3600 / 2) + 5
    centre = urllib.parse.quote(f"{ref[0]:.6f}{ref[1]:+.6f}")
    raw = get([b + f"?-source=I/355/gaiadr3&-out={GAIA_OUT}&-out.max=500&Gmag=%3C19&-c={centre}&-c.rs={radius}"
               for b in VIZIER], "gaia-field.tsv").decode("utf-8", "replace")
    stars = []
    for line in raw.splitlines():
        p = [v.strip() for v in line.split("\t")]
        if len(p) == 4 and p[0].isdigit():
            stars.append((float(p[1]), float(p[2])))
    offs = []
    for ra, dec in stars:
        c, rr = avm_place(ra, dec)
        m = core_centroid(grey, c, rr)
        if m and m[3] - m[2] >= 60:
            offs.append(math.hypot(m[0] - c, m[1] - rr))
    if not offs or float(np.median(offs)) > 3:
        sys.exit(f"the AVM places do not match the Gaia stars: {offs}")
    print(f"{ID}: {w}x{h}, scale {scale:.5f} arcsec/px, north {north:.2f} deg, east {east:.2f} deg; "
          f"{len(offs)} of {len(stars)} Gaia stars found, median offset {np.median(offs):.2f} px "
          f"({np.median(offs) * scale:.3f} arcsec)")

    gc, gr = avm_place(GALAXY["ra"], GALAXY["dec"])
    ci, ri = int(round(gc)), int(round(gr))
    sub = red[ri - 4:ri + 5, ci - 4:ci + 5]
    sub = sub - np.median(red[ri - 15:ri + 16, ci - 15:ci + 16])
    sub[sub < 0] = 0
    yy, xx = np.mgrid[-4:5, -4:5]
    mc, mr = ci + float((sub * xx).sum() / sub.sum()), ri + float((sub * yy).sum() / sub.sum())
    print(f"{GALAXY['name']}: AVM place ({gc:.2f}, {gr:.2f}), centroid of the red channel ({mc:.2f}, {mr:.2f}), "
          f"{math.hypot(mc - gc, mr - gr) * scale:.3f} arcsec apart; red peak {red[ri - 4:ri + 5, ci - 4:ci + 5].max():.0f}"
          f" over a median of {np.median(red[ri - 15:ri + 16, ci - 15:ci + 16]):.0f}")

    out, rows = [], []
    x0, y0 = ci - ZOOM // 2, ri - ZOOM // 2
    for suffix, arr, b, cx0, cy0, size in [("", grey, BLOCK, 0, 0, None),
                                          ("-zoom", grey[y0:y0 + ZOOM, x0:x0 + ZOOM], ZOOM_BLOCK, x0, y0, ZOOM)]:
        g = grid(arr, b)
        name = f"smacs0723-{ID}{suffix}.csv"
        crop = f"{cx0} {cy0} {cx0 + g.shape[1] * b} {cy0 + g.shape[0] * b}"
        write_grid(os.path.join(EXTRACT, name), g,
                   f"Credit: {credit}. {ID}, {PAGE}, {CC}. Publication JPEG {w}x{h}, crop box {crop}, grey (pillow "
                   f"luma), means of {b}x{b} blocks, {g.shape[1]}x{g.shape[0]} pixels, north {north:.1f} deg "
                   f"clockwise from up, {scale * b:.4f} arcsec per pixel")
        out.append(name)
        rows.append(dict(file=name, image_id=ID, page=PAGE, source_url=URL, source_size=f"{w}x{h}", crop_box=crop,
                         block=b, grid_w=g.shape[1], grid_h=g.shape[0], credit=credit, licence=CC, date=DATE,
                         arcsec_per_px=f"{scale * b:.4f}", north_deg=f"{north:.2f}", east_deg=f"{east:.2f}",
                         scale_from="AVM scale and rotation of the file; checked on Gaia DR3 stars",
                         target=GALAXY["name"], target_z=GALAXY["z"], target_ra=GALAXY["ra"],
                         target_dec=GALAXY["dec"], x=f"{to_grid(gc, cx0, b):.2f}", y=f"{to_grid(gr, cy0, b):.2f}"))
        print(f"  {name}: {g.shape[1]}x{g.shape[0]}, galaxy at ({to_grid(gc, cx0, b):.2f}, {to_grid(gr, cy0, b):.2f})")
    with open(os.path.join(EXTRACT, "images.csv"), "w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator="\n")
        wr.writeheader()
        wr.writerows(rows)
    out.append("images.csv")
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
