"""Fetch the first images of the two black holes seen by the Event Horizon Telescope (EHT), M87* (ESO image eso1907a,
released 10 April 2019) and Sagittarius A* (ESO image eso2208-eht-mwa, released 12 May 2022), for A1 Chapter 9;
measure the ring of each, set the angular scale from the published diameter of the ring, and turn the images into
small grey grids cut to the same field of view.

Sources, fetched on 2026-12-23:
1. The image pages https://www.eso.org/public/images/eso1907a/ and https://www.eso.org/public/images/eso2208-eht-mwa/
   and the ESO copyright page https://www.eso.org/public/outreach/copyright/ (only to check that the credit line of
   each file and the licence sentences quoted in LICENSE.md are on them).
2. The images: the "Publication JPEG" of each (4000 x 2330 and 4000 x 4000 pixels), from
   https://cdn.eso.org/images/publicationjpg/. Their SHA-256 is checked. The credit line is read from the XMP of the
   file (photoshop:Credit), and the AVM scale (avm:Spatial.Scale, degrees per pixel of an image of
   avm:Spatial.ReferenceDimension pixels) is read as a check.
3. The diameters of the rings, from the papers (not downloaded): 42 +- 3 microarcseconds for M87* (Event Horizon
   Telescope Collaboration, ApJL 875, L1, 2019, abstract) and 51.8 +- 2.3 microarcseconds for Sgr A* (Event Horizon
   Telescope Collaboration, ApJL 930, L12, 2022, abstract).

What the script does (needs numpy and pillow):
- Grey value: the luma of pillow, L = 0.299 R + 0.587 G + 0.114 B (0 to 255), of a colour picture made for show.
- The ring: the image is averaged in blocks of 8 x 8 pixels. From a first centre (the centroid of the grey above 30),
  the grey is sampled along 72 rays, 5 degrees apart, from 0.3 to 2 times the first radius (the peak of the mean
  radial profile), and on each ray the radius of the brightest point is found. A circle is fitted to these 72 points
  by least squares (the algebraic fit of Kasa); points more than 3 times the median distance from it are dropped, and
  the fit is done again from the new centre until nothing changes. The diameter of the fitted circle is the ring
  diameter in pixels of the JPEG.
- The scale: the published ring diameter divided by the measured one, in microarcseconds per pixel. The published
  diameters come from fits of ring models to the data, not from these pictures, so the scale is uncertain by about
  the error of the published diameter (7 percent for M87*, 4 percent for Sgr A*) and by how well the ridge of the
  picture follows the ring of the models. The AVM scale is printed and written as a check: for Sgr A* it agrees to
  0.2 percent; for M87* it is 12 percent smaller (it would make the ring 37 microarcseconds across, against 42 +- 3
  published). The book quotes the published diameters, so the scale from them is the one used.
- Grids: a square of FIELD = 100 microarcseconds around the fitted centre is cut from each image and averaged in
  blocks of b x b pixels, b chosen so that the grid has about 120 pixels on a side; the pixels left over at the
  right and at the bottom are dropped. Format as in data/A1/jwst-images: a comment line (#) with the credit, then
  row,first_col,hex, one line per row with two hex digits per pixel (first_col is always 0). North is up and east is
  to the left in both pictures (the AVM rotation is 0).

Run: python fetch.py  (needs numpy and pillow). The cache is $XDG_CACHE_HOME/physics3/eht-images.
"""
import csv
import hashlib
import html
import io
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
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "eht-images")
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}
FIELD = 100.0          # microarcseconds, the side of the square cut from each image
GRID = 120             # about this many grid pixels on a side
UAS_PER_DEG = 3.6e9

IMAGES = [
    dict(key="m87", id="eso1907a", page="https://www.eso.org/public/images/eso1907a/",
         url="https://cdn.eso.org/images/publicationjpg/eso1907a.jpg",
         sha="9b82865f14efc6d001d97d9eb6215e18de5f2ba8322b513f1673e2e2b2dca341",
         date="2019-04-10 (release); observed April 2017", diameter=42.0, diameter_err=3.0,
         diameter_from="EHT Collaboration 2019, ApJL 875, L1 (eht2019), abstract"),
    dict(key="sgra", id="eso2208-eht-mwa", page="https://www.eso.org/public/images/eso2208-eht-mwa/",
         url="https://cdn.eso.org/images/publicationjpg/eso2208-eht-mwa.jpg",
         sha="3159ee12483537601dcc65a24ad7a5f2283537bba2ea6e0cf3b5dc11a6a4aab4",
         date="2022-05-12 (release); observed April 2017", diameter=51.8, diameter_err=2.3,
         diameter_from="EHT Collaboration 2022, ApJL 930, L12 (eht2022), abstract"),
]
COPYRIGHT = ("https://www.eso.org/public/outreach/copyright/", [
    "are licensed under a Creative Commons Attribution 4.0 International License , and may on a non-exclusive "
    "basis be reproduced without fee provided the credit is clear and visible.",
    "The license allows to modify ESO material, provided that you indicate what those modifications are."])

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


def get(url: str, name: str) -> bytes:
    path = os.path.join(RAW, name)
    if not os.path.exists(path):
        data = download(url)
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


def blocks(a: np.ndarray, b: int) -> np.ndarray:
    h, w = a.shape[0] // b, a.shape[1] // b
    return a[:h * b, :w * b].reshape(h, b, w, b).mean(axis=(1, 3))


def sample(a: np.ndarray, x: np.ndarray, y: np.ndarray) -> np.ndarray:
    """Bilinear interpolation of a at (x, y), pixel centres at integers; outside the image gives 0."""
    h, w = a.shape
    x0, y0 = np.floor(x).astype(int), np.floor(y).astype(int)
    fx, fy = x - x0, y - y0
    ok = (x0 >= 0) & (y0 >= 0) & (x0 < w - 1) & (y0 < h - 1)
    x0, y0 = np.clip(x0, 0, w - 2), np.clip(y0, 0, h - 2)
    v = (a[y0, x0] * (1 - fx) * (1 - fy) + a[y0, x0 + 1] * fx * (1 - fy) + a[y0 + 1, x0] * (1 - fx) * fy
         + a[y0 + 1, x0 + 1] * fx * fy)
    return np.where(ok, v, 0.0)


def kasa(x: np.ndarray, y: np.ndarray) -> tuple[float, float, float]:
    """The least squares circle x^2 + y^2 + D x + E y + F = 0 through the points: centre and radius."""
    m = np.stack([x, y, np.ones_like(x)], axis=1)
    d, e, f = np.linalg.lstsq(m, -(x * x + y * y), rcond=None)[0]
    cx, cy = -d / 2, -e / 2
    return cx, cy, math.sqrt(cx * cx + cy * cy - f)


def ring(g: np.ndarray) -> dict:
    """Fit the ring of the picture g (grey, full size): centre, radius in pixels of g, rms and number of rays kept."""
    b0 = 8
    a = blocks(g, b0)
    w = np.clip(a - 30, 0, None)
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    cx, cy = (w * xx).sum() / w.sum(), (w * yy).sum() / w.sum()
    r = np.hypot(xx - cx, yy - cy).astype(int)
    prof = np.bincount(r.ravel(), a.ravel()) / np.bincount(r.ravel())
    r0 = float(np.argmax(prof[: int(min(a.shape) / 2)]))
    th = np.radians(np.arange(0, 360, 5.0))
    keep = np.ones(len(th), bool)
    for _ in range(20):
        rr = np.linspace(0.3 * r0, 2.0 * r0, 400)
        xs = cx + np.cos(th)[:, None] * rr[None, :]
        ys = cy + np.sin(th)[:, None] * rr[None, :]
        v = sample(a, xs, ys)
        rk = rr[np.argmax(v, axis=1)]
        px, py = cx + np.cos(th) * rk, cy + np.sin(th) * rk
        for _ in range(10):
            ncx, ncy, nr = kasa(px[keep], py[keep])
            dist = np.abs(np.hypot(px - ncx, py - ncy) - nr)
            new = dist <= max(3 * np.median(dist[keep]), 0.5)
            if (new == keep).all():
                break
            keep = new
        done = abs(ncx - cx) < 1e-3 and abs(ncy - cy) < 1e-3 and abs(nr - r0) < 1e-3
        cx, cy, r0 = ncx, ncy, nr
        if done:
            break
    rms = float(np.sqrt(np.mean(dist[keep] ** 2)))
    # back to the pixels of g: block centre (i) is at b0 i + (b0 - 1) / 2
    return dict(x=b0 * cx + (b0 - 1) / 2, y=b0 * cy + (b0 - 1) / 2, r=b0 * r0, rms=b0 * rms, n=int(keep.sum()))


def write_grid(path: str, img: np.ndarray, comment: str) -> None:
    with open(path, "w", newline="") as f:
        f.write(f"# {comment}\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["row", "first_col", "hex"])
        for i, row in enumerate(img):
            w.writerow([i, 0, "".join(f"{int(v):02x}" for v in row)])


def main() -> None:
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(EXTRACT, exist_ok=True)
    url, sentences = COPYRIGHT
    page = text(get(url, "eso-copyright.html"))
    for s in sentences:
        if s not in page:
            sys.exit(f"not on the ESO copyright page: {s}")
    rows = []
    for spec in IMAGES:
        data = get(spec["url"], spec["id"] + ".jpg")
        got = hashlib.sha256(data).hexdigest()
        if got != spec["sha"]:
            sys.exit(f"{spec['id']}: SHA-256 {got}, expected {spec['sha']}")
        x = xmp(data)
        credit = xmp_attr(x, "photoshop:Credit")
        pg = text(get(spec["page"], spec["id"] + ".html"))
        if not credit or f"Credit: {credit}" not in pg:
            sys.exit(f"{spec['id']}: the credit of the file is not on the page")
        rot = xmp_attr(x, "avm:Spatial.Rotation")
        scale = xmp_seq(x, "avm:Spatial.Scale")
        dim = xmp_seq(x, "avm:Spatial.ReferenceDimension")
        im = Image.open(io.BytesIO(data)).convert("RGB")
        g = np.asarray(im.convert("L"), dtype=float)
        h, w = g.shape
        fit = ring(g)
        uas_px = spec["diameter"] / (2 * fit["r"])
        avm_px = abs(scale[1]) * UAS_PER_DEG * dim[0] / w if scale and dim else float("nan")
        half = FIELD / 2 / uas_px
        b = max(1, round(2 * half / GRID))
        n = int(2 * half // b)
        x0, y0 = int(round(fit["x"] - n * b / 2)), int(round(fit["y"] - n * b / 2))
        assert x0 >= 0 and y0 >= 0 and x0 + n * b <= w and y0 + n * b <= h, (spec["id"], x0, y0, n, b)
        crop = g[y0:y0 + n * b, x0:x0 + n * b]
        grid = np.rint(blocks(crop, b)).astype(int)
        name = f"{spec['key']}-{spec['id']}.csv"
        write_grid(os.path.join(EXTRACT, name), grid,
                   f"{credit}; {spec['id']}, grey (luma), {b} x {b} block means, {FIELD:g} microarcsec square, CC BY 4.0")
        # the ring in grid pixels: centre (I, J) of grid pixel at crop pixel b J + (b - 1) / 2
        gx, gy = (fit["x"] - x0 - (b - 1) / 2) / b, (fit["y"] - y0 - (b - 1) / 2) / b
        rows.append(dict(file=name, image_id=spec["id"], page=spec["page"], source_url=spec["url"],
                         source_size=f"{w}x{h}", crop_box=f"{x0} {y0} {x0 + n * b} {y0 + n * b}", block=b,
                         grid_w=grid.shape[1], grid_h=grid.shape[0], credit=credit, licence="CC BY 4.0",
                         date=spec["date"], ring_diameter_uas=spec["diameter"],
                         ring_diameter_err_uas=spec["diameter_err"], ring_from=spec["diameter_from"],
                         ring_x=f"{gx:.2f}", ring_y=f"{gy:.2f}", ring_diameter_px=f"{2 * fit['r'] / b:.2f}",
                         ring_fit=f"circle fit to the brightest points of {fit['n']} of 72 rays (rms "
                                  f"{fit['rms'] / b:.2f} grid pixels)",
                         uas_per_px=f"{uas_px * b:.4f}", uas_per_px_avm=f"{avm_px * b:.4f}",
                         scale_from="published ring diameter over the measured one; AVM scale as a check",
                         north_deg=0, east_deg=270, rotation_avm=rot))
        print(f"{spec['id']}: ring centre ({fit['x']:.1f}, {fit['y']:.1f}) px, diameter {2 * fit['r']:.1f} px of the "
              f"JPEG (rms {fit['rms']:.1f} px, {fit['n']} rays); scale {uas_px:.5f} uas/px, AVM {avm_px:.5f} uas/px "
              f"(ratio {avm_px / uas_px:.3f}); the AVM scale gives a ring of {2 * fit['r'] * avm_px:.1f} uas; grid "
              f"{grid.shape[1]} x {grid.shape[0]}, block {b}, {uas_px * b:.4f} uas per grid pixel")
    with open(os.path.join(EXTRACT, "images.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    out = sorted(os.listdir(EXTRACT))
    sums = os.path.join(HERE, "SHA256SUMS")
    new = "".join(f"{hashlib.sha256(open(os.path.join(EXTRACT, p), 'rb').read()).hexdigest()}  extract/{p}\n"
                  for p in out)
    if os.path.exists(sums):
        old = open(sums).read()
        print("the extract is as before" if old == new else f"a checksum changed:\nnow\n{new}before\n{old}")
    else:
        with open(sums, "w") as f:
            f.write(new)


if __name__ == "__main__":
    main()
