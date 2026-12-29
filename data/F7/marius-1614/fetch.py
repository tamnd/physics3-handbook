"""The periods and the largest distances of the four moons of Jupiter by Simon Marius (1614), with those of Galileo
(1612) and of Kepler (1620) and the modern periods from JPL Horizons: the data of F7 Chapter 2, Section 4.

Source. Simon Marius, Mundus Iovialis anno M.DC.IX detectus ope perspicilli Belgici (Nuremberg: Lauer, 1614). The
book is in the public domain; the scan of the Biblioteca Nazionale Centrale di Firenze is
https://archive.org/details/ita-bnc-mag-00000851-001. Each value below gives the signature of its leaf and the page
of the PDF of that scan (the page of the PDF is the leaf of the scan plus one). The digits were read from the page
images, not from the OCR.

    PDF p. 22, )()( 3r: the first observation, 29 December (1609), three stars west of Jupiter.
    PDF p. 31: the diameter of Jupiter is 1 minute.
    PDF p. 40, B2r: the names Io, Europa, Ganymedes, Calisto; PDF p. 41, B2v: Kepler gave the occasion, October 1613.
    PDF p. 45, B4v: the largest distances, 13, 8, 5 and 3 minutes, when Jupiter is in quadrature with the Sun.
    PDF p. 48, C2r: the first estimates of the periods (see EARLY).
    PDF p. 63, E1v: the final periods and the daily motions (see MARIUS).
    PDF p. 64, E2r: the distances are for the mean distance of the Earth and Jupiter; the largest distance of the
    third moon is nearly the mean proportional between those of the fourth and the second, and that of the second
    nearly the mean proportional between those of the third and the first.

Galileo, Discorso intorno alle cose che stanno in su l'acqua (Florence, 1612), in Le Opere di Galileo Galilei,
Edizione Nazionale, edited by A. Favaro, volume IV (Florence: Barbera, 1894), pages 63 to 64: the periods found in
April 1611. Kepler, Epitome astronomiae Copernicanae, Book IV (1620), in Joannis Kepleri astronomi opera omnia,
edited by C. Frisch, volume VI (Frankfurt and Erlangen: Heyder and Zimmer, 1866), page 361: Marius's distances and
periods as Kepler quotes them.

Modern periods. JPL Horizons, the positions of each moon (501 to 504) from the centre of Jupiter (500@599), in the
ecliptic of J2000, each day from 1609-01-01 to 1619-01-01 (TDB), with the satellite ephemeris JUP365. The program
unwraps the angle of each moon about Jupiter in the ecliptic plane and fits a straight line to it against the time:
the slope gives the sidereal period. The synodic period, the period of a moon with respect to the line from the Sun
to Jupiter, follows from 1/T_syn = 1/T_sid - 1/T_J with the sidereal period of Jupiter, T_J = 4332.589 d (the body
data of Horizons for 599). The mean distance from Jupiter is the mean of the 3653 daily distances.

Third law. With Marius's distances a (in his minutes) and his final periods T, the program fits ln a = c + m ln T by
least squares. The periods are known to a minute or better, so the errors lie in the distances, which Marius gives in
whole minutes. A rounding to a whole number has the standard deviation 1/sqrt(12) = 0.289, so ln a has the standard
deviation 0.289/a, and each point has the weight (a/0.289)^2. The exponent of the law T = C a^k is k = 1/m, with the
standard error s_m/m^2. The same fit is made to the modern mean distances and sidereal periods.

Latitudes. Galileo's charge in Il Saggiatore (Favaro VI pp. 215 to 217) turns on the side of the plane of the moons
from which we see them. The program takes the positions of the Earth (399) from the centre of Jupiter in the same
way, and every ten days from 1609-12-01 to 1614-12-31 it gives the latitude of Jupiter seen from the Earth, above the
ecliptic, and the latitude of the Earth seen from Jupiter, above the plane of the orbit of Ganymede and of Callisto.
The plane of an orbit is fitted over 33 days about each date. Io and Europa go more than half a turn in a day, so
daily positions do not give their planes.

Witnesses. Martin Horky looked at Jupiter with Galileo's telescope at Bologna on the evening of 25 April 1610
(Favaro III pp. 140 to 141), and Kepler saw the moons at Prague before dawn on 1 September 1610 (Frisch II p. 511).
For each night the program takes the observer table of Horizons, one row an hour, seen from the centre of the Earth:
the offsets of the four moons from Jupiter (quantity 6) and the diameter, distance and elongation of Jupiter
(quantities 13, 20 and 23).

Run: python fetch.py  (standard library only). The answers of Horizons are kept in $XDG_CACHE_HOME/physics3/marius-1614.
"""
import csv
import hashlib
import math
import os
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "marius-1614.csv")
OUT_FIT = os.path.join(HERE, "extract", "third-law-fit.csv")
OUT_LAT = os.path.join(HERE, "extract", "latitudes-1610-1614.csv")
OUT_WIT = os.path.join(HERE, "extract", "witnesses-1610.csv")
NIGHTS = [("bologna", "1610-04-25 18:00", "1610-04-25 21:00"), ("prague", "1610-09-01 01:00", "1610-09-01 04:00")]
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "marius-1614")
API = "https://ssd.jpl.nasa.gov/api/horizons.api"
T_JUPITER = 4332.589          # days, sidereal period of Jupiter, Horizons body data of 599
D_JUPITER = 2 * 71492.0       # km, equatorial diameter of Jupiter at 1 bar, Horizons body data of 599
ROUND_SD = 1 / math.sqrt(12)  # standard deviation of a rounding to a whole number

MOONS = [("Io", "501", "I"), ("Europa", "502", "II"), ("Ganymede", "503", "III"), ("Callisto", "504", "IV")]

# Marius, E1v (PDF p. 63): the final periods (days, hours, minutes, seconds) and the daily motions (signs of 30
# degrees, degrees, minutes, seconds, thirds); B4v (PDF p. 45): the largest distances in minutes.
MARIUS = {
    "I": ((1, 18, 28, 30), (6, 23, 25, 0, 0), 3),
    "II": ((3, 13, 18, 0), (3, 11, 17, 22, 0), 5),
    "III": ((7, 3, 56, 34), (1, 20, 14, 57, 0), 8),
    "IV": ((16, 18, 9, 15), (0, 21, 29, 3, 30), 13),
}
# Marius, C2r (PDF p. 48): the estimates of 1610 and of March 1611 (days, hours, minutes).
EARLY = {"IV": [("1610, within seven or eight months", (17, 0, 0)), ("March 1611", (16, 18, 0))],
         "III": [("end of 1610", (7, 0, 0)), ("March 1611", (7, 3, 53))]}
# Galileo, Favaro IV pp. 63 to 64: days and hours ("1 e ore 18 e quasi mezza", "3, or. 13 e un terzo", "7, ore 4",
# "16, or. 18").
GALILEO = {"I": (1, 18.5), "II": (3, 13 + 1 / 3), "III": (7, 4), "IV": (16, 18)}
# Kepler, Frisch VI p. 361: "dies 1. h. 18 1/2, dies 3. h. 13 1/3, dies 7. h. 3, dies 16. h. 18"; distances 3, 5, 8,
# 13 ("vel 14 Galilaeo").
KEPLER = {"I": (1, 18.5), "II": (3, 13 + 1 / 3), "III": (7, 3), "IV": (16, 18)}


def days(d, h=0, m=0, s=0):
    return d + h / 24 + m / 1440 + s / 86400


def degrees(signs, d, m, s, t):
    return 30 * signs + d + m / 60 + s / 3600 + t / 216000


def query(code: str) -> str:
    """The positions of one moon from the centre of Jupiter, from the cache when it is there."""
    path = os.path.join(RAW, f"vectors-{code}.txt")
    if not os.path.exists(path):
        params = {"format": "text", "COMMAND": f"'{code}'", "CENTER": "'500@599'", "EPHEM_TYPE": "'VECTORS'",
                  "START_TIME": "'1609-01-01'", "STOP_TIME": "'1619-01-01'", "STEP_SIZE": "'1 d'",
                  "REF_PLANE": "'ECLIPTIC'", "VEC_TABLE": "'1'", "CSV_FORMAT": "'YES'", "OUT_UNITS": "'KM-D'",
                  "OBJ_DATA": "'NO'"}
        url = API + "?" + urllib.parse.urlencode(params, quote_via=urllib.parse.quote)
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=600) as r, open(path, "w", encoding="utf-8") as f:
            f.write(r.read().decode())
    return open(path, encoding="utf-8").read()


def observer(night: tuple[str, str, str], code: str, quantities: str) -> list[list[str]]:
    """One row an hour of the observer table of Horizons, seen from the centre of the Earth, for one of the NIGHTS
    (Gregorian dates, UT), from the cache when it is there."""
    place, start, stop = night
    path = os.path.join(RAW, f"{place}-{code}.txt")
    if not os.path.exists(path):
        params = {"format": "text", "COMMAND": f"'{code}'", "CENTER": "'500@399'", "EPHEM_TYPE": "'OBSERVER'",
                  "START_TIME": f"'{start}'", "STOP_TIME": f"'{stop}'", "STEP_SIZE": "'1 h'",
                  "QUANTITIES": f"'{quantities}'", "CAL_TYPE": "'GREGORIAN'", "CSV_FORMAT": "'YES'",
                  "OBJ_DATA": "'NO'"}
        url = API + "?" + urllib.parse.urlencode(params, quote_via=urllib.parse.quote)
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=600) as r, open(path, "w", encoding="utf-8") as f:
            f.write(r.read().decode())
    text = open(path, encoding="utf-8").read()
    return [[c.strip() for c in ln.split(",")] for ln in
            text.split("$$SOE")[1].split("$$EOE")[0].strip().splitlines()]


def vectors(code: str) -> list[tuple[float, float, float, float]]:
    """Julian date and x, y, z (km) from the centre of Jupiter, each day from 1609 to 1618."""
    text = query(code)
    if code != "399":
        assert "jup365" in text.lower(), f"{code}: the answer does not name the ephemeris JUP365"
    rows = []
    for ln in text.split("$$SOE")[1].split("$$EOE")[0].strip().splitlines():
        p = [s.strip() for s in ln.split(",")]
        rows.append((float(p[0]), float(p[2]), float(p[3]), float(p[4])))
    return rows


def horizons(code: str, guess: float) -> tuple[float, float, int]:
    """Sidereal period (days) and mean distance (km) of one moon over 1609 to 1618."""
    rows = vectors(code)
    angles = []
    for k, (jd, x, y, _) in enumerate(rows):
        a = math.atan2(y, x)
        if k:
            pred = angles[-1] + 2 * math.pi * (jd - rows[k - 1][0]) / guess
            a = pred + (a - pred + math.pi) % (2 * math.pi) - math.pi
        angles.append(a)
    n = len(rows)
    ts = [r[0] for r in rows]
    mt, ma = sum(ts) / n, sum(angles) / n
    slope = sum((t - mt) * (a - ma) for t, a in zip(ts, angles)) / sum((t - mt) ** 2 for t in ts)
    resid = [a - ma - slope * (t - mt) for t, a in zip(ts, angles)]
    assert max(abs(r) for r in resid) < 0.05, code      # the unwrapping kept every turn
    dist = sum(math.sqrt(x * x + y * y + z * z) for _, x, y, z in rows) / n
    return 2 * math.pi / slope, dist, n


def unit(v):
    n = math.sqrt(sum(c * c for c in v))
    return [c / n for c in v]


def latitudes():
    """Every ten days from 1609-12-01 to 1614-12-31: the latitude of Jupiter seen from the Earth, from the ecliptic,
    and the latitude of the Earth seen from Jupiter, from the plane of the orbit of Ganymede and of Callisto. The plane
    of an orbit is the normal of the sum of r(t) x r(t + 1 d) over 33 days centred on the date."""
    earth = vectors("399")
    moons = {code: vectors(code) for code in ("503", "504")}
    jd0 = earth[0][0]
    out = []
    for k, (jd, ex, ey, ez) in enumerate(earth):
        if jd < 2309069.5 or jd > 2310925.5 or (jd - 2309069.5) % 10:     # 1609-12-01 to 1614-12-31
            continue
        assert abs(jd - jd0 - k) < 1e-6
        e = unit([ex, ey, ez])
        row = [jd, math.degrees(math.asin(-e[2]))]
        for code in ("503", "504"):
            r = moons[code]
            n = [0.0, 0.0, 0.0]
            for i in range(k - 16, k + 16):
                (_, x1, y1, z1), (_, x2, y2, z2) = r[i], r[i + 1]
                n[0] += y1 * z2 - z1 * y2
                n[1] += z1 * x2 - x1 * z2
                n[2] += x1 * y2 - y1 * x2
            n = unit(n)
            assert n[2] > 0.99                                            # the orbit turns the same way as the planets
            row.append(math.degrees(math.asin(sum(a * b for a, b in zip(n, e)))))
        out.append(row)
    return out


def calendar(jd):
    """Gregorian date of a Julian date at 0 h."""
    z = int(jd + 0.5)
    a = int((z - 1867216.25) / 36524.25)
    a = z + 1 + a - a // 4
    b = a + 1524
    c = int((b - 122.1) / 365.25)
    d = int(365.25 * c)
    e = int((b - d) / 30.6001)
    day = b - d - int(30.6001 * e)
    month = e - 1 if e < 14 else e - 13
    year = c - 4716 if month > 2 else c - 4715
    return f"{year:04d}-{month:02d}-{day:02d}"


def line(xs, ys, ws=None):
    """Weighted least squares y = c + m x; returns m, its standard error and chi-square (weights 1/sd^2), or the
    standard error from the scatter when no weights are given."""
    n = len(xs)
    w = ws or [1.0] * n
    sw = sum(w)
    mx, my = sum(wi * x for wi, x in zip(w, xs)) / sw, sum(wi * y for wi, y in zip(w, ys)) / sw
    sxx = sum(wi * (x - mx) ** 2 for wi, x in zip(w, xs))
    m = sum(wi * (x - mx) * (y - my) for wi, x, y in zip(w, xs, ys)) / sxx
    c = my - m * mx
    chi2 = sum(wi * (y - c - m * x) ** 2 for wi, x, y in zip(w, xs, ys))
    sm = math.sqrt(1 / sxx) if ws else math.sqrt(chi2 / (n - 2) / sxx)
    return m, sm, chi2, c


def main():
    os.makedirs(RAW, exist_ok=True)
    rows, pts, modern = [], [], []
    for name, code, num in MOONS:
        period, motion, elong = MARIUS[num]
        t_m = days(*period)
        w_m = degrees(*motion)
        assert abs(360 / t_m - w_m) < 0.0015 * w_m, (num, 360 / t_m, w_m)   # his daily motion is 360/T
        t_sid, dist, n = horizons(code, {"I": 1.769, "II": 3.551, "III": 7.155, "IV": 16.69}[num])
        assert n == 3653
        t_syn = 1 / (1 / t_sid - 1 / T_JUPITER)
        t_g, t_k = days(GALILEO[num][0], GALILEO[num][1]), days(KEPLER[num][0], KEPLER[num][1])
        rows.append([num, name, "%d d %d h %d min %d s" % period, f"{t_m:.6f}", f"{w_m:.5f}", elong, f"{t_g:.4f}",
                     f"{t_k:.4f}", f"{t_sid:.6f}", f"{t_syn:.6f}", f"{(t_m - t_syn) * 1440:.1f}", f"{dist:.0f}",
                     f"{dist / D_JUPITER:.2f}"])
        pts.append((elong, t_m))
        modern.append((dist, t_sid))
        print(f"{num:4s} {name:9s} Marius {t_m:.6f} d ({w_m:.4f} deg/d), {elong} min; Galileo {t_g:.4f}; "
              f"Kepler {t_k:.4f}; Horizons sidereal {t_sid:.6f}, synodic {t_syn:.6f}, Marius - synodic "
              f"{(t_m - t_syn) * 1440:+.1f} min; mean distance {dist:.0f} km = {dist / D_JUPITER:.2f} diameters")
    # the mean proportionals of E2r
    print("8^2 =", 8 ** 2, "against 13 x 5 =", 13 * 5, "; 5^2 =", 5 ** 2, "against 8 x 3 =", 8 * 3)
    lx = [math.log(t) for _, t in pts]
    ly = [math.log(a) for a, _ in pts]
    m, sm, chi2, c = line(lx, ly, [(a / ROUND_SD) ** 2 for a, _ in pts])
    k, sk = 1 / m, sm / m ** 2
    m0, sm0, _, _ = line(ly, lx)                      # plain: ln T on ln a, error from the scatter
    mm, smm, _, _ = line([math.log(t) for _, t in modern], [math.log(d) for d, _ in modern])
    print(f"Marius, ln a on ln T weighted by the rounding: m = {m:.4f} +- {sm:.4f}, chi2 = {chi2:.2f} for 2 degrees "
          f"of freedom; k = 1/m = {k:.3f} +- {sk:.3f}")
    print(f"Marius, plain ln T on ln a: k = {m0:.3f} +- {sm0:.3f}")
    print(f"Horizons, ln a on ln T: m = {mm:.5f} +- {smm:.5f}; k = {1 / mm:.4f}")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="") as f:
        f.write("# Marius, Mundus Iovialis (1614), E1v and B4v; Galileo, Discorso (1612), Favaro IV pp. 63-64; Kepler, "
                "Epitome IV (1620), Frisch VI p. 361; JPL Horizons JUP365, 1609-1618; by data/F7/marius-1614/fetch.py\n")
        wr = csv.writer(f, lineterminator="\n")
        wr.writerow(["moon", "name", "marius_period", "marius_period_day", "marius_daily_motion_deg",
                     "marius_largest_distance_arcmin", "galileo_1612_period_day", "kepler_1620_period_day",
                     "horizons_sidereal_period_day", "horizons_synodic_period_day", "marius_minus_synodic_min",
                     "horizons_mean_distance_km", "horizons_mean_distance_diameters"])
        wr.writerows(rows)
    with open(OUT_FIT, "w", newline="") as f:
        f.write("# Third law T = C a^k from ln a = c + m ln T, k = 1/m, by data/F7/marius-1614/fetch.py\n")
        wr = csv.writer(f, lineterminator="\n")
        wr.writerow(["quantity", "value", "std_error"])
        wr.writerows([["marius_m", f"{m:.4f}", f"{sm:.4f}"], ["marius_c", f"{c:.4f}", ""],
                      ["marius_chi2", f"{chi2:.2f}", ""], ["marius_k", f"{k:.3f}", f"{sk:.3f}"],
                      ["marius_k_plain", f"{m0:.3f}", f"{sm0:.3f}"], ["horizons_k", f"{1 / mm:.4f}", ""]])
    lat = latitudes()
    with open(OUT_LAT, "w", newline="") as f:
        f.write("# JPL Horizons, vectors of the Earth (399), Ganymede (503) and Callisto (504) from the centre of Jupiter, "
                "ecliptic of J2000; by data/F7/marius-1614/fetch.py\n")
        wr = csv.writer(f, lineterminator="\n")
        wr.writerow(["date", "jupiter_ecliptic_latitude_deg", "earth_latitude_ganymede_plane_deg",
                     "earth_latitude_callisto_plane_deg"])
        for jd, bj, bg, bc in lat:
            wr.writerow([calendar(jd), f"{bj:.3f}", f"{bg:.3f}", f"{bc:.3f}"])
    for jd, bj, bg, bc in lat[::9]:
        print(f"{calendar(jd)}  Jupiter {bj:+.3f}  Earth above Ganymede {bg:+.3f}, Callisto {bc:+.3f}")
    with open(OUT_WIT, "w", newline="") as f:
        f.write("# JPL Horizons, geocentric: the moons east of Jupiter (x) and north (y) in seconds of arc, and the "
                "diameter, distance and elongation of Jupiter, on the nights of Horky at Bologna (25 April 1610) and "
                "of Kepler at Prague (1 September 1610); by data/F7/marius-1614/fetch.py\n")
        wr = csv.writer(f, lineterminator="\n")
        wr.writerow(["night", "date_ut", "body", "x_arcsec", "y_arcsec", "diam_arcsec", "delta_au", "elongation_deg"])
        for night in NIGHTS:
            jup = observer(night, "599", "13,20,23")
            moons = {name: observer(night, code, "6") for name, code, _ in MOONS}
            for k, row in enumerate(jup):
                date = row[0]
                vals = [v for v in row[1:] if v not in ("", "*", "m", "N", "C", "A")]
                wr.writerow([night[0], date, "Jupiter", "", "", vals[0], vals[1], vals[3]])
                print(f"{date}: Jupiter {vals[0]} arcsec, {vals[1]} au, {vals[3]} {vals[4]} from the Sun", end=";")
                for name, _, _ in MOONS:
                    r = [v for v in moons[name][k][1:] if v not in ("", "*", "m", "N", "C", "A")]
                    assert moons[name][k][0] == date
                    wr.writerow([night[0], date, name, r[0], r[1], "", "", ""])
                    print(f" {name} {float(r[0]) / 60:+.2f}'", end="")
                print()
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        for p in (OUT, OUT_FIT, OUT_LAT, OUT_WIT):
            f.write(f"{hashlib.sha256(open(p, 'rb').read()).hexdigest()}  extract/{os.path.basename(p)}\n")


if __name__ == "__main__":
    main()
