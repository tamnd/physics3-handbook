"""Fetch two images of the James Webb Space Telescope from esawebb.org, the Crab Nebula (NIRCam and MIRI, weic2326a,
released 30 October 2023) and the Ring Nebula M57 (NIRCam, weic2320b, released 21 August 2023), and the ESO image
eso2109a (four SPHERE/VLT images of Betelgeuse before and during its Great Dimming, released 16 June 2021), for A1
Chapter 9; turn them into small grey grids, and measure on the Webb images the scale, the orientation and the
places of the Crab pulsar and of the central star of M57.

Sources, fetched on 2026-12-22:
1. The image pages https://esawebb.org/images/weic2326a/, https://esawebb.org/images/weic2320b/ and
   https://www.eso.org/public/images/eso2109a/, and the copyright pages https://esawebb.org/copyright/ and
   https://www.eso.org/public/outreach/copyright/ (only to check that the credit line written in each file and the
   licence sentences quoted in LICENSE.md are on them).
2. The images: the "Publication JPEG" (4000 pixels wide) of the two Webb images, from
   https://cdn.esawebb.org/archives/images/publicationjpg/, and the original TIFF of eso2109a (1866 x 878 pixels,
   lossless), from https://cdn.eso.org/images/original/. Their SHA-256 is checked. Each file carries AVM metadata
   (Astronomy Visualization Metadata, XMP); the credit line is read from it (photoshop:Credit), and for the Webb
   images the world coordinates (a TAN projection: reference value, reference pixel and dimension of the full-size
   image, scale, rotation, and the CD matrix where given).
3. Gaia DR3 (VizieR table I/355/gaiadr3; the CfA mirror first, then CDS): the stars of G < 19 within the
   half-diagonal of each Webb image (plus 5 arcsec) around its AVM reference value, and the rows of the two targets
   by their source id: the Crab pulsar, Gaia DR3 3403818172572314624, and the central star of M57, Gaia DR3
   2090486618786534784.

What the script does (needs numpy and pillow):
- Grey value: the luma of pillow, L = 0.299 R + 0.587 G + 0.114 B (0 to 255). It is the brightness of a colour
  picture made for show, not a calibrated intensity.
- Grids: the mean of each block of b x b pixels, rounded; the pixels left over at the right and at the bottom are
  dropped. Grid pixel (I, J) (row I, column J, from the top left) has its centre at x = b J + (b - 1) / 2,
  y = b I + (b - 1) / 2 of the source image (pixel centres at integers), so J = (x - (b - 1) / 2) / b. b = 16 for the
  Webb images (grids of about 250 pixels on the long side); b = 32 for the three colour channels of the Crab.
  Format as in data/A1/sdo-hmi: a comment line (#) with the credit, then row,first_col,hex, one line per row with
  two hex digits per pixel (first_col is always 0 here).
- World coordinates on the JPEG: the AVM numbers are for the full-size image; the JPEG is smaller by
  s_x = (full width) / (JPEG width) and s_y = (full height) / (JPEG height). For a star at (RA, Dec) the gnomonic
  offsets (xi, eta) from the reference value give the full-size FITS pixel (x, y) = reference pixel + CD^-1 (xi, eta)
  (FITS: 1-based, y up); then the JPEG column = (x - 0.5) / s_x - 0.5 and row = H - ((y - 0.5) / s_y + 0.5), with
  pixel centres at integers and rows counted from the top. Where the CD matrix is missing it is built from the
  scale (cdelt1, cdelt2) and the rotation r: CD = [cdelt1 cos r, -cdelt2 sin r; cdelt1 sin r, cdelt2 cos r].
- The check with Gaia: every Gaia star of the field (the target left out) is looked for on the JPEG: the brightest
  pixel within 15 pixels of its AVM place, then the centroid of the 5 x 5 pixels around it (grey minus the least of
  the 25). A star is kept if its peak is at least 60 grey levels above the median of the 31 x 31 pixels around the
  place where it was looked for. An affine map from
  (xi, eta) in arcsec to (column, row) is fitted by least squares, the stars farther than 3 times the median
  distance (and more than 0.5 pixel) are dropped, and the fit is done again until nothing changes. Then every star
  is measured again within 4 pixels of its place in that fit, and the fit is done once more. From the fitted map:
  the scale (arcsec per pixel = 1 / sqrt(|det|)), the directions of north and east (degrees, clockwise from the
  top of the image), the number of stars and the rms of the residuals.
- The targets: the core of the Crab pulsar is flat at 253 to 255 (saturated), so a peak pixel means little. Around
  the place of the target in the fitted map: the background is the median of the pixels 10 to 15 pixels away, the
  peak the brightest pixel within 4 pixels, the threshold T = background + 0.85 (peak - background); the measured
  place is the centroid, weighted by grey - T, of the pixels at least T that touch the peak (within 8 pixels). With
  0.5 or 0.7 in place of 0.85 the places move by less than 0.7 pixel (the nebula around the pulsar pulls them to the
  left). This measured place is given in grid pixels, with the place from Gaia and the fit, and the
  distance between the two in arcsec. The Gaia positions are for epoch 2016.0; the proper motions of the two
  targets (about 12 and 3 mas per year) move them by less than 0.1 arcsec by 2022 to 2023, which is left out.
- Betelgeuse: the four panels of eso2109a are framed by thin grey lines (R = G = B, at least 30). The columns and
  rows where more than half of the pixels are such grey give the frame; each panel is the inside of the frame
  between two vertical lines. The ESO caption gives the months of the panels from left to right (checked on the
  page). Each panel is turned into a grid with b = 3. The light centroid of each panel (grey minus the median of the
  panel, pixels above a tenth of the peak) is given in grid pixels. No angular scale is given for these panels.

Run: python fetch.py  (needs numpy and pillow). The cache is $XDG_CACHE_HOME/physics3/jwst-images.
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
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "jwst-images")
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}
VIZIER = ["https://vizier.cfa.harvard.edu/viz-bin/asu-tsv", "https://vizier.cds.unistra.fr/viz-bin/asu-tsv"]
GAIA_OUT = "Source,RA_ICRS,DE_ICRS,Plx,e_Plx,pmRA,pmDE,Gmag,BP-RP,RUWE"
CC = "CC BY 4.0"

WEBB = [
    dict(key="crab", id="weic2326a", page="https://esawebb.org/images/weic2326a/",
         url="https://cdn.esawebb.org/archives/images/publicationjpg/weic2326a.jpg",
         sha="fa9f930861eeb87ef37eca4f5ed40d9ef3dcfc3d336c3245583beac34dc30849",
         target=3403818172572314624, target_name="Crab pulsar", colour=32, date="2023-10-30 (release)"),
    dict(key="ring", id="weic2320b", page="https://esawebb.org/images/weic2320b/",
         url="https://cdn.esawebb.org/archives/images/publicationjpg/weic2320b.jpg",
         sha="4663f8a571a96197f0bfec00ea01aec14bcca980c8594de14e14af9b80b3202e",
         target=2090486618786534784, target_name="M57 central star", colour=0, date="2023-08-21 (release)"),
]
BLOCK = 16
BETEL = dict(id="eso2109a", page="https://www.eso.org/public/images/eso2109a/",
             url="https://cdn.eso.org/images/original/eso2109a.tif",
             sha="8fbcf2d7b29d5bed2d5011a9f612dfe39a6208cf3b8f1bc44770752ee32cc145",
             months=["January 2019", "December 2019", "January 2020", "March 2020"],
             files=["betelgeuse-2019-01", "betelgeuse-2019-12", "betelgeuse-2020-01", "betelgeuse-2020-03"])
BETEL_BLOCK = 3
COPYRIGHT = {
    "webb": ("https://esawebb.org/copyright/", [
        "Unless explicitly stated otherwise, all the images and videos on ESAWebb.org are available for use without "
        "prior permission and without charge.",
        "ESA/Webb images, videos and web texts are released under the Creative Commons Attribution 4.0 International "
        "license and may on a non-exclusive basis be reproduced without fee provided they are clearly and visibly "
        "credited.",
        "If images or visuals are changed significantly from the original work (apart from resizing, cropping), we "
        "suggest that the changes are mentioned after the credit line."]),
    "eso": ("https://www.eso.org/public/outreach/copyright/", [
        "are licensed under a Creative Commons Attribution 4.0 International License , and may on a non-exclusive "
        "basis be reproduced without fee provided the credit is clear and visible.",
        "The license allows to modify ESO material, provided that you indicate what those modifications are."]),
}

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


def vizier(params: str, name: str) -> list[dict]:
    raw = get([base + "?" + params for base in VIZIER], name).decode("utf-8", "replace")
    cols = GAIA_OUT.split(",")
    rows = []
    for line in raw.splitlines():
        p = [v.strip() for v in line.split("\t")]
        if len(p) == len(cols) and p[0].isdigit():
            rows.append(dict(zip(cols, p)))
    return rows


def tangent(ra: float, dec: float, ra0: float, dec0: float) -> tuple[float, float]:
    """Gnomonic offsets (xi to the east, eta to the north) in arcsec."""
    a, d, a0, d0 = map(math.radians, (ra, dec, ra0, dec0))
    c = math.sin(d0) * math.sin(d) + math.cos(d0) * math.cos(d) * math.cos(a - a0)
    xi = math.cos(d) * math.sin(a - a0) / c
    eta = (math.cos(d0) * math.sin(d) - math.sin(d0) * math.cos(d) * math.cos(a - a0)) / c
    return math.degrees(xi) * 3600, math.degrees(eta) * 3600


def peak_centroid(g: np.ndarray, c: float, r: float, box: int) -> tuple[float, float, float] | None:
    """Brightest pixel within box of (c, r), 5 x 5 centroid around it, and its height above the median of the
    31 x 31 pixels around (c, r)."""
    h, w = g.shape
    ci, ri = int(round(c)), int(round(r))
    if not (17 <= ci < w - 17 and 17 <= ri < h - 17):
        return None
    sub = g[ri - box:ri + box + 1, ci - box:ci + box + 1]
    k = np.unravel_index(int(np.argmax(sub)), sub.shape)
    py, px = ri - box + int(k[0]), ci - box + int(k[1])
    win = g[py - 2:py + 3, px - 2:px + 3]
    win = win - win.min()
    yy, xx = np.mgrid[-2:3, -2:3]
    s = win.sum()
    if s <= 0:
        return None
    contrast = float(g[py, px] - np.median(g[ri - 15:ri + 16, ci - 15:ci + 16]))
    return px + float((win * xx).sum() / s), py + float((win * yy).sum() / s), contrast


def core_centroid(g: np.ndarray, c: float, r: float) -> tuple[float, float, float, float, int]:
    """Centroid of the core of a bright (perhaps saturated) star near (c, r): bg is the median of the pixels 10 to
    15 pixels from (c, r), the peak the brightest pixel within 4 pixels, T = bg + 0.85 (peak - bg); the pixels at
    least T that touch the peak (4-neighbours, within 8 pixels of (c, r)), weighted by grey - T + 1e-9."""
    ci, ri = int(round(c)), int(round(r))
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
    return cx, cy, bg, peak, int(reg.sum())


def fit_affine(xe: np.ndarray, pix: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    keep = np.ones(len(xe), bool)
    m = np.column_stack([np.ones(len(xe)), xe])
    for _ in range(50):
        coef = np.linalg.lstsq(m[keep], pix[keep], rcond=None)[0]
        res = np.hypot(*(pix - m @ coef).T)
        new = res <= max(3 * float(np.median(res[keep])), 0.5)
        if (new == keep).all():
            break
        keep = new
    return coef, keep, res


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


def checked(data: bytes, sha: str, name: str) -> None:
    got = hashlib.sha256(data).hexdigest()
    if got != sha:
        sys.exit(f"{name}: SHA-256 {got}, expected {sha}")
    print(f"{name}: SHA-256 checked")


def to_grid(x: float, b: int) -> float:
    return (x - (b - 1) / 2) / b


def f(v: float, n: int) -> str:
    return f"{v:.{n}f}"


def webb(spec: dict, out: list[str], rows: list[dict], targets: list[dict]) -> None:
    data = get([spec["url"]], spec["id"] + ".jpg")
    checked(data, spec["sha"], spec["id"] + ".jpg")
    page = text(get([spec["page"]], spec["id"] + ".html"))
    x = xmp(data)
    credit = xmp_attr(x, "photoshop:Credit")
    if not credit or credit not in page:
        sys.exit(f"{spec['id']}: the credit of the file is not on the page")
    ref = xmp_seq(x, "avm:Spatial.ReferenceValue")
    dim = xmp_seq(x, "avm:Spatial.ReferenceDimension")
    rpix = xmp_seq(x, "avm:Spatial.ReferencePixel")
    cdelt = xmp_seq(x, "avm:Spatial.Scale")
    cd = xmp_seq(x, "avm:Spatial.CDMatrix")
    if cd is None:
        r = math.radians(float(xmp_attr(x, "avm:Spatial.Rotation")))
        cd = [cdelt[0] * math.cos(r), -cdelt[1] * math.sin(r), cdelt[0] * math.sin(r), cdelt[1] * math.cos(r)]
    cdi = np.linalg.inv(np.array(cd).reshape(2, 2)) / 3600  # full-size FITS pixels per arcsec
    im = Image.open(os.path.join(RAW, spec["id"] + ".jpg"))
    w, h = im.size
    sx, sy = dim[0] / w, dim[1] / h
    a_avm = np.array([[cdi[0, 0] / sx, cdi[0, 1] / sx], [-cdi[1, 0] / sy, -cdi[1, 1] / sy]])

    def avm_place(ra: float, dec: float) -> tuple[float, float]:
        xi, eta = tangent(ra, dec, ref[0], ref[1])
        p = cdi @ np.array([xi, eta])
        return (rpix[0] + p[0] - 0.5) / sx - 0.5, h - ((rpix[1] + p[1] - 0.5) / sy + 0.5)

    radius = math.ceil(math.hypot(dim[0] * cdelt[0], dim[1] * cdelt[1]) * 3600 / 2) + 5
    centre = urllib.parse.quote(f"{ref[0]:.6f}{ref[1]:+.6f}")
    field = vizier(f"-source=I/355/gaiadr3&-out={GAIA_OUT}&-out.max=5000&-sort=Gmag&Gmag=%3C19"
                   f"&-c={centre}&-c.rs={radius}", f"gaia-field-{spec['id']}.tsv")
    tq = f"-source=I/355/gaiadr3&-out={GAIA_OUT}&Source={spec['target']}"
    trow = vizier(tq, f"gaia-target-{spec['target']}.tsv")
    if len(trow) != 1:
        sys.exit(f"{spec['id']}: target not found in Gaia DR3")
    trow = trow[0]
    grey = np.asarray(im.convert("L"), dtype=float)

    stars = [(tangent(float(s["RA_ICRS"]), float(s["DE_ICRS"]), ref[0], ref[1]),
              avm_place(float(s["RA_ICRS"]), float(s["DE_ICRS"])))
             for s in field if s["Source"] != str(spec["target"])]
    meas = [(xe, peak_centroid(grey, c, r, 15)) for xe, (c, r) in stars]
    meas = [(xe, m) for xe, m in meas if m and m[2] >= 60]
    xe = np.array([m[0] for m in meas])
    coef, keep, res = fit_affine(xe, np.array([m[1][:2] for m in meas]))
    m2 = []
    for (xi, eta), _ in stars:
        c, r = coef[0] + coef[1] * xi + coef[2] * eta
        m = peak_centroid(grey, c, r, 4)
        if m and m[2] >= 60:
            m2.append(((xi, eta), m))
    xe = np.array([m[0] for m in m2])
    coef, keep, res = fit_affine(xe, np.array([m[1][:2] for m in m2]))
    a_fit = coef[1:].T
    scale, north, east = angles(a_fit)
    scale_avm, north_avm, east_avm = angles(a_avm)
    rms = math.sqrt(float(np.mean(res[keep] ** 2))) * scale

    ta, td = float(trow["RA_ICRS"]), float(trow["DE_ICRS"])
    txi, teta = tangent(ta, td, ref[0], ref[1])
    gc, gr = coef[0] + coef[1] * txi + coef[2] * teta
    mc, mr, bg, peak, npx = core_centroid(grey, gc, gr)
    ac, ar = avm_place(ta, td)
    sep = math.hypot(mc - gc, mr - gr) * scale
    print(f"{spec['id']}: {w}x{h}, {len(field)} Gaia stars, {int(keep.sum())} of {len(m2)} in the fit, rms "
          f"{rms:.3f} arcsec; scale {scale:.5f} (AVM {scale_avm:.5f}) arcsec/px; north {north:.2f} (AVM "
          f"{north_avm:.2f}), east {east:.2f} (AVM {east_avm:.2f}); {spec['target_name']} measured ({mc:.2f}, "
          f"{mr:.2f}) from {npx} pixels (background {bg:.0f}, peak {peak:.0f}), Gaia and fit ({gc:.2f}, {gr:.2f}), "
          f"AVM alone ({ac:.2f}, {ar:.2f}), {sep:.3f} arcsec apart")
    targets.append(dict(object=spec["target_name"], image_id=spec["id"], source_id=trow["Source"],
                        ra_icrs=trow["RA_ICRS"], dec_icrs=trow["DE_ICRS"], plx_mas=trow["Plx"],
                        e_plx_mas=trow["e_Plx"], pmra_mas_yr=trow["pmRA"], pmde_mas_yr=trow["pmDE"],
                        gmag=trow["Gmag"], bp_rp=trow["BP-RP"], ruwe=trow["RUWE"],
                        inv_plx_pc=f(1000 / float(trow["Plx"]), 0),
                        inv_plx_range_pc=f"{1000 / (float(trow['Plx']) + float(trow['e_Plx'])):.0f} to "
                                         f"{1000 / (float(trow['Plx']) - float(trow['e_Plx'])):.0f}",
                        query=VIZIER[0] + "?" + tq))

    grids = [("", np.asarray(im.convert("L"), dtype=float), BLOCK, "grey (pillow luma)")]
    if spec["colour"]:
        rgb = np.asarray(im.convert("RGB"), dtype=float)
        grids += [(f"-{n}", rgb[..., i], spec["colour"], f"{n} channel") for i, n in enumerate(["red", "green", "blue"])]
    for suffix, arr, b, what in grids:
        g = grid(arr, b)
        name = f"{spec['key']}-{spec['id']}{suffix}.csv"
        write_grid(os.path.join(EXTRACT, name), g,
                   f"Credit: {credit}. {spec['id']}, {spec['page']}, {CC}. Publication JPEG {w}x{h}, {what}, means "
                   f"of {b}x{b} blocks, {g.shape[1]}x{g.shape[0]} pixels, north {north:.1f} deg clockwise from up, "
                   f"{scale * b:.4f} arcsec per pixel")
        out.append(name)
        rows.append(dict(file=name, image_id=spec["id"], page=spec["page"], source_url=spec["url"],
                         source_size=f"{w}x{h}", crop_box=f"0 0 {g.shape[1] * b} {g.shape[0] * b}", block=b,
                         grid_w=g.shape[1], grid_h=g.shape[0], credit=credit, licence=CC, date=spec["date"],
                         arcsec_per_px=f(scale * b, 4), arcsec_per_px_avm=f(scale_avm * b, 4),
                         scale_from=f"affine fit of {int(keep.sum())} Gaia DR3 stars measured on the image "
                                    f"(rms {rms:.3f} arcsec); AVM CD matrix as a check",
                         north_deg=f(north, 2), east_deg=f(east, 2), north_deg_avm=f(north_avm, 2),
                         orient_from="the same fit (clockwise from the top of the grid); AVM as a check",
                         target=f"{spec['target_name']}, Gaia DR3 {spec['target']}",
                         x=f(to_grid(mc, b), 2), y=f(to_grid(mr, b), 2),
                         x_gaia=f(to_grid(gc, b), 2), y_gaia=f(to_grid(gr, b), 2), offset_arcsec=f(sep, 3)))


def runs(idx: np.ndarray) -> list[tuple[int, int]]:
    out = []
    for i in idx:
        if out and i == out[-1][1] + 1:
            out[-1] = (out[-1][0], int(i))
        else:
            out.append((int(i), int(i)))
    return out


def betelgeuse(out: list[str], rows: list[dict]) -> None:
    spec = BETEL
    data = get([spec["url"]], spec["id"] + ".tif")
    checked(data, spec["sha"], spec["id"] + ".tif")
    page = text(get([spec["page"]], spec["id"] + ".html"))
    credit = xmp_attr(xmp(data), "photoshop:Credit")
    if not credit or credit not in page:
        sys.exit(f"{spec['id']}: the credit of the file is not on the page")
    at = [page.find(mo) for mo in spec["months"]]
    if min(at) < 0 or at != sorted(at):
        sys.exit(f"{spec['id']}: the months of the panels are not on the page in this order")
    im = Image.open(os.path.join(RAW, spec["id"] + ".tif")).convert("RGB")
    rgb = np.asarray(im, dtype=int)
    line = (rgb[..., 0] == rgb[..., 1]) & (rgb[..., 1] == rgb[..., 2]) & (rgb[..., 0] >= 30)
    vert = runs(np.nonzero(line.mean(axis=0) > 0.5)[0])
    horiz = runs(np.nonzero(line.mean(axis=1) > 0.5)[0])
    if len(vert) != 5 or len(horiz) != 2:
        sys.exit(f"{spec['id']}: frame not found: columns {vert}, rows {horiz}")
    y0, y1 = horiz[0][1] + 1, horiz[1][0]
    grey = np.asarray(im.convert("L"), dtype=float)
    b = BETEL_BLOCK
    print(f"{spec['id']}: {im.size[0]}x{im.size[1]}, frame columns {vert}, rows {horiz}")
    for k in range(4):
        x0, x1 = vert[k][1] + 1, vert[k + 1][0]
        p = grey[y0:y1, x0:x1]
        g = grid(p, b)
        q = p - np.median(p)
        q[q < 0.1 * q.max()] = 0
        yy, xx = np.mgrid[0:q.shape[0], 0:q.shape[1]]
        cx, cy = float((q * xx).sum() / q.sum()), float((q * yy).sum() / q.sum())
        name = spec["files"][k] + ".csv"
        write_grid(os.path.join(EXTRACT, name), g,
                   f"Credit: {credit}{'' if credit.endswith('.') else '.'} {spec['id']} panel {k + 1} of 4 ({spec['months'][k]}), {spec['page']}, {CC}. "
                   f"Crop x {x0} to {x1 - 1}, y {y0} to {y1 - 1} of the {im.size[0]}x{im.size[1]} TIFF, grey "
                   f"(pillow luma), means of {b}x{b} blocks, {g.shape[1]}x{g.shape[0]} pixels, angular scale not stated")
        print(f"  panel {k + 1} {spec['months'][k]}: crop box ({x0}, {y0}, {x1}, {y1}), grid {g.shape[1]}x{g.shape[0]}, "
              f"light centroid ({to_grid(cx, b):.2f}, {to_grid(cy, b):.2f})")
        out.append(name)
        rows.append(dict(file=name, image_id=spec["id"], page=spec["page"], source_url=spec["url"],
                         source_size=f"{im.size[0]}x{im.size[1]}", crop_box=f"{x0} {y0} {x1} {y1}", block=b,
                         grid_w=g.shape[1], grid_h=g.shape[0], credit=credit, licence=CC, date=spec["months"][k],
                         arcsec_per_px="", arcsec_per_px_avm="", scale_from="not stated (no scale on the ESO page "
                         "or in the AVM of the file)", north_deg="0", east_deg="270", north_deg_avm="",
                         orient_from="Montarges et al. 2021, caption of Fig. 2 (North is up and East is left), of "
                                     "which these panels are a version",
                         target="light centroid (grey minus the median, pixels above a tenth of the peak)",
                         x=f(to_grid(cx, b), 2), y=f(to_grid(cy, b), 2), x_gaia="", y_gaia="", offset_arcsec=""))


def main() -> None:
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(EXTRACT, exist_ok=True)
    for key, (url, quotes) in COPYRIGHT.items():
        t = text(get([url], f"copyright-{key}.html"))
        for q in quotes:
            if q not in t:
                sys.exit(f"{url}: quoted sentence not found: {q[:60]}")
        print(f"{url}: the quoted licence sentences are on the page")
    out, rows, targets = [], [], []
    for spec in WEBB:
        webb(spec, out, rows, targets)
    betelgeuse(out, rows)
    for name, table in [("images.csv", rows), ("gaia-targets.csv", targets)]:
        with open(os.path.join(EXTRACT, name), "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(table[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(table)
        out.append(name)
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
