"""Fetch five images of the Sun from the HMI instrument of NASA's Solar Dynamics Observatory (SDO), 4 to 12 May 2024,
while the large active region NOAA 13664 crossed the disk, and one image from AIA at 171 angstrom, for the sunspot
lab and the opening figure of A1 Chapter 7; measure the disk and the spots, and fit the rotation of the Sun.

Sources, fetched on 2026-12-22:
1. The browse images of the SDO website (NASA Goddard Space Flight Center), https://sdo.gsfc.nasa.gov/assets/img/
   browse/YYYY/MM/DD/: for 2024-05-04, -06, -08, -10 and -12 the first image of the day (0h UT, or the next one at
   15-minute steps if it is missing) of the type 1024_HMIIF (HMI intensitygram, flattened: the continuum near the Fe I
   line at 6173 angstrom with the limb darkening removed, 1024 x 1024 pixels, colour JPEG); and for 2024-05-08 the AIA
   171 angstrom image (1024_0171) nearest to 0h UT, found in the listing of that day. The browse images are turned so
   that the solar north is up and the east to the left.
2. The Solar Region Summaries of NOAA/SWPC and USAF for the same days, from the NCEI archive
   https://www.ngdc.noaa.gov/stp/space-weather/swpc-products/daily_reports/solar_region_summaries/YYYY/MM/YYYYMMDDSRS.txt
   (locations at 0h UT), only to put the NOAA numbers on the measured spots and to compare positions.

What the script does (needs numpy and pillow):
- Each image is turned into grey values (0-255) by the luma of pillow (L = 0.299 R + 0.587 G + 0.114 B); the grey
  value of the colour table of the browse image is not a calibrated intensity, but it decreases with the intensity.
- The disk (HMI only): rays from the first centre every degree; on each ray the radius where the grey value falls to
  half of its value just inside the limb (bilinear interpolation, steps of 0.1 pixel); a least-squares circle through
  the 360 points, done twice. In the 1024 image pixel (row i, column j) has its centre at x = j, y = i.
- The 256 x 256 extract is the mean of each block of 4 x 4 pixels, rounded; its pixel (I, J) has its centre at
  x = 4 J + 1.5 of the 1024 image, so the centre is (x1024 - 1.5) / 4 and the radius R1024 / 4. In the HMI extracts
  every pixel farther than 1.02 radii from the centre is set to 0 (this removes the label of the image and the
  noise of the JPEG off the disk); each row then keeps only the run from its first to its last non-zero pixel.
- The spots: on the 1024 image the pixels inside 0.97 radii darker than 0.7 times the median grey value of the disk
  inside 0.9 radii (the umbrae and the darkest parts of the penumbrae next to them; the umbrae lie below about 0.6
  and the penumbrae peak near 0.76 in these units, and at 0.6 the umbra of 13664 on 4 May, near the limb, breaks
  into pieces of fewer than 20 pixels), grouped into connected components
  (8-neighbours), with at least 20 pixels. The centroid of each (the mean of its pixel centres) gives x (to the west,
  right) and y (to the north, up) in units of the disk radius. The same is done on the 256 extract (threshold 0.7,
  at least 2 pixels) as a check, and to give the values that a reader of the extract will find.
- The angles: B0 (the heliographic latitude of the centre of the disk), P (the position angle of the north pole of
  the Sun, from the north celestial pole, east positive) and L0 (the Carrington longitude of the centre of the disk)
  for the time in the file name, from the formulas of Meeus, Astronomical Algorithms (2nd ed.), chapter 29, with the
  apparent longitude of the Sun from chapter 25 (low accuracy, 0.01 degree), as seen from the centre of the Earth.
  SDO is in a geosynchronous orbit; the shift of its view from the Earth's centre (less than 0.02 degree) and the
  difference TT - UT (69 s) are left out. P is given for reference only: the browse images are already turned to the
  solar north, so P is not used.
- Heliographic coordinates of a spot: with rho = sqrt(x^2 + y^2), the angular radius S of the disk (959.63 arcsec over
  the distance of the Sun in au) and sigma = rho S, the angle at the centre of the Sun from the disk centre is
  psi = asin(sin sigma / sin S) - sigma; the point is (X, Y, Z) = (sin psi x / rho, sin psi y / rho, cos psi), and
  latitude = asin(Y cos B0 + Z sin B0), longitude from the central meridian = atan2(X, Z cos B0 - Y sin B0).
- The spots kept (spots.csv): "main", the largest component in NOAA 13664 (each component is given the SRS region
  nearest to it, within 6 degrees in latitude and 8 in longitude); "other", the largest in NOAA 13667 (northern
  hemisphere), or, on a day when 13667 is not within 75 degrees of the central meridian, the largest in another region.
- The rotation: a least-squares line through the longitudes of the main spot of NOAA 13664 (and of 13667, on the days
  it is there) against the time gives the
  synodic rate and its standard error; adding the rate of the Sun's apparent longitude at the middle time (the
  Earth's motion) gives the sidereal rate, and 360 degrees over it the sidereal period.

Run: python fetch.py  (needs numpy and pillow, e.g. uv run --with numpy --with pillow python fetch.py). The cache is
$XDG_CACHE_HOME/physics3/sdo-hmi.
"""
import csv
import hashlib
import math
import os
import re
import socket
import time
import urllib.error
import urllib.request
from collections import deque

import numpy as np
from PIL import Image

BROWSE = "https://sdo.gsfc.nasa.gov/assets/img/browse/"
SRS = "https://www.ngdc.noaa.gov/stp/space-weather/swpc-products/daily_reports/solar_region_summaries/"
DAYS = [(2024, 5, 4), (2024, 5, 6), (2024, 5, 8), (2024, 5, 10), (2024, 5, 12)]
AIA_DAY = (2024, 5, 8)
MAIN = 13664
OTHER = 13667  # the other spot, where it is on the disk (within 75 degrees of the central meridian)
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "sdo-hmi")
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "physics3-handbook-data/1.0"}
UMBRA, MIN_PX, MIN_PX_256 = 0.7, 20, 2

# Where IPv6 does not work, urllib waits for its time-out before it tries IPv4. So try IPv4 first.
_getaddrinfo = socket.getaddrinfo
socket.getaddrinfo = lambda *a, **k: sorted(_getaddrinfo(*a, **k), key=lambda x: x[0] != socket.AF_INET)


def get(url: str, name: str, missing_ok: bool = False) -> bytes | None:
    path = os.path.join(RAW, name)
    if os.path.exists(path + ".404"):
        return None
    if not os.path.exists(path):
        for attempt in range(5):
            try:
                with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
                    data = r.read()
                break
            except urllib.error.HTTPError as e:
                if e.code == 404 and missing_ok:
                    open(path + ".404", "w").close()
                    return None
                if attempt == 4:
                    raise
            except OSError:
                if attempt == 4:
                    raise
            time.sleep(5 * (attempt + 1))
        with open(path, "wb") as f:
            f.write(data)
    return open(path, "rb").read()


# ---- time and the Sun (Meeus) ----

def jd(y: int, m: int, d: float) -> float:
    if m <= 2:
        y, m = y - 1, m + 12
    a = y // 100
    return int(365.25 * (y + 4716)) + int(30.6001 * (m + 1)) + d + 2 - a + a // 4 - 1524.5


def sun(t: float) -> tuple[float, float, float, float]:
    """Apparent longitude with aberration (deg), the same with nutation in longitude, true obliquity (deg),
    distance (au), from Meeus chapter 25 (low accuracy)."""
    T = (t - 2451545.0) / 36525
    L0 = 280.46646 + 36000.76983 * T + 0.0003032 * T * T
    M = math.radians(357.52911 + 35999.05029 * T - 0.0001537 * T * T)
    e = 0.016708634 - 0.000042037 * T - 0.0000001267 * T * T
    C = ((1.914602 - 0.004817 * T - 0.000014 * T * T) * math.sin(M) + (0.019993 - 0.000101 * T) * math.sin(2 * M)
         + 0.000289 * math.sin(3 * M))
    nu = M + math.radians(C)
    r = 1.000001018 * (1 - e * e) / (1 + e * math.cos(nu))
    om = math.radians(125.04 - 1934.136 * T)
    lam = L0 + C - 0.00569
    eps0 = 23 + 26 / 60 + (21.448 - 46.8150 * T - 0.00059 * T * T + 0.001813 * T ** 3) / 3600
    return lam, lam - 0.00478 * math.sin(om), eps0 + 0.00256 * math.cos(om), r


def physical(t: float) -> tuple[float, float, float]:
    """P, B0, L0 in degrees (Meeus chapter 29)."""
    lam, lam_n, eps, _ = sun(t)
    theta = (t - 2398220) * 360 / 25.38
    i = math.radians(7.25)
    k = math.radians(73.6667 + 1.3958333 * (t - 2396758) / 36525)
    lr = math.radians(lam)
    x = math.atan(-math.cos(math.radians(lam_n)) * math.tan(math.radians(eps)))
    y = math.atan(-math.cos(lr - k) * math.tan(i))
    b0 = math.asin(math.sin(lr - k) * math.sin(i))
    eta = math.atan2(-math.sin(lr - k) * math.cos(i), -math.cos(lr - k))
    return math.degrees(x + y), math.degrees(b0), (math.degrees(eta) - theta) % 360


def heliographic(x: float, y: float, b0: float, s_arcsec: float) -> tuple[float, float]:
    """Longitude from the central meridian and latitude (deg) of the point (x, y) in disk radii."""
    rho = math.hypot(x, y)
    s = math.radians(s_arcsec / 3600)
    sigma = rho * s
    psi = math.asin(min(1.0, math.sin(sigma) / math.sin(s))) - sigma
    X, Y, Z = (math.sin(psi) * x / rho, math.sin(psi) * y / rho, math.cos(psi)) if rho else (0.0, 0.0, 1.0)
    b = math.radians(b0)
    lat = math.asin(Y * math.cos(b) + Z * math.sin(b))
    return math.degrees(math.atan2(X, Z * math.cos(b) - Y * math.sin(b))), math.degrees(lat)


# ---- images ----

def grey(data: bytes, name: str) -> np.ndarray:
    path = os.path.join(RAW, name)
    im = Image.open(path)
    assert im.format == "JPEG" and im.size == (1024, 1024), (name, im.format, im.size)
    return np.asarray(im.convert("L"), dtype=float)


def bilinear(g: np.ndarray, x: np.ndarray, y: np.ndarray) -> np.ndarray:
    x0, y0 = np.floor(x).astype(int), np.floor(y).astype(int)
    fx, fy = x - x0, y - y0
    x0, y0 = np.clip(x0, 0, g.shape[1] - 2), np.clip(y0, 0, g.shape[0] - 2)
    return ((1 - fx) * (1 - fy) * g[y0, x0] + fx * (1 - fy) * g[y0, x0 + 1] + (1 - fx) * fy * g[y0 + 1, x0]
            + fx * fy * g[y0 + 1, x0 + 1])


def limb(g: np.ndarray) -> tuple[float, float, float, float]:
    """Centre x, y, radius and rms residual (pixels) of the disk."""
    mask = g > 0.5 * np.percentile(g, 75)
    ys, xs = np.nonzero(mask)
    cx, cy, r0 = xs.mean(), ys.mean(), math.sqrt(mask.sum() / math.pi)
    for _ in range(2):
        pts = []
        s = np.arange(0.9 * r0, 1.1 * r0, 0.1)
        for a in np.radians(np.arange(0, 360, 1.0)):
            p = bilinear(g, cx + s * math.cos(a), cy + s * math.sin(a))
            level = 0.5 * np.median(p[(s > 0.92 * r0) & (s < 0.97 * r0)])
            k = int(np.argmax((p < level) & (s > 0.97 * r0)))
            assert k > 0, a
            sk = s[k - 1] + (p[k - 1] - level) / (p[k - 1] - p[k]) * (s[k] - s[k - 1])
            pts.append((cx + sk * math.cos(a), cy + sk * math.sin(a)))
        P = np.array(pts)
        A = np.c_[P[:, 0], P[:, 1], np.ones(len(P))]
        D, E, F = np.linalg.lstsq(A, -(P[:, 0] ** 2 + P[:, 1] ** 2), rcond=None)[0]
        cx, cy = -D / 2, -E / 2
        r0 = math.sqrt(cx * cx + cy * cy - F)
    rms = float(np.sqrt(np.mean((np.hypot(P[:, 0] - cx, P[:, 1] - cy) - r0) ** 2)))
    return cx, cy, r0, rms


def shrink(g: np.ndarray) -> np.ndarray:
    return np.rint(g.reshape(256, 4, 256, 4).mean(axis=(1, 3))).astype(int)


def components(mask: np.ndarray) -> list[np.ndarray]:
    seen = np.zeros(mask.shape, bool)
    out = []
    H, W = mask.shape
    for y0, x0 in zip(*np.nonzero(mask)):
        if seen[y0, x0]:
            continue
        seen[y0, x0] = True
        q, pts = deque([(y0, x0)]), []
        while q:
            y, x = q.popleft()
            pts.append((y, x))
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    yy, xx = y + dy, x + dx
                    if 0 <= yy < H and 0 <= xx < W and mask[yy, xx] and not seen[yy, xx]:
                        seen[yy, xx] = True
                        q.append((yy, xx))
        out.append(np.array(pts))
    return out


def spots(g: np.ndarray, cx: float, cy: float, r: float, min_px: int) -> list[tuple[int, float, float]]:
    """(pixels, x, y) of the umbrae, x west and y north in disk radii, largest first."""
    yy, xx = np.mgrid[0:g.shape[0], 0:g.shape[1]]
    rr = np.hypot(xx - cx, yy - cy) / r
    i0 = np.median(g[rr < 0.9])
    out = [(len(c), (c[:, 1].mean() - cx) / r, (cy - c[:, 0].mean()) / r)
           for c in components((rr < 0.97) & (g < UMBRA * i0)) if len(c) >= min_px]
    return sorted(out, reverse=True)


def srs_regions(y: int, m: int, d: int) -> list[tuple[int, float, float, str]]:
    """(NOAA number, latitude, distance from the central meridian, location) of the regions with spots at 0h UT."""
    text = get(SRS + f"{y}/{m:02d}/{y}{m:02d}{d:02d}SRS.txt", f"{y}{m:02d}{d:02d}SRS.txt").decode("latin-1")
    lines = text.splitlines()
    i = next(k for k, l in enumerate(lines) if l.startswith("I.") and "Regions with Sunspots" in l)
    out = []
    for l in lines[i + 2:]:
        f = l.split()
        if not f or not f[0].isdigit():
            break
        g = re.match(r"([NS])(\d\d)([EW])(\d\d)$", f[1])
        out.append((10000 + int(f[0]), int(g[2]) * (1 if g[1] == "N" else -1),
                    int(g[4]) * (1 if g[3] == "W" else -1), f[1]))
    return out


def write_image(path: str, img: np.ndarray, trim: bool, comment: str) -> None:
    with open(path, "w", newline="") as f:
        f.write(f"# {comment}\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["row", "first_col", "hex"])
        for i, row in enumerate(img):
            nz = np.nonzero(row)[0]
            a, b = (int(nz[0]), int(nz[-1]) + 1) if trim and len(nz) else (0, 256) if not trim else (0, 0)
            w.writerow([i, a, "".join(f"{v:02x}" for v in row[a:b])])


def main():
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(EXTRACT, exist_ok=True)
    # Meeus, example 29.a: 1992 October 13.0 TD gives P = 26.27, B0 = 5.99, L0 = 238.63 degrees.
    p, b, l = physical(2448908.5)
    assert abs(p - 26.27) < 0.02 and abs(b - 5.99) < 0.02 and abs(l - 238.63) < 0.02, (p, b, l)

    images, rows, fit, fit_other = [], [], [], []
    for (y, m, d) in DAYS:
        for hhmmss in ("000000", "001500", "003000", "004500"):
            name = f"{y}{m:02d}{d:02d}_{hhmmss}_1024_HMIIF.jpg"
            if get(f"{BROWSE}{y}/{m:02d}/{d:02d}/{name}", name, missing_ok=True):
                break
        else:
            raise SystemExit(f"no HMIIF image near 0h on {y}-{m}-{d}")
        g = grey(b"", name)
        t = jd(y, m, d + (int(hhmmss[:2]) + int(hhmmss[2:4]) / 60 + int(hhmmss[4:]) / 3600) / 24)
        P, B0, L0 = physical(t)
        semi = 959.63 / sun(t)[3]
        cx, cy, r, rms = limb(g)
        assert 450 < r < 490 and abs(cx - 511.5) < 5 and abs(cy - 511.5) < 5 and rms < 0.6, (name, cx, cy, r, rms)
        small = shrink(g)
        c4x, c4y, r4 = (cx - 1.5) / 4, (cy - 1.5) / 4, r / 4
        yy, xx = np.mgrid[0:256, 0:256]
        small[np.hypot(xx - c4x, yy - c4y) > 1.02 * r4] = 0
        date = f"{y}-{m:02d}-{d:02d}"
        when = f"{date}T{hhmmss[:2]}:{hhmmss[2:4]}:{hhmmss[4:]}"
        out = f"hmi-{y}{m:02d}{d:02d}.csv"
        write_image(os.path.join(EXTRACT, out), small, True,
                    f"SDO/HMI intensitygram (flattened) {when} UT, browse image {name}, 4x4 means of the luma, 256x256; "
                    "Courtesy of NASA/SDO and the AIA, EVE, and HMI science teams")
        images.append((out, name, "HMI continuum (flattened)", when, f"{t:.5f}", f"{c4x:.2f}", f"{c4y:.2f}",
                       f"{r4:.2f}", f"{cx:.2f}", f"{cy:.2f}", f"{r:.2f}", f"{rms:.2f}", f"{B0:.3f}", f"{P:.3f}",
                       f"{L0:.3f}", f"{semi:.2f}", f"{semi / r4:.4f}"))
        regions = srs_regions(y, m, d)
        big = spots(g, cx, cy, r, MIN_PX)
        small_spots = spots(small.astype(float), c4x, c4y, r4, MIN_PX_256)
        found = {}
        for n, x, yv in big:
            lon, lat = heliographic(x, yv, B0, semi)
            near = [reg for reg in regions if abs(reg[1] - lat) < 6 and abs(reg[2] - lon) < 8]
            if not near or abs(lon) > 75:
                continue
            reg = min(near, key=lambda q: (q[1] - lat) ** 2 + (q[2] - lon) ** 2)
            if reg[0] == MAIN and "main" not in found:
                found["main"] = (reg, n, x, yv, lon, lat)
            elif reg[0] == OTHER and "other" not in found:
                found["other"] = (reg, n, x, yv, lon, lat)
            elif reg[0] not in (MAIN, OTHER) and "else" not in found:
                found["else"] = (reg, n, x, yv, lon, lat)
        if "other" not in found and "else" in found:
            found["other"] = found["else"]
        found.pop("else", None)
        assert "main" in found, (name, big[:5], regions)
        for kind in ("main", "other"):
            if kind not in found:
                continue
            reg, n, x, yv, lon, lat = found[kind]
            m4 = min(small_spots, key=lambda q: (q[1] - x) ** 2 + (q[2] - yv) ** 2)
            assert math.hypot(m4[1] - x, m4[2] - yv) < 0.02, (name, kind, m4, x, yv)
            rows.append((date, when, kind, reg[0], n, f"{x:.4f}", f"{yv:.4f}", m4[0], f"{m4[1]:.4f}", f"{m4[2]:.4f}",
                         f"{lon:.2f}", f"{lat:.2f}", reg[3]))
            if kind == "main":
                fit.append((t, lon, lat))
            elif reg[0] == OTHER:
                fit_other.append((t, lon, lat))
        print(f"{name}: centre ({cx:.2f}, {cy:.2f}) r {r:.2f} rms {rms:.2f}; B0 {B0:.3f} P {P:.3f} L0 {L0:.3f}; "
              + "; ".join(f"{k} {v[0][0]} {v[0][3]} n={v[1]} x={v[2]:+.4f} y={v[3]:+.4f} lon={v[4]:+.2f} "
                          f"lat={v[5]:+.2f}" for k, v in found.items()))

    # AIA 171 of AIA_DAY, the image nearest to 0h UT.
    y, m, d = AIA_DAY
    listing = get(f"{BROWSE}{y}/{m:02d}/{d:02d}/", f"listing-{y}{m:02d}{d:02d}.html").decode("latin-1")
    names = sorted(set(re.findall(rf"{y}{m:02d}{d:02d}_\d{{6}}_1024_0171\.jpg", listing)))
    assert names, "no AIA 171 image in the listing"
    name = names[0]
    get(f"{BROWSE}{y}/{m:02d}/{d:02d}/{name}", name)
    g = grey(b"", name)
    hh = name.split("_")[1]
    when = f"{y}-{m:02d}-{d:02d}T{hh[:2]}:{hh[2:4]}:{hh[4:]}"
    t = jd(y, m, d + (int(hh[:2]) + int(hh[2:4]) / 60 + int(hh[4:]) / 3600) / 24)
    P, B0, L0 = physical(t)
    semi = 959.63 / sun(t)[3]
    write_image(os.path.join(EXTRACT, f"aia171-{y}{m:02d}{d:02d}.csv"), shrink(g), False,
                f"SDO/AIA 171 angstrom {when} UT, browse image {name}, 4x4 means of the luma, 256x256; "
                "Courtesy of NASA/SDO and the AIA, EVE, and HMI science teams")
    # AIA level 1.5 images have 0.6 arcsec per pixel at 4096 pixels, the Sun at the centre (pixel 2047.5).
    r = semi / 0.6 / 4
    images.append((f"aia171-{y}{m:02d}{d:02d}.csv", name, "AIA 171 angstrom", when, f"{t:.5f}",
                   f"{(511.5 - 1.5) / 4:.2f}", f"{(511.5 - 1.5) / 4:.2f}", f"{r / 4:.2f}", "511.50", "511.50",
                   f"{r:.2f}", "", f"{B0:.3f}", f"{P:.3f}", f"{L0:.3f}", f"{semi:.2f}", f"{semi / (r / 4):.4f}"))
    print(f"{name}: nominal radius {r:.2f} px at 1024")

    with open(os.path.join(EXTRACT, "images.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["file", "source_jpeg", "instrument", "time_utc", "jd_utc", "x_c_256", "y_c_256", "r_256",
                    "x_c_1024", "y_c_1024", "r_1024", "limb_rms_1024", "b0_deg", "p_deg", "l0_deg",
                    "semidiameter_arcsec", "arcsec_per_px_256"])
        w.writerows(images)
    with open(os.path.join(EXTRACT, "spots.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["date", "time_utc", "spot", "noaa", "n_px_1024", "x_R", "y_R", "n_px_256", "x_R_256", "y_R_256",
                    "lon_cm_deg", "lat_deg", "srs_location"])
        w.writerows(rows)

    # The rotation of the spots.
    with open(os.path.join(EXTRACT, "rotation-fit.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["spot", "noaa", "n_images", "mean_lat_deg", "synodic_deg_per_day", "se_deg_per_day",
                    "earth_deg_per_day", "sidereal_deg_per_day", "sidereal_period_days", "se_period_days"])
        for kind, noaa, pts in (("main", MAIN, fit), ("other", OTHER, fit_other)):
            if len(pts) < 3:
                continue
            t0 = sum(q[0] for q in pts) / len(pts)
            ts = [q[0] - t0 for q in pts]
            ls = [q[1] for q in pts]
            n = len(ts)
            sxx = sum(u * u for u in ts)
            slope = sum(u * v for u, v in zip(ts, ls)) / sxx
            icpt = sum(ls) / n
            res = [v - icpt - slope * u for u, v in zip(ts, ls)]
            se = math.sqrt(sum(e * e for e in res) / (n - 2) / sxx)
            earth = (sun(t0 + 0.5)[0] - sun(t0 - 0.5)[0])
            sid = slope + earth
            lat_mean = sum(q[2] for q in pts) / n
            print(f"{kind} spot {noaa}: {n} images, mean latitude {lat_mean:.2f}; synodic rate {slope:.3f} +- "
                  f"{se:.3f} deg/day (synodic period {360 / slope:.2f} +- {360 * se / slope ** 2:.2f} d); Earth "
                  f"{earth:.4f} deg/day; sidereal {sid:.3f} +- {se:.3f} deg/day, period {360 / sid:.2f} +- "
                  f"{360 * se / sid ** 2:.2f} d; residuals {', '.join(f'{e:+.2f}' for e in res)}")
            w.writerow([kind, noaa, n, f"{lat_mean:.2f}", f"{slope:.3f}", f"{se:.3f}", f"{earth:.4f}", f"{sid:.3f}",
                        f"{360 / sid:.2f}", f"{360 * se / sid ** 2:.2f}"])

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
