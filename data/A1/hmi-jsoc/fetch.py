"""Fetch one HMI intensity image of the Sun with its limb darkening, and one HMI magnetogram, both of 8 May 2024 at
0h TAI, from the Joint Science Operations Center (JSOC) of the SDO at Stanford, for A1 Chapter 7 (the limb darkening
and the sunspot NOAA 13664 with its magnetic field, sec:str-surface).

Sources, fetched on 2026-12-23:
1. https://jsoc1.stanford.edu/data/hmi/GS_intensity/2024/05/08/hmi.Ic_2024.05.08_00:00:00_TAI_4096x4096.gif: the
   HMI continuum intensity near the Fe I line at 6173 angstrom, 4096 x 4096 pixels of 0.5 arcsec, as 8-bit grey
   values. The limb darkening is not removed. The grey value is not a calibrated intensity: the page gives no scale,
   and the grey value falls towards the limb faster than the intensity does.
2. https://jsoc1.stanford.edu/data/hmi/fits/2024/05/08/hmi.M_720s.20240508_000000_TAI.fits: the line-of-sight
   magnetic field of the HMI series hmi.M_720s, 1024 x 1024 pixels of about 2 arcsec, in gauss, as a FITS file with a
   tile-compressed image (needs astropy to read).

Both images have the solar north up and the east to the left (the FITS keyword CROTA2 is 0.013 degree; the GIF was
checked against the positions of the spots in ../sdo-hmi/extract/spots.csv).

What the script does:
- The disk of the GIF: the mean of each block of 4 x 4 pixels, the pixels brighter than 8, and their centroid and the
  radius of a disk of the same area (in pixels of the 4096 image, where pixel (row i, column j) has its centre at
  x = j, y = i).
- extract/ic-disk.csv: the GIF as a 256 x 256 grey image, the mean of each block of 16 x 16 pixels, rounded, with
  every pixel farther than 1.02 radii from the centre set to 0. Its pixel (I, J) has its centre at x = 16 J + 7.5 of
  the 4096 image. The rows are written as in ../sdo-hmi: a line starting with #, then row, first_col, hex (two hex
  digits per pixel from first_col on; the pixels not given are 0).
- extract/ic-profile.csv: the median grey value in rings of width 0.025 radius, over the whole disk, divided by the
  median inside 0.1 radius.
- extract/ic-spot.csv: the group of spots NOAA 13664 in a box of 640 x 384 pixels of the GIF (320 x 192 arcsec),
  as the means of 2 x 2 pixels (320 x 192 values of about 1 arcsec), all rows full. The box is centred on the middle
  of the bounding box of the dark 4 x 4 means (darker than 0.8 times the median grey value of the disk inside 0.9
  radii) within 300 pixels of the position x_R, y_R of the main spot in ../sdo-hmi/extract/spots.csv for 2024-05-08.
- extract/m-spot.csv: the magnetogram over the same box, 160 x 96 pixels of the FITS image, the box of the FITS image
  nearest to the sky position of the centre of the box of the GIF (from CRPIX1, CRPIX2 and CDELT1, CDELT2 of the FITS
  header and the radius of the disk of the GIF, RSUN_OBS arcsec), as integers in gauss, the rows from the north (top)
  down. A line starting with # comes first, then row and 160 values.
- extract/images.csv: the numbers of the two images.

Run: python fetch.py (needs numpy, pillow and astropy, e.g. uv run --with numpy --with pillow --with astropy python
fetch.py). The cache is $XDG_CACHE_HOME/physics3/hmi-jsoc.
"""
import csv
import hashlib
import os
import socket
import time
import urllib.request

import numpy as np
from astropy.io import fits
from PIL import Image

BASE = "https://jsoc1.stanford.edu/data/hmi/"
GIF = "GS_intensity/2024/05/08/hmi.Ic_2024.05.08_00%3A00%3A00_TAI_4096x4096.gif"
FITS = "fits/2024/05/08/hmi.M_720s.20240508_000000_TAI.fits"
SPOT_R = (0.1562, -0.3059)        # NOAA 13664 on 2024-05-08 at 0h UT, ../sdo-hmi/extract/spots.csv (x west, y north)
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "hmi-jsoc")
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "physics3-handbook-data/1.0"}
BOX_W, BOX_H, MBOX_W, MBOX_H = 640, 384, 160, 96

_getaddrinfo = socket.getaddrinfo
socket.getaddrinfo = lambda *a, **k: sorted(_getaddrinfo(*a, **k), key=lambda x: x[0] != socket.AF_INET)


def get(path: str) -> str:
    name = os.path.join(RAW, os.path.basename(path).replace("%3A", "-"))
    if not os.path.exists(name):
        for attempt in range(5):
            try:
                with urllib.request.urlopen(urllib.request.Request(BASE + path, headers=UA), timeout=300) as r:
                    data = r.read()
                break
            except OSError:
                if attempt == 4:
                    raise
                time.sleep(5 * (attempt + 1))
        with open(name, "wb") as f:
            f.write(data)
    return name


def hexrows(img: np.ndarray, trim: bool) -> list[list]:
    rows = []
    for i, row in enumerate(img):
        nz = np.nonzero(row)[0]
        if trim:
            if len(nz) == 0:
                continue
            j0, j1 = nz[0], nz[-1] + 1
        else:
            j0, j1 = 0, len(row)
        rows.append([i, int(j0), "".join(f"{int(v):02x}" for v in row[j0:j1])])
    return rows


def main() -> None:
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(EXTRACT, exist_ok=True)
    gif_path, fits_path = get(GIF), get(FITS)
    a = np.asarray(Image.open(gif_path), dtype=float)
    assert a.shape == (4096, 4096)

    # the disk, from the 4 x 4 means
    b4 = a.reshape(1024, 4, 1024, 4).mean(axis=(1, 3))
    on = b4 > 8
    ys, xs = np.nonzero(on)
    cx, cy = 4 * xs.mean() + 1.5, 4 * ys.mean() + 1.5
    r = 4 * np.sqrt(on.sum() / np.pi)
    assert abs(cx - 2048) < 30 and abs(cy - 2048) < 30 and 1800 < r < 1950

    # the disk as 256 x 256
    b16 = a.reshape(256, 16, 256, 16).mean(axis=(1, 3))
    J, I = np.meshgrid(np.arange(256), np.arange(256))
    far = np.hypot(16 * J + 7.5 - cx, 16 * I + 7.5 - cy) > 1.02 * r
    disk = np.rint(b16)
    disk[far] = 0
    head = ("# HMI continuum intensity with the limb darkening, 2024-05-08 00:00 TAI, JSOC GS_intensity GIF, means of "
            "16 x 16 pixels; Courtesy of NASA/SDO and the AIA, EVE, and HMI science teams; made by fetch.py")
    with open(os.path.join(EXTRACT, "ic-disk.csv"), "w", newline="") as f:
        f.write(head + "\n")
        w = csv.writer(f)
        w.writerow(["row", "first_col", "hex"])
        w.writerows(hexrows(disk, True))

    # the profile in rings
    Y, X = np.mgrid[0:1024, 0:1024]
    rr = np.hypot(4 * X + 1.5 - cx, 4 * Y + 1.5 - cy) / r
    c = np.median(b4[rr < 0.1])
    with open(os.path.join(EXTRACT, "ic-profile.csv"), "w", newline="") as f:
        f.write("# Median grey value of the HMI GIF of 2024-05-08 00:00 TAI in rings of 0.025 radius, over the median "
                "inside 0.1 radius; the grey value is not a calibrated intensity; made by fetch.py\n")
        w = csv.writer(f)
        w.writerow(["r_mid", "grey_ratio", "n_px"])
        for k in range(40):
            m = (rr >= k * 0.025) & (rr < (k + 1) * 0.025) & (b4 > 0)
            w.writerow([f"{(k + 0.5) * 0.025:.4f}", f"{np.median(b4[m]) / c:.4f}", int(m.sum())])

    # the box around the spot, centred on its darkest 4 x 4 block
    px, py = cx + SPOT_R[0] * r, cy - SPOT_R[1] * r
    med = np.median(b4[rr < 0.9])
    near = np.hypot(4 * X + 1.5 - px, 4 * Y + 1.5 - py) < 300
    dy, dx = np.nonzero(near & (b4 < 0.8 * med) & (rr < 0.97))
    sx = 4 * (dx.min() + dx.max()) / 2 + 1.5
    sy = 4 * (dy.min() + dy.max()) / 2 + 1.5
    top, left = int(round(sy)) - BOX_H // 2, int(round(sx)) - BOX_W // 2
    spot = np.rint(a[top:top + BOX_H, left:left + BOX_W].reshape(BOX_H // 2, 2, BOX_W // 2, 2).mean(axis=(1, 3)))
    head = ("# HMI continuum intensity of the group NOAA 13664, 2024-05-08 00:00 TAI, means of 2 x 2 pixels of the "
            f"4096 GIF (about 1 arcsec), the box of rows {top}-{top + BOX_H - 1} and columns {left}-{left + BOX_W - 1}; "
            "Courtesy of NASA/SDO and the AIA, EVE, and HMI science teams; made by fetch.py")
    with open(os.path.join(EXTRACT, "ic-spot.csv"), "w", newline="") as f:
        f.write(head + "\n")
        w = csv.writer(f)
        w.writerow(["row", "first_col", "hex"])
        w.writerows(hexrows(spot, False))

    # the magnetogram over the same box
    h = fits.open(fits_path)
    hd, m = h[1].header, np.asarray(h[1].data, dtype=float)
    assert abs(hd["CROTA2"]) < 0.5 and hd["BUNIT"] == "Gauss"
    scale = hd["RSUN_OBS"] / r                               # arcsec per pixel of the GIF
    bx, by = left + BOX_W / 2 - 0.5, top + BOX_H / 2 - 0.5       # the centre of the box in the GIF
    west, north = (bx - cx) * scale, -(by - cy) * scale      # arcsec west and north of the disk centre
    mx = hd["CRPIX1"] - 1 + west / hd["CDELT1"]              # the FITS rows run from the south up
    my = hd["CRPIX2"] - 1 + north / hd["CDELT2"]
    mi0, mj0 = int(round(my)) - MBOX_H // 2, int(round(mx)) - MBOX_W // 2
    mb = np.nan_to_num(m[mi0:mi0 + MBOX_H, mj0:mj0 + MBOX_W])[::-1]
    head = ("# HMI line-of-sight magnetic field (hmi.M_720s) around NOAA 13664, 2024-05-08 00:00 TAI, gauss, north up, "
            f"rows {mi0}-{mi0 + MBOX_H - 1} and columns {mj0}-{mj0 + MBOX_W - 1} of the FITS image (0-based, rows from the "
            "south); Courtesy of NASA/SDO and the AIA, EVE, and HMI science teams; made by fetch.py")
    with open(os.path.join(EXTRACT, "m-spot.csv"), "w", newline="") as f:
        f.write(head + "\n")
        w = csv.writer(f)
        w.writerow(["row"] + [f"c{j}" for j in range(MBOX_W)])
        for i, row in enumerate(mb):
            w.writerow([i] + [int(round(v)) for v in row])

    with open(os.path.join(EXTRACT, "images.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["file", "source", "time_tai", "x_c_4096", "y_c_4096", "r_4096", "rsun_obs_arcsec",
                    "arcsec_per_px", "box_x_4096", "box_y_4096", "box_top", "box_left", "box_w", "box_h",
                    "m_cdelt_arcsec", "m_first_row", "m_left", "m_w", "m_h"])
        w.writerow(["ic-disk.csv ic-profile.csv ic-spot.csv m-spot.csv", os.path.basename(gif_path) + " " +
                    os.path.basename(fits_path), "2024-05-08T00:00:00", f"{cx:.2f}", f"{cy:.2f}", f"{r:.2f}",
                    f"{hd['RSUN_OBS']:.2f}", f"{scale:.4f}", f"{sx:.1f}", f"{sy:.1f}", top, left, BOX_W, BOX_H,
                    f"{hd['CDELT1']:.4f}", mi0, mj0, MBOX_W, MBOX_H])

    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        for n in sorted(os.listdir(EXTRACT)):
            f.write(hashlib.sha256(open(os.path.join(EXTRACT, n), "rb").read()).hexdigest() + "  extract/" + n + "\n")


if __name__ == "__main__":
    main()
