"""Fetch three maps of the cosmic microwave background, from COBE, WMAP and Planck, for A1 Chapter 12, and put them
on one Mollweide grid of the whole sky and on one patch of 20 x 20 degrees.

Sources, fetched on 2026-12-23:
1. COBE DMR, the 4-year sky maps in the HEALPix tessellation on NASA LAMBDA
   (https://lambda.gsfc.nasa.gov/product/cobe/dmr_4year_skymaps.html): the four channels 53A, 53B, 90A and 90B
   (mK, thermodynamic; Galactic coordinates; nested, Nside = 32, pixels of 1.8 degrees) and the "custom" Galaxy cut
   of the COBE team (dmr_gal_mask_4yr.fits, its column N_OBS: 1 kept, 0 cut). The page gives "Beam Size: 7 °".
   The maps cover 22 December 1989 to 21 December 1993 (the FITS header); the dipole of our motion is not in them.
   References: C. L. Bennett and others 1996, ApJ 464, L1; the first detection was Smoot and others 1992 (smoot1992).
2. WMAP, the nine-year Internal Linear Combination (ILC) map on NASA LAMBDA
   (https://lambda.gsfc.nasa.gov/product/wmap/dr5/ilc_map_info.html), wmap_ilc_9yr_v5.fits: mK, thermodynamic;
   Galactic; nested, Nside = 512 (pixels of 0.11 degrees); the page gives "Resolution: 1 °" (the ILC is smoothed to
   1 degree; the beams of WMAP are 0.22 to 0.88 degrees, W to K band). Data of 2001 to 2010 (the FITS header:
   STARTGMT 2001-222, ENDGMT 2010-221). Reference: Bennett and others 2013 (bennett2013).
3. Planck, the image "Planck CMB" of ESA, published on 21 March 2013
   (https://www.esa.int/ESA_Multimedia/Images/2013/03/Planck_CMB), the JPEG of 1920 x 960 pixels. The page says
   "Credits ESA and the Planck Collaboration" and "Licence CC BY-SA 3.0 IGO or ESA Standard Licence". It is a
   picture made for show, a Mollweide map in Galactic coordinates with l = 0 in the middle, coloured from blue (cold)
   through cream to dark red (hot), with no scale. Reference: Planck Collaboration 2014, Planck 2013 results I
   (planck2014).

What the script does (needs numpy and pillow):
- The Planck image to a number. Its colours lie along one curve in RGB, from blue (0, 0, 255) to dark red. A chain
  of 60 points, evenly spaced along the curve, is fitted to 100 000 pixels drawn at random (seed 1) inside the
  ellipse: 25 rounds of moving each point to the mean of the pixels nearest to it, smoothed (1/4, 1/2, 1/4) and
  spaced evenly again; the ends start at (0, 0, 255) and (100, 0, 0). Each pixel then gets the index of its nearest
  point, 0 (coldest) to 59 (hottest). The median distance of a pixel from its point is about 12 in RGB (the JPEG).
- The Mollweide grid: 240 x 120 cells over the whole ellipse, cell (j, i) from the top left, with its centre at
  x = ((i + 0.5) / 120 - 1) 2 sqrt 2 and y = (1 - (j + 0.5) / 60) sqrt 2, the Mollweide plane in which the ellipse
  is |x| <= 2 sqrt 2, |y| <= sqrt 2. The longitude l grows to the left, with l = 0 in the middle, and b grows upwards,
  as in the Planck image. Cells whose centre is outside the ellipse are left out. Each cell is 1.5 degrees wide on
  the equator.
  - Planck: the mean index of the 8 x 8 image pixels of the cell (the pixels outside the ellipse left out).
  - WMAP: the mean of the ILC pixels whose centre falls in the cell (about 140 a cell).
  - COBE: the four channels, weighted by the inverse of their variance in the kept sky (noise-dominated; weights
    close to 0.40, 0.30, 0.11, 0.19 for 53A, 53B, 90A, 90B), less a monopole and a dipole fitted to the kept sky, and
    then smoothed with a Gaussian of 7 degrees FWHM over the kept pixels only and evaluated at each cell centre
    (sum of w T / sum of w, w = exp(-theta^2 / (2 sigma^2))). The beam of 7 degrees and the smoothing of 7 degrees
    give an effective resolution of 10 degrees, as in the DMR images of LAMBDA ("These maps have been smoothed with a
    7 degree beam, giving an effective angular resolution of 10 degrees",
    https://lambda.gsfc.nasa.gov/product/cobe/dmr_image.html). Cells whose nearest HEALPix pixel is in the Galaxy cut
    are left out.
- The patch: 80 x 80 cells of 0.25 degrees on a gnomonic projection centred at l = 209, b = -57 (well outside the
  Galaxy cut), l to the left and b up. Planck: the index of the nearest image pixel. WMAP: the mean of the ILC pixels
  in each cell (about 5 a cell). COBE: the smoothed map evaluated at each cell centre.
- Checks: the Planck index of the 1.5-degree cells against the WMAP ILC: correlation above 0.9 (0.92; only 0.04 with
  l mirrored, which checks the orientation); the linear fit T_ILC = a + b g (g the Planck value of the extract) gives
  the approximate scale of the Planck image in microkelvin, written to images.csv. COBE against the ILC smoothed to
  the same 10 degrees, on the kept sky at |b| > 30: correlation above 0.5. The DMR dipole left after the COBE team's
  removal is below 0.05 mK in each channel.

What the script writes, in extract/:
- planck-mollweide.csv, wmap-mollweide.csv, cobe-mollweide.csv: the grids, as lines "row,first_col,hex" with two
  hexadecimal digits a cell, from first_col to the right; a row can have more than one line (the gaps of the cut).
  Planck: g = round(index * 255 / 59), 0 coldest to 255 hottest, no unit. WMAP: g = 128 + round(T / 3 uK), clipped to
  0 and 255. COBE: g = 128 + round(T / 1 uK), clipped.
- planck-patch.csv, wmap-patch.csv, cobe-patch.csv: the patches, in the same form.
- images.csv: one row a file, with its source, grid, coding of g, resolution, credit and licence, and the fits.
- planck-colours.csv: the 60 points of the chain (index, R, G, B), so that a figure can show the colours of ESA.

Run: python fetch.py  (needs numpy and pillow). The cache is $XDG_CACHE_HOME/physics3/cmb-maps.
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
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "cmb-maps")
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}
LAMBDA = "https://lambda.gsfc.nasa.gov"
DMR = {ch: (f"{LAMBDA}/data/cobe/dmr/hpx4/dmr_{ch}_imap_4yr.fits", sha) for ch, sha in [
    ("53a", "bd233d2f0b08421078cf2647e580f332086f5d291f53de260b3da1d2905f0e1d"),
    ("53b", "8c4d58dcb75accfa7c9017fb698a3bd6937f1ea3f9e1d8101fce71a54b721831"),
    ("90a", "a74736896dd9f021d166728d178377f8710166400891b5473a05d6f1668fbff0"),
    ("90b", "708f13c7266cd564a90003d8210f5cfabd0a2dc7c6df8c696aaa38a7ef720667")]}
MASK = (f"{LAMBDA}/data/cobe/dmr/hpx4/dmr_gal_mask_4yr.fits",
        "6b2d1eb6749b1e20a443d9131b7ddd695f744c686d189fb9c87af108ba8856c5")
ILC = (f"{LAMBDA}/data/map/dr5/dfp/ilc/wmap_ilc_9yr_v5.fits",
       "4501090f824f9140e916339f9e8e490333f6ffe4257a6ee6a02526c8640099a9")
ESA_PAGE = "https://www.esa.int/ESA_Multimedia/Images/2013/03/Planck_CMB"
ESA_JPG = ("https://media.esa.int/legacy/web/images/esa_multimedia/images/2013/03/planck_cmb/12583930-4-eng-GB/"
           "Planck_CMB.jpg", "75a2ecdd593ccaf092ffe7a594c5283fd6d6529ed084d063956deb8859ed4448")
PAGES = [
    (ESA_PAGE, "esa-planck-cmb.html", ["Credits ESA and the Planck Collaboration",
                                       "Licence CC BY-SA 3.0 IGO or ESA Standard Licence", "21 MAR. 2013",
                                       "The anisotropies of the Cosmic microwave background (CMB) as observed by Planck"]),
    (f"{LAMBDA}/product/wmap/dr5/ilc_map_info.html", "lambda-ilc.html",
     ["Internal Linear Combination (ILC) Map", "Nside=512", "Resolution: 1 °"]),
    (f"{LAMBDA}/product/cobe/dmr_4year_skymaps.html", "lambda-dmr-4yr.html",
     ["Nside=32", "Beam Size: 7 °", "'custom' Galaxy cut"]),
    (f"{LAMBDA}/product/cobe/dmr_image.html", "lambda-dmr-image.html",
     ["smoothed with a 7 degree beam, giving an effective angular resolution of 10 degrees",
      "Image Credit: NASA / COBE Science Team"]),
]
GW, GH = 240, 120                          # the Mollweide grid
PATCH = (209.0, -57.0, 80, 0.25)           # centre l, b (deg), cells a side, cell (deg)
R2 = math.sqrt(2)
NODES = 60
FWHM_DMR = 7.0                             # deg, the smoothing of the COBE map
FWHM_CHECK = math.sqrt(2 * 7.0 ** 2 - 1.0 ** 2)   # deg, the ILC (1 deg) brought to the 10 deg of COBE

_getaddrinfo = socket.getaddrinfo
socket.getaddrinfo = lambda *a, **k: sorted(_getaddrinfo(*a, **k), key=lambda x: x[0] != socket.AF_INET)


def download(url: str) -> bytes:
    for attempt in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=300) as r:
                return r.read()
        except (urllib.error.HTTPError, OSError):
            if attempt == 4:
                raise
        time.sleep(5 * (attempt + 1))
    raise OSError(url)


def get(url: str, sha: str | None = None) -> bytes:
    path = os.path.join(RAW, url.rsplit("/", 1)[1])
    if not os.path.exists(path):
        with open(path, "wb") as f:
            f.write(download(url))
    data = open(path, "rb").read()
    if sha is not None:
        got = hashlib.sha256(data).hexdigest()
        if got != sha:
            sys.exit(f"{url}: SHA-256 {got}, expected {sha}")
    return data


def page_text(url: str, name: str) -> str:
    path = os.path.join(RAW, name)
    if not os.path.exists(path):
        with open(path, "wb") as f:
            f.write(download(url))
    t = open(path, encoding="utf-8", errors="replace").read()
    t = re.sub(r"(?s)<(script|style)[^>]*>.*?</\1>", " ", t)
    return " ".join(html.unescape(re.sub(r"<[^>]*>", " ", t)).split())


# --- HEALPix (nested) and FITS -----------------------------------------------------------------------------------

JRLL = np.array([2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4])
JPLL = np.array([1, 3, 5, 7, 0, 2, 4, 6, 1, 3, 5, 7])


def compact(v: np.ndarray) -> np.ndarray:
    """The even bits of v, packed (the inverse of spreading the bits of an integer)."""
    v = v & 0x5555555555555555
    v = (v | (v >> 1)) & 0x3333333333333333
    v = (v | (v >> 2)) & 0x0F0F0F0F0F0F0F0F
    v = (v | (v >> 4)) & 0x00FF00FF00FF00FF
    v = (v | (v >> 8)) & 0x0000FFFF0000FFFF
    return (v | (v >> 16)) & 0x00000000FFFFFFFF


def pix2ang_nest(ns: int, pix: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """(colatitude, longitude) in radians of the centres of the nested HEALPix pixels pix (Gorski et al. 2005)."""
    pix = np.asarray(pix, dtype=np.int64)
    face, ipf = pix // (ns * ns), pix % (ns * ns)
    ix, iy = compact(ipf), compact(ipf >> 1)
    jr = JRLL[face] * ns - ix - iy - 1
    north, south = jr < ns, jr > 3 * ns
    nr = np.where(north, jr, np.where(south, 4 * ns - jr, ns))
    z = np.where(north, 1 - nr * nr / (3.0 * ns * ns),
                 np.where(south, nr * nr / (3.0 * ns * ns) - 1, (2 * ns - jr) * 2.0 / (3 * ns)))
    ks = np.where(north | south, 0, (jr - ns) & 1)
    jp = (JPLL[face] * nr + ix - iy + 1 + ks) // 2
    jp = np.where(jp > 4 * ns, jp - 4 * ns, np.where(jp < 1, jp + 4 * ns, jp))
    return np.arccos(np.clip(z, -1, 1)), (jp - (ks + 1) * 0.5) * (np.pi / 2) / nr


def hdus(data: bytes) -> list[tuple[dict, bytes]]:
    out, pos = [], 0
    while pos < len(data):
        cards = []
        while True:
            blk = data[pos:pos + 2880]
            pos += 2880
            cs = [blk[80 * i:80 * i + 80].decode("ascii", "replace") for i in range(36)]
            cards += cs
            if any(c.rstrip() == "END" for c in cs):
                break
        kv = {c[:8].strip(): c[10:].split("/")[0].strip().strip("'").strip() for c in cards if c[8:10] == "= "}
        size = 0
        if int(kv.get("NAXIS", "0")) > 0:
            size = abs(int(kv["BITPIX"])) // 8
            for i in range(1, int(kv["NAXIS"]) + 1):
                size *= int(kv[f"NAXIS{i}"])
        out.append((kv, data[pos:pos + size]))
        pos += (size + 2879) // 2880 * 2880
    return out


def hpx(data: bytes, nside: int) -> tuple[np.ndarray, np.ndarray, dict]:
    """The columns TEMPERATURE (mK) and N_OBS of a HEALPix map of LAMBDA, with the header of the table."""
    kv, body = hdus(data)[1]
    assert kv["ORDERING"] == "NESTED" and int(kv["NSIDE"]) == nside and kv["NAXIS1"] == "8", kv
    assert kv["TTYPE1"] == "TEMPERATURE" and kv["TTYPE2"] == "N_OBS" and kv["TFORM1"] == kv["TFORM2"] == "E"
    a = np.frombuffer(body, dtype=">f4").reshape(-1, 2).astype(float)
    assert len(a) == 12 * nside * nside
    return a[:, 0], a[:, 1], kv


def unit(theta: np.ndarray, phi: np.ndarray) -> np.ndarray:
    return np.stack([np.sin(theta) * np.cos(phi), np.sin(theta) * np.sin(phi), np.cos(theta)], axis=-1)


def unit_lb(l_deg: np.ndarray, b_deg: np.ndarray) -> np.ndarray:
    return unit(np.radians(90 - np.asarray(b_deg)), np.radians(np.asarray(l_deg)))


# --- projections -------------------------------------------------------------------------------------------------

def moll_forward(l_deg: np.ndarray, b_deg: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Mollweide x, y (|x| <= 2 sqrt 2, |y| <= sqrt 2) of (l, b), with l growing to the left and l = 0 at x = 0."""
    lat = np.radians(b_deg)
    lon = np.radians((np.asarray(l_deg) + 180) % 360 - 180)
    a = lat.copy()
    for _ in range(40):
        d = 2 + 2 * np.cos(2 * a)
        a = a - (2 * a + np.sin(2 * a) - np.pi * np.sin(lat)) / np.where(d < 1e-12, 1e-12, d)
    return -2 * R2 / np.pi * lon * np.cos(a), R2 * np.sin(a)


def moll_inverse(x: np.ndarray, y: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """(l, b) in degrees of the Mollweide point (x, y); l in [0, 360)."""
    a = np.arcsin(np.clip(y / R2, -1, 1))
    b = np.degrees(np.arcsin(np.clip((2 * a + np.sin(2 * a)) / np.pi, -1, 1)))
    lon = -np.pi * x / (2 * R2 * np.cos(a))
    return np.degrees(lon) % 360, b


def grid_centres() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    i, j = np.meshgrid(np.arange(GW), np.arange(GH))
    x = ((i + 0.5) / (GW / 2) - 1) * 2 * R2
    y = (1 - (j + 0.5) / (GH / 2)) * R2
    return x, y, (x / (2 * R2)) ** 2 + (y / R2) ** 2 < 1


def patch_centres() -> tuple[np.ndarray, np.ndarray]:
    """(l, b) in degrees of the cell centres of the gnomonic patch, l growing to the left."""
    l0, b0, n, d = PATCH
    i, j = np.meshgrid(np.arange(n), np.arange(n))
    xi = np.radians(((n - 1) / 2 - i) * d)
    eta = np.radians(((n - 1) / 2 - j) * d)
    rho = np.hypot(xi, eta)
    c = np.arctan(rho)
    p0, s0 = np.radians(b0), np.sin(np.radians(b0))
    rho = np.where(rho == 0, 1e-300, rho)
    b = np.arcsin(np.cos(c) * s0 + eta * np.sin(c) * np.cos(p0) / rho)
    l = np.radians(l0) + np.arctan2(xi * np.sin(c), rho * np.cos(p0) * np.cos(c) - eta * s0 * np.sin(c))
    return np.degrees(l) % 360, np.degrees(b)


def patch_forward(l_deg: np.ndarray, b_deg: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Cell (i, j) of the patch (as floats) of (l, b), and whether the point is on the near side."""
    l0, b0, n, d = PATCH
    l, b = np.radians(l_deg), np.radians(b_deg)
    dl = l - math.radians(l0)
    p0 = math.radians(b0)
    cosc = math.sin(p0) * np.sin(b) + math.cos(p0) * np.cos(b) * np.cos(dl)
    ok = cosc > 0.9
    cosc = np.where(ok, cosc, 1)
    xi = np.cos(b) * np.sin(dl) / cosc
    eta = (math.cos(p0) * np.sin(b) - math.sin(p0) * np.cos(b) * np.cos(dl)) / cosc
    return (n - 1) / 2 - np.degrees(xi) / d, (n - 1) / 2 - np.degrees(eta) / d, ok


# --- the maps ----------------------------------------------------------------------------------------------------

def spaced(a: np.ndarray, n: int) -> np.ndarray:
    """n points spaced evenly along the polyline a."""
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(a, axis=0), axis=1))]
    t = np.linspace(0, s[-1], n)
    return np.stack([np.interp(t, s, a[:, k]) for k in range(a.shape[1])], axis=1)


def planck(jpg: bytes) -> tuple[np.ndarray, np.ndarray, np.ndarray, float]:
    """The chain of colours, the index of each pixel (H x W), the mask of the ellipse and the median distance."""
    import io
    im = np.asarray(Image.open(io.BytesIO(jpg)).convert("RGB")).astype(np.float32)
    h, w, _ = im.shape
    assert (w, h) == (1920, 960), (w, h)
    xx, yy = np.meshgrid(((np.arange(w) + 0.5) / (w / 2) - 1) * 2 * R2, (1 - (np.arange(h) + 0.5) / (h / 2)) * R2)
    ins = (xx / (2 * R2)) ** 2 + (yy / R2) ** 2 < 1
    white = (im.min(axis=2) >= 235) & (np.ptp(im, axis=2) < 12)
    assert white[~ins].mean() > 0.95 and white[ins].mean() < 0.01, (white[~ins].mean(), white[ins].mean())
    px = im[ins]
    smp = px[np.random.default_rng(1).choice(len(px), 100000, replace=False)]
    start = np.array([(0, 0, 255), (40, 88, 248), (88, 168, 248), (136, 216, 248), (200, 232, 232),
                      (248, 232, 184), (248, 216, 120), (248, 184, 56), (220, 120, 20), (160, 50, 10),
                      (100, 0, 0)], float)
    nodes = spaced(start, NODES)
    for _ in range(25):
        k = ((smp[:, None, :] - nodes[None, :, :].astype(np.float32)) ** 2).sum(-1).argmin(1)
        new = nodes.copy()
        for j in range(NODES):
            sel = smp[k == j]
            if len(sel) > 20:
                new[j] = sel.mean(0)
        sm = new.copy()
        sm[1:-1] = 0.25 * new[:-2] + 0.5 * new[1:-1] + 0.25 * new[2:]
        nodes = spaced(sm, NODES)
    flat = im.reshape(-1, 3)
    idx = np.empty(len(flat), np.float32)
    dist = np.empty(len(flat), np.float32)
    nf = nodes.astype(np.float32)
    for i in range(0, len(flat), 100000):
        d = ((flat[i:i + 100000, None, :] - nf[None, :, :]) ** 2).sum(-1)
        idx[i:i + 100000] = d.argmin(1)
        dist[i:i + 100000] = np.sqrt(d.min(1))
    med = float(np.median(dist.reshape(h, w)[ins]))
    assert med < 16, med
    assert nodes[0][2] > 200 and nodes[0][0] < 30 and nodes[-1][0] > 70 and nodes[-1][2] < 30, nodes[[0, -1]]
    return nodes, idx.reshape(h, w), ins, med


def smooth_at(vec_src: np.ndarray, vals: np.ndarray, vec_dst: np.ndarray, fwhm: float) -> np.ndarray:
    """The Gaussian mean (FWHM in degrees) of vals at the source directions, at each destination direction."""
    sig = math.radians(fwhm) / math.sqrt(8 * math.log(2))
    out = np.empty(len(vec_dst))
    for i in range(0, len(vec_dst), 1000):
        cosang = np.clip(vec_dst[i:i + 1000] @ vec_src.T, -1, 1)
        wt = np.exp(-np.arccos(cosang) ** 2 / (2 * sig ** 2))
        out[i:i + 1000] = (wt @ vals) / wt.sum(1)
    return out


def hexrows(g: np.ndarray, keep: np.ndarray) -> list[tuple[int, int, str]]:
    """The kept cells of each row as runs (row, first column, hex)."""
    out = []
    for j in range(g.shape[0]):
        i, n = 0, g.shape[1]
        while i < n:
            if not keep[j, i]:
                i += 1
                continue
            e = i
            while e + 1 < n and keep[j, e + 1]:
                e += 1
            out.append((j, i, bytes(int(v) for v in g[j, i:e + 1]).hex()))
            i = e + 1
    return out


def write_grid(name: str, comment: str, g: np.ndarray, keep: np.ndarray) -> None:
    with open(os.path.join(EXTRACT, name), "w", newline="") as f:
        f.write("# " + comment + "\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["row", "first_col", "hex"])
        w.writerows(hexrows(g, keep))


def code(t_uk: np.ndarray, step: float) -> tuple[np.ndarray, int]:
    g = 128 + np.round(t_uk / step)
    return np.clip(g, 0, 255).astype(int), int(((g < 0) | (g > 255)).sum())


def main() -> None:
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(EXTRACT, exist_ok=True)
    for url, name, quotes in PAGES:
        t = page_text(url, name)
        for q in quotes:
            if " ".join(q.split()) not in t:
                sys.exit(f"{url}: the text {q!r} is not on the page; check the terms again")
    print("pages checked")

    # COBE DMR
    ns = 32
    th, ph = pix2ang_nest(ns, np.arange(12 * ns * ns))
    vec = unit(th, ph)
    b_pix = 90 - np.degrees(th)
    _, keep, _ = hpx(get(*MASK), ns)
    keep = keep > 0.5
    assert keep.sum() == 7880 and np.abs(b_pix[keep]).min() > 20, (keep.sum(), np.abs(b_pix[keep]).min())
    chans, var, kvs = {}, {}, {}
    A = np.column_stack([np.ones(keep.sum()), vec[keep]])
    for ch, (url, sha) in DMR.items():
        t, _, kv = hpx(get(url, sha), ns)
        c, *_ = np.linalg.lstsq(A, t[keep], rcond=None)
        assert np.linalg.norm(c[1:]) < 0.05, (ch, c)          # mK: the dipole is out of the maps
        chans[ch] = t
        var[ch] = float(np.var(t[keep]))
    wts = {ch: (1 / v) / sum(1 / u for u in var.values()) for ch, v in var.items()}
    dmr = sum(wts[ch] * chans[ch] for ch in chans) * 1000      # uK
    c, *_ = np.linalg.lstsq(A, dmr[keep], rcond=None)
    dmr = dmr - np.column_stack([np.ones(len(dmr)), vec]) @ c
    x, y, inside = grid_centres()
    gl, gb = moll_inverse(x[inside], y[inside])
    gvec = unit_lb(gl, gb)
    nearest = np.concatenate([np.argmax(gvec[i:i + 1000] @ vec.T, axis=1) for i in range(0, len(gvec), 1000)])
    cobe_keep = np.zeros((GH, GW), bool)
    cobe_keep[inside] = keep[nearest]
    cut_vec = vec[~keep]
    cobe = np.zeros((GH, GW))
    cobe[inside] = smooth_at(vec[keep], dmr[keep], gvec, FWHM_DMR)
    pl, pb = patch_centres()
    pvec = unit_lb(pl.ravel(), pb.ravel())
    cobe_patch = smooth_at(vec[keep], dmr[keep], pvec, FWHM_DMR).reshape(pl.shape)
    assert np.degrees(np.arccos(np.clip(np.max(pvec @ cut_vec.T, axis=1), -1, 1))).min() > 15

    # WMAP ILC
    t, _, kv = hpx(get(*ILC), 512)
    assert kv.get("EXTNAME") == "Archive Map Table"
    ilc = t * 1000                                             # uK
    th5, ph5 = pix2ang_nest(512, np.arange(len(ilc)))
    l5, b5 = np.degrees(ph5), 90 - np.degrees(th5)
    mx, my = moll_forward(l5, b5)
    ci = np.clip(((mx / (2 * R2) + 1) / 2 * GW).astype(int), 0, GW - 1)
    cj = np.clip(((1 - my / R2) / 2 * GH).astype(int), 0, GH - 1)
    s = np.bincount(cj * GW + ci, weights=ilc, minlength=GW * GH)
    n = np.bincount(cj * GW + ci, minlength=GW * GH)
    wmap = (s / np.maximum(n, 1)).reshape(GH, GW)
    n = n.reshape(GH, GW)
    assert (n[inside] > 0).all() and np.median(n[inside]) > 90, np.median(n[inside])
    pi_, pj_, near = patch_forward(l5, b5)
    pn = PATCH[2]
    okp = near & (pi_ > -0.5) & (pi_ < pn - 0.5) & (pj_ > -0.5) & (pj_ < pn - 0.5)
    k = np.round(pj_[okp]).astype(int) * pn + np.round(pi_[okp]).astype(int)
    sp = np.bincount(k, weights=ilc[okp], minlength=pn * pn)
    npp = np.bincount(k, minlength=pn * pn)
    assert npp.min() >= 2, npp.min()
    wmap_patch = (sp / npp).reshape(pn, pn)

    # the check of COBE against the ILC at 10 degrees, on the kept sky at |b| > 30
    ilc32 = ilc.reshape(-1, 256).mean(1)                       # nested: the 256 children of each Nside 32 pixel
    hi = keep & (np.abs(b_pix) > 30)
    ilc10 = smooth_at(vec, ilc32, vec[hi], FWHM_CHECK)
    dmr10 = smooth_at(vec[keep], dmr[keep], vec[hi], FWHM_DMR)
    r_cobe = float(np.corrcoef(ilc10, dmr10)[0, 1])
    assert r_cobe > 0.5, r_cobe

    # Planck
    jpg = get(*ESA_JPG)
    nodes, idx, ins, med = planck(jpg)
    blk = 8
    sw = (idx * ins).reshape(GH, blk, GW, blk).sum((1, 3))
    nw = ins.reshape(GH, blk, GW, blk).sum((1, 3))
    pmean = sw / np.maximum(nw, 1)
    assert (nw[inside] > 0).all()
    pg = np.round(pmean * 255 / (NODES - 1)).astype(int)
    full = inside & (nw == blk * blk)
    r = float(np.corrcoef(pg[full], wmap[full])[0, 1])
    rm = float(np.corrcoef(pg[:, ::-1][full & full[:, ::-1]], wmap[full & full[:, ::-1]])[0, 1])
    assert r > 0.9 and abs(rm) < 0.2, (r, rm)
    slope, icept = np.polyfit(pg[full], wmap[full], 1)
    resid = float(np.std(wmap[full] - (icept + slope * pg[full])))
    # the patch: the nearest image pixel
    mxp, myp = moll_forward(pl, pb)
    ii = np.clip(((mxp / (2 * R2) + 1) / 2 * 1920).astype(int), 0, 1919)
    jj = np.clip(((1 - myp / R2) / 2 * 960).astype(int), 0, 959)
    planck_patch = np.round(idx[jj, ii] * 255 / (NODES - 1)).astype(int)

    # write
    wg, wclip = code(wmap, 3.0)
    cg, cclip = code(cobe, 1.0)
    wpg, wpclip = code(wmap_patch, 3.0)
    cpg, cpclip = code(cobe_patch, 1.0)
    allp = np.ones((pn, pn), bool)
    moll = "Mollweide, Galactic, l = 0 in the middle and growing to the left, 240 x 120 cells of 1.5 deg at the equator"
    ptch = (f"gnomonic, centre l = {PATCH[0]:g}, b = {PATCH[1]:g}, l to the left, {pn} x {pn} cells of "
            f"{PATCH[3]:g} deg")
    cr_p = "ESA and the Planck Collaboration, CC BY-SA 3.0 IGO"
    cr_w = "NASA / WMAP Science Team (LAMBDA)"
    cr_c = "NASA / COBE Science Team (LAMBDA)"
    files = [
        ("planck-mollweide.csv", pg, inside, moll, cr_p, "g = round(index * 255 / 59), 0 coldest, 255 hottest; "
         f"about T = {icept:.1f} + {slope:.3f} g uK (fit to the WMAP ILC)"),
        ("wmap-mollweide.csv", wg, inside, moll, cr_w, "T = 3 (g - 128) uK"),
        ("cobe-mollweide.csv", cg, cobe_keep, moll, cr_c, "T = (g - 128) uK; the Galaxy cut left out"),
        ("planck-patch.csv", planck_patch, allp, ptch, cr_p, "g = round(index * 255 / 59), as the Mollweide grid"),
        ("wmap-patch.csv", wpg, allp, ptch, cr_w, "T = 3 (g - 128) uK"),
        ("cobe-patch.csv", cpg, allp, ptch, cr_c, "T = (g - 128) uK"),
    ]
    for name, g, kp, proj, cr, cd in files:
        write_grid(name, f"{cr}. {proj}. {cd}. By data/A1/cmb-maps/fetch.py.", g, kp)
    with open(os.path.join(EXTRACT, "planck-colours.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["index", "r", "g", "b"])
        w.writerows([[i, *[int(round(v)) for v in nd]] for i, nd in enumerate(nodes)])
    meta = [
        dict(file="planck-mollweide.csv", mission="Planck", source=ESA_JPG[0], source_page=ESA_PAGE,
             grid=f"{GW}x{GH}", coding=files[0][5], resolution="5 arcmin (the map of Planck); the JPEG has "
             "0.19 deg pixels; a cell is the mean of 8 x 8 pixels", credit="ESA and the Planck Collaboration",
             licence="CC BY-SA 3.0 IGO", date="2013-03-21",
             note=f"colour index along a chain of {NODES} colours (median RGB distance {med:.1f}); against the WMAP "
                  f"ILC on {int(full.sum())} full cells: r = {r:.3f} (l mirrored: {rm:.3f}), T = {icept:.1f} + "
                  f"{slope:.3f} g uK, residual rms {resid:.1f} uK"),
        dict(file="wmap-mollweide.csv", mission="WMAP", source=ILC[0], source_page=PAGES[1][0], grid=f"{GW}x{GH}",
             coding=files[1][5], resolution="1 deg (the ILC map); beams 0.22 to 0.88 deg", credit=cr_w,
             licence="NASA, public", date="2001 to 2010",
             note=f"mean of {int(np.median(n[inside]))} ILC pixels a cell (median); {wclip} cells clipped"),
        dict(file="cobe-mollweide.csv", mission="COBE DMR", source=", ".join(u for u, _ in DMR.values()),
             source_page=PAGES[2][0], grid=f"{GW}x{GH}", coding=files[2][5],
             resolution="7 deg beam, smoothed with 7 deg: 10 deg", credit=cr_c, licence="NASA, public",
             date="1989-12-22 to 1993-12-21",
             note="weights " + ", ".join(f"{ch} {wts[ch]:.3f}" for ch in wts) + f"; monopole and dipole of the kept "
                  f"sky removed ({c[0]:.1f} uK, {np.linalg.norm(c[1:]):.1f} uK); {cclip} cells clipped; against "
                  f"the ILC at 10 deg, |b| > 30: r = {r_cobe:.3f}"),
        dict(file="planck-patch.csv", mission="Planck", source=ESA_JPG[0], source_page=ESA_PAGE,
             grid=f"{pn}x{pn}", coding=files[3][5], resolution="as planck-mollweide.csv; nearest JPEG pixel",
             credit="ESA and the Planck Collaboration", licence="CC BY-SA 3.0 IGO", date="2013-03-21", note=ptch),
        dict(file="wmap-patch.csv", mission="WMAP", source=ILC[0], source_page=PAGES[1][0], grid=f"{pn}x{pn}",
             coding=files[4][5], resolution="1 deg", credit=cr_w, licence="NASA, public", date="2001 to 2010",
             note=f"{ptch}; at least {int(npp.min())} ILC pixels a cell; {wpclip} cells clipped"),
        dict(file="cobe-patch.csv", mission="COBE DMR", source="as cobe-mollweide.csv", source_page=PAGES[2][0],
             grid=f"{pn}x{pn}", coding=files[5][5], resolution="10 deg", credit=cr_c, licence="NASA, public",
             date="1989-12-22 to 1993-12-21", note=f"{ptch}; {cpclip} cells clipped"),
    ]
    with open(os.path.join(EXTRACT, "images.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(meta[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(meta)

    names = sorted(os.listdir(EXTRACT))
    sums = [f"{hashlib.sha256(open(os.path.join(EXTRACT, nm), 'rb').read()).hexdigest()}  extract/{nm}"
            for nm in names]
    path = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(path):
        old = open(path).read().split("\n")
        print("the extract is as before" if [s for s in old if s] == sums else
              "the extract changed:\n" + "\n".join(sums))
    else:
        with open(path, "w") as f:
            f.write("\n".join(sums) + "\n")
    print(f"Planck: chain median distance {med:.1f}; r = {r:.3f} (mirrored {rm:.3f}); T = {icept:.1f} + "
          f"{slope:.3f} g uK, resid {resid:.1f} uK; g from {pg[inside].min()} to {pg[inside].max()}")
    print(f"WMAP: cells {int(inside.sum())}, median {int(np.median(n[inside]))} pixels, T from "
          f"{wmap[inside].min():.0f} to {wmap[inside].max():.0f} uK, rms {wmap[inside].std():.0f}; clipped {wclip}")
    print("COBE: weights", {k: round(v, 3) for k, v in wts.items()}, f"mono/dipole {c[0]:.1f}/"
          f"{np.linalg.norm(c[1:]):.1f} uK; kept cells {int(cobe_keep.sum())}; T from "
          f"{cobe[cobe_keep].min():.0f} to {cobe[cobe_keep].max():.0f} uK, rms {cobe[cobe_keep].std():.0f}; "
          f"r with ILC {r_cobe:.3f}")
    print(f"patch: COBE rms {cobe_patch.std():.0f}, WMAP rms {wmap_patch.std():.0f} uK, Planck g "
          f"{planck_patch.min()} to {planck_patch.max()}")


if __name__ == "__main__":
    main()
