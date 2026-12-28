"""Ptolemy's longitudes of 21 bright stars beside their modern positions: the data of F7 chapter 1.

Two sources.

1. The star catalogue of the Almagest (Books VII and VIII), in the edition of C. H. F. Peters and E. B. Knobel,
   "Ptolemy's Catalogue of Stars: A Revision of the Almagest", Carnegie Institution of Washington, Publication 86
   (1915), Catalogue I, pages 29 to 50. The book is in the public domain; the scan is
   https://archive.org/details/cu31924012300491. The longitudes and latitudes of the 21 stars below were typed from
   the page images of that scan. Each row gives the page and the number in Baily's edition (the first column of
   Peters and Knobel), so that each value can be checked against the page. Ptolemy gives a longitude as a sign of
   30 degrees (Aries, Taurus, ...) and degrees and minutes in the sign, for the beginning of the reign of the
   emperor Antoninus (Peters and Knobel, page 8: A.D. 138).

2. The Bright Star Catalogue, 5th revised edition, by D. Hoffleit and W. H. Warren Jr. (1991), catalogue V/50 of
   the CDS, in the copy of the HEASARC of NASA (table bsc5p), as in data/A1/bright-stars: the position of J2000 and
   the proper motion of each star.

The program moves each star back along its proper motion to the epoch, turns its position into ecliptic longitude
and latitude of J2000 (obliquity 84 381.406 arcsec, IAU 2006), and then into longitude and latitude of the mean
ecliptic and equinox of the epoch with the precession angles pi_A, Pi_A and p_A of Capitaine, Wallace and Chapront
(2003), in the rotation of Meeus, Astronomical Algorithms (1998), chapter 21. It also finds, for each star, the
year in which the true longitude equals Ptolemy's longitude.

Run: python fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/bright-stars.
"""
import csv
import gzip
import hashlib
import math
import os
import urllib.request

URL = "https://heasarc.gsfc.nasa.gov/FTP/heasarc/dbase/tdat_files/heasarc_bsc5p.tdat.gz"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "bright-stars")
OUT = os.path.join(HERE, "extract", "almagest-stars.csv")

EPOCH = 137.5  # the beginning of the reign of Antoninus, mid-way between the A.D. 137 and 138 of the sources
SIGNS = ["Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo", "Libra", "Scorpius", "Sagittarius",
         "Capricornus", "Aquarius", "Pisces"]

# HR, name, page of Peters and Knobel, number in Baily, sign, degrees, minutes, latitude degrees, minutes, magnitude
# (latitude minutes carry the sign of the latitude; Ptolemy's magnitude as Peters and Knobel print it)
PTOLEMY = [
    (617, "Hamal", 35, 375, "Aries", 10, 40, 10, 0, "3-2"),
    (1457, "Aldebaran", 36, 393, "Taurus", 12, 40, -5, -10, "1"),
    (1791, "Elnath", 36, 400, "Taurus", 25, 40, 5, 0, "3"),
    (2491, "Sirius", 46, 818, "Gemini", 17, 40, -39, -10, "1"),
    (2891, "Castor", 36, 424, "Gemini", 23, 20, 9, 40, "2"),
    (2990, "Pollux", 36, 425, "Gemini", 26, 40, 6, 15, "2"),
    (2943, "Procyon", 46, 848, "Gemini", 29, 10, -16, -10, "1"),
    (3982, "Regulus", 37, 469, "Leo", 2, 30, 0, 10, "1"),
    (4534, "Denebola", 38, 488, "Leo", 24, 30, 11, 50, "1-2"),
    (5056, "Spica", 38, 510, "Virgo", 26, 40, -2, 0, "1"),
    (5340, "Arcturus", 29, 110, "Virgo", 27, 0, 31, 30, "1"),
    (5531, "Zubenelgenubi", 39, 529, "Libra", 18, 0, 0, 40, "2"),
    (5685, "Zubeneschamali", 39, 531, "Libra", 22, 10, 8, 50, "2"),
    (5984, "Acrab", 39, 546, "Scorpius", 6, 20, 1, 20, "3"),
    (6134, "Antares", 39, 553, "Scorpius", 12, 40, -4, 0, "2"),
    (7001, "Vega", 30, 149, "Sagittarius", 17, 20, 62, 0, "1"),
    (8232, "Sadalsuud", 41, 632, "Capricornus", 26, 30, 8, 50, "3"),
    (8322, "Deneb Algedi", 41, 624, "Capricornus", 26, 20, -2, 0, "3"),
    (8414, "Sadalmelik", 41, 630, "Aquarius", 6, 20, 11, 0, "3"),
    (8728, "Fomalhaut", 50, 1011, "Aquarius", 7, 0, -20, -20, "1"),
    (7924, "Deneb", 30, 163, "Aquarius", 9, 10, 60, 0, "2"),
]

AS = math.pi / (180 * 3600)
EPS0 = 84381.406 * AS


def fetch() -> dict:
    path = os.path.join(RAW, "heasarc_bsc5p.tdat.gz")
    if not os.path.exists(path):
        os.makedirs(RAW, exist_ok=True)
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    text = gzip.open(path, "rt", encoding="utf-8").read()
    head, body = text.split("<DATA>")
    fields = [ln.split("=", 1)[1].split() for ln in head.splitlines() if ln.startswith("line[1]")][0]
    rows = [dict(zip(fields, ln.split("|"))) for ln in body.split("<END>")[0].strip().splitlines()]
    assert len(rows) == 9110, len(rows)
    return {r["hr"]: r for r in rows}


def ecliptic_j2000(r: dict, year: float) -> tuple[float, float]:
    """Ecliptic longitude and latitude (radians) of J2000 of the star at the year, moved along its proper motion."""
    ra, dec = math.radians(float(r["ra"])), math.radians(float(r["dec"]))
    dt = year - 2000.0
    # a straight motion on the sky: unit vector plus the proper motion times the time
    x, y, z = math.cos(dec) * math.cos(ra), math.cos(dec) * math.sin(ra), math.sin(dec)
    pa, pd = float(r["pmra"]) * AS * dt, float(r["pmdec"]) * AS * dt
    ex, ey = -math.sin(ra), math.cos(ra)
    nx, ny, nz = -math.sin(dec) * math.cos(ra), -math.sin(dec) * math.sin(ra), math.cos(dec)
    x, y, z = x + pa * ex + pd * nx, y + pa * ey + pd * ny, z + pd * nz
    # equator to ecliptic of J2000
    y, z = y * math.cos(EPS0) + z * math.sin(EPS0), -y * math.sin(EPS0) + z * math.cos(EPS0)
    return math.atan2(y, x) % (2 * math.pi), math.atan2(z, math.hypot(x, y))


def of_date(lam: float, bet: float, year: float) -> tuple[float, float]:
    """From the ecliptic of J2000 to the mean ecliptic and equinox of the year (Capitaine and others 2003)."""
    t = (year - 2000.0) / 100.0
    eta = (46.998973 * t - 0.0334926 * t**2 - 0.00012559 * t**3) * AS
    big = (629546.7936 - 867.95758 * t + 0.157992 * t**2) * AS
    p = (5028.796195 * t + 1.1054348 * t**2 + 0.00007964 * t**3) * AS
    a = math.cos(eta) * math.cos(bet) * math.sin(big - lam) - math.sin(eta) * math.sin(bet)
    b = math.cos(bet) * math.cos(big - lam)
    c = math.cos(eta) * math.sin(bet) + math.sin(eta) * math.cos(bet) * math.sin(big - lam)
    return (p + big - math.atan2(a, b)) % (2 * math.pi), math.asin(c)


def wrap(d: float) -> float:
    return (d + 180.0) % 360.0 - 180.0


def main():
    stars = fetch()
    rows = []
    for hr, name, page, baily, sign, deg, mins, bd, bm, mag in PTOLEMY:
        lam_p = SIGNS.index(sign) * 30 + deg + mins / 60
        bet_p = bd + bm / 60
        r = stars[str(hr)]
        l0, b0 = ecliptic_j2000(r, EPOCH)          # J2000 frame, the star where it stood at the epoch
        l1, b1 = of_date(l0, b0, EPOCH)            # frame of the epoch
        # the year in which the true longitude of date equals Ptolemy's longitude
        year = EPOCH
        for _ in range(30):
            lm, bm_ = ecliptic_j2000(r, year)
            ld, _b = of_date(lm, bm_, year)
            year += wrap(lam_p - math.degrees(ld)) * 3600 / 50.2
        rows.append((hr, name, page, baily, sign, deg, mins, f"{lam_p:.3f}", f"{bet_p:.3f}", mag,
                     f"{math.degrees(l0):.3f}", f"{math.degrees(l1):.3f}", f"{math.degrees(b1):.3f}",
                     f"{wrap(lam_p - math.degrees(l1)):.3f}", f"{bet_p - math.degrees(b1):.3f}", f"{year:.0f}"))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="") as f:
        f.write("# Ptolemy's star catalogue (Peters and Knobel 1915, Catalogue I) beside the Bright Star Catalogue"
                " (Hoffleit and Warren 1991), by data/F7/almagest-stars/fetch.py; degrees; epoch A.D. 137.5\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["hr", "name", "pk_page", "baily", "sign", "deg", "min", "lon_ptolemy", "lat_ptolemy", "mag",
                    "lon_j2000_at_epoch", "lon_of_epoch", "lat_of_epoch", "err_lon", "err_lat", "year_lon_right"])
        w.writerows(rows)
    digest = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(sums):
        old = open(sums).read().split()[0]
        print("the extract is as before" if old == digest else f"the extract changed: SHA-256 {digest}, before {old}")
    else:
        with open(sums, "w") as f:
            f.write(f"{digest}  extract/almagest-stars.csv\n")
    errs = [float(r[13]) for r in rows]
    print(f"{len(rows)} stars; mean error in longitude {sum(errs) / len(errs):+.3f} degrees")


if __name__ == "__main__":
    main()
