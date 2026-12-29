"""The twelve oppositions of Mars as Kepler printed them, and Kepler's test of his vicarious hypothesis on them:
the data of F7 Chapter 2, Section 2.

Source. Johannes Kepler, Astronomia nova (Heidelberg, 1609), in Joannis Kepleri astronomi opera omnia, edited by
Ch. Frisch, volume III (Frankfurt and Erlangen: Heyder and Zimmer, 1860). The book is in the public domain; the scan
of Harvard University is https://archive.org/details/joanniskepleria23frisgoog (leaf = printed page + 11).

Chapter 15, page 241: the table of the twelve oppositions ("loca acronychia"), 1580 to 1604, with the date in the old
(Julian) style, the hour and minute, the longitude of Mars in degrees, minutes and seconds of a sign, the latitude
and the mean longitude of Mars from Tycho's tables. The latitudes are not typed here.

Chapter 18, pages 253 to 255: for each opposition the longitude that the vicarious hypothesis gives ("Locus Martis
in"), the observed longitude it should give ("Debet") and their difference ("Differentia"), which Kepler prints
without a sign. The sign here is computed minus observed. For 1589 the "Debet" of page 254 is 4 deg 24 min of
Scorpius, one minute more than the 4 deg 23 min of the table of page 241; both are kept, and the difference uses
the value of page 254, as Kepler does.

Longitudes: the sign number n (Aries = 1) gives 30 (n - 1) + degrees + minutes / 60 + seconds / 3600. The mean
longitude is printed as whole signs s and degrees, so it is 30 s + degrees + ... The day count uses the Julian
calendar (Meeus, Astronomical Algorithms, 1998, chapter 7, with B = 0) at 0 h of the printed day; the hours are
left out of the day count.

Run: python fetch.py  (standard library only; no download, the source is a printed book).
"""
import csv
import hashlib
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "tycho-mars.csv")
SIGNS = ["Ari", "Tau", "Gem", "Cnc", "Leo", "Vir", "Lib", "Sco", "Sgr", "Cap", "Aqr", "Psc"]

# number, year, month, day (Julian), hour, minute, longitude (sign, d, m, s) page 241, mean longitude (s, d, m, s),
# chapter 18: computed longitude (d, m, s) in the same sign, observed "Debet" (d, m, s), printed difference (m, s), page
ROWS = [
    ("I", 1580, 11, 18, 1, 31, ("Gem", 6, 28, 35), (1, 25, 49, 31), (6, 28, 44), (6, 28, 35), (0, 9), "253"),
    ("II", 1582, 12, 28, 3, 58, ("Cnc", 16, 55, 30), (3, 9, 24, 55), (16, 57, 4), (16, 55, 30), (1, 34), "253"),
    ("III", 1585, 1, 30, 19, 14, ("Leo", 21, 36, 10), (4, 20, 8, 19), (21, 37, 46), (21, 36, 10), (1, 36), "253"),
    ("IV", 1587, 3, 6, 7, 23, ("Vir", 25, 43, 0), (6, 0, 47, 40), (25, 43, 16), (25, 43, 0), (0, 16), "253"),
    ("V", 1589, 4, 14, 6, 23, ("Sco", 4, 23, 0), (7, 14, 18, 26), (4, 26, 12), (4, 24, 0), (2, 12), "254"),
    ("VI", 1591, 6, 8, 7, 43, ("Sgr", 26, 43, 0), (9, 5, 43, 55), (26, 43, 51), (26, 43, 0), (0, 51), "254"),
    ("VII", 1593, 8, 25, 17, 27, ("Psc", 12, 16, 0), (11, 9, 55, 4), (12, 16, 42), (12, 16, 0), (0, 42), "254"),
    ("VIII", 1595, 10, 31, 0, 39, ("Tau", 17, 31, 40), (1, 7, 14, 9), (17, 31, 54), (17, 31, 40), (0, 14), "254"),
    ("IX", 1597, 12, 13, 15, 44, ("Cnc", 2, 28, 0), (2, 23, 11, 56), (2, 28, 3), (2, 28, 0), (0, 3), "255"),
    ("X", 1600, 1, 18, 14, 2, ("Leo", 8, 38, 0), (4, 4, 35, 50), (8, 38, 18), (8, 38, 0), (0, 18), "255"),
    ("XI", 1602, 2, 20, 14, 13, ("Vir", 12, 27, 0), (5, 14, 59, 37), (12, 25, 13), (12, 27, 0), (1, 47), "255"),
    ("XII", 1604, 3, 28, 16, 23, ("Lib", 18, 37, 10), (6, 27, 0, 12), (18, 36, 43), (18, 37, 10), (0, 27), "255"),
]


def jd_julian(y, m, d):
    """Julian day number at 0 h of a date of the Julian calendar (Meeus, chapter 7, B = 0)."""
    if m <= 2:
        y, m = y - 1, m + 12
    return int(365.25 * (y + 4716)) + int(30.6001 * (m + 1)) + d - 1524.5


def dms(d, m, s):
    return d + m / 60 + s / 3600


def main():
    rows = []
    for num, y, mo, d, hh, mm, (sg, ld, lm, ls), (ms, md, mm2, mss), comp, obs, diff, page in ROWS:
        base = 30 * SIGNS.index(sg)
        lon = base + dms(ld, lm, ls)
        mean = 30 * ms + dms(md, mm2, mss)
        c_arcsec = round((dms(*comp) - dms(*obs)) * 3600)
        assert abs(c_arcsec) == diff[0] * 60 + diff[1], (num, c_arcsec, diff)
        if num != "V":
            assert obs == (ld, lm, ls), num
        rows.append([num, f"{y}-{mo:02d}-{d:02d}", hh, mm, sg, ld, lm, ls, f"{lon:.6f}", f"{mean:.6f}",
                     f"{base + dms(*obs):.6f}", f"{base + dms(*comp):.6f}", c_arcsec, f"{jd_julian(y, mo, d):.1f}",
                     page])
    # the mean motion of Mars from the first and the last mean longitudes
    j0, j1 = float(rows[0][13]), float(rows[-1][13])
    m0, m1 = float(rows[0][9]), float(rows[-1][9])
    turns = 12
    advance = 360 * turns + (m1 - m0)
    period = (j1 - j0) * 360 / advance
    gaps = [float(b[13]) - float(a[13]) for a, b in zip(rows, rows[1:])]
    print(f"days I to XII {j1 - j0:.1f}, mean longitude advance {advance:.4f} deg, period {period:.3f} d")
    print("gaps between oppositions (d):", [round(g) for g in gaps], f"mean {sum(gaps) / len(gaps):.1f}")
    res = [r[12] for r in rows]
    print("computed minus observed (arcsec):", res, "largest", max(abs(r) for r in res))
    assert max(abs(r) for r in res) <= 132 and 686 < period < 688
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="") as f:
        f.write("# Kepler, Astronomia nova (1609), in Frisch, Opera omnia III (1860): the table of page 241 and the "
                "test of chapter 18, pages 253-255, by data/F7/tycho-mars/fetch.py; degrees; dates Julian\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["number", "date_julian", "hour", "minute", "sign", "deg", "min", "sec", "lon_deg",
                    "mean_lon_deg", "observed_ch18_deg", "computed_ch18_deg", "computed_minus_observed_arcsec",
                    "jd_0h", "page_ch18"])
        w.writerows(rows)
    with open(OUT, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        f.write(f"{digest}  extract/tycho-mars.csv\n")


if __name__ == "__main__":
    main()
