"""Fetch the orbit of the star S2 around Sgr A*, and the orbits of the other S-stars, for A1 Chapter 10:
1. Gillessen et al. 2017 (ApJ 837, 30, "An Update on Monitoring Stellar Orbits in the Galactic Center"): the
   positions of S2 relative to Sgr A* (NTT, VLT and one Gemini epoch, 1992 to 2016) and its radial velocities (VLT
   and Keck, 2000 to 2016), from their Table 5, and the orbital elements of 40 stars, from their Table 3; both from
   VizieR J/ApJ/837/30. Their best mass and distance, M = 4.28e6 solar masses and R_0 = 8.32 kpc, are checked in the
   arXiv source of the paper (1611.09144v1).
2. GRAVITY Collaboration 2018 (A&A 615, L15): the best-fit elements of S2 of their Table A.1, from the arXiv source
   1807.09409v1, both columns (without and with Schwarzschild precession).
3. GRAVITY Collaboration 2020 (A&A 636, L5): the best-fit elements of S2 of their Table E.1, from the arXiv source
   2004.07187v1. The GRAVITY positions and velocities of 2017 to 2019 are not published as tables (they are not on
   VizieR), so only the fitted elements are here.

Sources, fetched on 2026-12-23:
- VizieR J/ApJ/837/30/table5 and table3 by ASU queries (the CfA mirror first, then CDS).
- https://arxiv.org/src/1611.09144v1, https://arxiv.org/src/1807.09409v1 and https://arxiv.org/src/2004.07187v1
  (gzipped tars, SHA-256 checked); only the .tex files are read.

The checks (the script stops if one fails):
- S2 in all four fits: P = 16.0 +- 0.1 yr, a = 0.125 +- 0.001 arcsec, e = 0.88 +- 0.01.
- The next pericentre after 2002.33 of Gillessen et al. (t_peri + P) and t_peri of GRAVITY both fall in 2018,
  between 2018.30 and 2018.42 (April 20 to June 3); GRAVITY puts it on 19 May 2018.
- Kepler's third law: M = (a R_0)^3 / P^2 (AU, years, solar masses) gives the fitted mass of each GRAVITY fit to
  0.5 percent, and that of Gillessen et al. to 5 percent (their mass is from a fit of 17 stars, not S2 alone).

What the script writes:
- extract/s2-astrometry.csv: epoch_yr, x_mas (offset in right ascension, east positive), e_x_mas, y_mas (offset in
  declination, north positive), e_y_mas, instrument. 145 rows.
- extract/s2-rv.csv: epoch_yr, rv_kms (as tabulated; VizieR labels the column heliocentric, and the paper fits
  in the local standard of rest; toward the Galactic centre the two differ by about 11 km/s, below the errors of 17 to 113 km/s), e_rv_kms,
  instrument.
  44 rows.
- extract/s-stars.csv: Table 3 of Gillessen et al., 40 stars: star, flag, a_arcsec, e_a, e, e_e, i_deg, e_i,
  Omega_deg, e_Omega, omega_deg, e_omega, tperi_yr, e_tperi, P_yr, e_P, sp_type (e early, l late), Kmag.
- extract/s2-elements.csv: fit, quantity, value, error, unit; the elements of S2 and the fitted M and R_0 of the
  four fits, as printed.
- extract/s2-derived.csv: fit, quantity, value, unit; computed by this script from s2-elements.csv: the semi-major
  axis and the pericentre and apocentre distances in AU, the Kepler mass, the speed at pericentre, and the date of
  the 2018 pericentre.

Run: python fetch.py. The cache is $XDG_CACHE_HOME/physics3/gravity-s2.
"""
import csv
import datetime
import gzip
import hashlib
import io
import math
import os
import re
import socket
import sys
import tarfile
import time
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "gravity-s2")
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}
VIZIER = ["https://vizier.cfa.harvard.edu/viz-bin/asu-tsv", "https://vizier.cds.unistra.fr/viz-bin/asu-tsv"]
T5 = ["Date", "Flag", "oRA-S2", "e_oRA-S2", "oDE-S2", "e_oDE-S2", "RV-S2", "e_RV-S2", "Inst"]
T3 = ["Star", "f_Star", "a", "e_a", "e", "e_e", "i", "e_i", "Omega", "e_Omega", "w", "e_w", "Tp", "e_Tp", "Per",
      "e_Per", "SpT", "Kmag"]
GIL = dict(url="https://arxiv.org/src/1611.09144v1", name="arxiv-1611.09144v1.tar.gz", tex="paper.tex",
           sha="b0fa83df09dfb6f0923bc6ee9dd2e26fcec2a8401517d74e379d5b7ec820f852")
G18 = dict(url="https://arxiv.org/src/1807.09409v1", name="arxiv-1807.09409v1.tar.gz",
           tex="GravitationalRedshift_arXiv_20180717.tex",
           sha="fcede8b2af8efa458aa2a3747975f7b09051c55feb5096f1c52ca6b76a15df42")
G20 = dict(url="https://arxiv.org/src/2004.07187v1", name="arxiv-2004.07187v1.tar.gz",
           tex="s2_precession_afterproof.tex",
           sha="bda7cc9454c57c8d2bfdd93e67d1c6735a516a401a97052baf34c253a765e23e")
GIL_BEST = (r"M &=& 4.28 \pm 0.10|_\mathrm{stat.} \pm 0.21|_\mathrm{sys} \times 10^6 \, M_\odot \nonumber \\ "
            r"R_0 &=& 8.32 \pm 0.07|_\mathrm{stat.} \pm 0.14|_\mathrm{sys} \, \mathrm{kpc}")
G18_DATE = r"then again on May 19\textsuperscript{th}, 2018 (MJD 58257.67)"
# the TeX names of the rows of the GRAVITY tables, and the names and units used here
NAMES = {"$f$": ("f", ""), "$f_\\mathrm{SP}$": ("f_SP", ""), "$M_\\bullet$": ("M", "1e6 Msun"),
         "$R_0$": ("R0", "pc"), "$a$": ("a", "mas"), "$e$": ("e", ""), "$i$": ("i", "deg"),
         "$\\omega$": ("omega", "deg"), "$\\Omega$": ("Omega", "deg"), "$P$": ("P", "yr"),
         "$t_{\\rm peri}$": ("tperi", "yr")}
GM_SUN = 1.32712440018e20      # m^3 s^-2
AU = 1.495978707e11            # m
YEAR = 365.25 * 86400.0        # s, the Julian year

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


def get(urls: list[str], name: str, check=None) -> bytes:
    path = os.path.join(RAW, name)
    if not os.path.exists(path):
        for url in urls:
            try:
                data = download(url)
            except OSError:
                continue
            if check is None or check(data):
                break
        else:
            sys.exit(f"no answer for {name}")
        with open(path, "wb") as f:
            f.write(data)
    return open(path, "rb").read()


def tex(spec: dict) -> str:
    data = get([spec["url"]], spec["name"])
    got = hashlib.sha256(data).hexdigest()
    if got != spec["sha"]:
        sys.exit(f"{spec['name']}: SHA-256 {got}, expected {spec['sha']}")
    print(f"{spec['name']}: SHA-256 checked")
    with tarfile.open(fileobj=io.BytesIO(gzip.decompress(data))) as t:
        return t.extractfile(spec["tex"]).read().decode("utf-8", "replace")


def squeeze(s: str) -> str:
    return " ".join(s.split())


def vizier(table: str, cols: list[str]) -> list[list[str]]:
    """The rows of a VizieR table, as strings with the white space stripped."""
    query = f"-source=J/ApJ/837/30/{table}&-out={','.join(cols)}&-out.max=unlimited"
    head = "\n" + "\t".join(cols)
    raw = get([b + "?" + query for b in VIZIER], f"J_ApJ_837_30_{table}.tsv",
              check=lambda d: head.encode() in d).decode("utf-8", "replace")
    out, seen = [], False
    for line in raw.splitlines():
        if line.startswith("#") or not line.strip():
            continue
        p = [v.strip() for v in line.split("\t")]
        if p == cols:
            seen = True
            continue
        if seen and len(p) == len(cols) and not set(p[0]) <= set("- ") and p[0] not in ("yr", ""):
            out.append(p)
    return out


def table(src: str, label: str) -> list[list[str]]:
    """The rows of the LaTeX table with the label `label`, split at &, with the trailing \\\\ dropped."""
    i = src.index(r"\label{" + label + "}")
    body = src[src.index(r"\begin{tabular}", i):src.index(r"\end{tabular}", i)]
    out = []
    for line in body.splitlines():
        line = line.strip()
        if "&" not in line:
            continue
        out.append([v.strip() for v in line.split(r"\\")[0].split("&")])
    return out


def number(cell: str) -> tuple[str, str]:
    """A cell like '$125.38 \\pm 0.18$' or '16.0526' as (value, error)."""
    m = re.fullmatch(r"\$?\s*(-?[\d.]+)\s*(?:\\pm\s*([\d.]+))?\s*\$?", cell)
    if not m:
        raise ValueError(cell)
    return m.group(1), m.group(2) or ""


def write(name: str, header: list[str], rows: list[list]) -> None:
    with open(os.path.join(EXTRACT, name), "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def date(t: float) -> str:
    """The calendar date of a time in Julian years (t = 2000.0 + (JD - 2451545.0) / 365.25)."""
    d = datetime.datetime(2000, 1, 1, 12) + datetime.timedelta(days=(t - 2000.0) * 365.25)
    return d.strftime("%Y-%m-%d")


def main() -> None:
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(EXTRACT, exist_ok=True)

    t5 = vizier("table5", T5)
    pos = [[r[0], r[2], r[3], r[4], r[5], r[8]] for r in t5 if r[2]]
    rv = [[r[0], r[6], r[7], r[8]] for r in t5 if r[6]]
    for r in pos:
        assert all(r[k] for k in range(5)), r
    for r in rv:
        assert r[1] and r[2], r
    print(f"S2 positions: {len(pos)}, {pos[0][0]} to {pos[-1][0]}, by instrument "
          f"{sorted((k, sum(r[5] == k for r in pos)) for k in {r[5] for r in pos})}")
    print(f"S2 radial velocities: {len(rv)}, {rv[0][0]} to {rv[-1][0]}, by instrument "
          f"{sorted((k, sum(r[3] == k for r in rv)) for k in {r[3] for r in rv})}")
    write("s2-astrometry.csv", ["epoch_yr", "x_mas", "e_x_mas", "y_mas", "e_y_mas", "instrument"], pos)
    write("s2-rv.csv", ["epoch_yr", "rv_kms", "e_rv_kms", "instrument"], rv)

    t3 = vizier("table3", T3)
    print(f"Table 3: {len(t3)} stars")
    if len(t3) != 40:
        sys.exit("Table 3 should hold 40 stars")
    write("s-stars.csv", ["star", "flag", "a_arcsec", "e_a", "e", "e_e", "i_deg", "e_i", "Omega_deg", "e_Omega",
                          "omega_deg", "e_omega", "tperi_yr", "e_tperi", "P_yr", "e_P", "sp_type", "Kmag"], t3)

    elements = []
    s2 = next(r for r in t3 if r[0] == "S2")
    for k, (q, unit) in zip(range(2, 16, 2), [("a", "arcsec"), ("e", ""), ("i", "deg"), ("Omega", "deg"),
                                               ("omega", "deg"), ("tperi", "yr"), ("P", "yr")]):
        elements.append(["gillessen2017", q, s2[k], s2[k + 1], unit])
    tg = tex(GIL)
    if squeeze(GIL_BEST) not in squeeze(tg):
        sys.exit("Gillessen et al.: the best estimate of M and R_0 is not in the TeX source")
    elements += [["gillessen2017", "M", "4.28", "0.10", "1e6 Msun"], ["gillessen2017", "R0", "8320", "70", "pc"]]

    t18 = tex(G18)
    if squeeze(G18_DATE) not in squeeze(t18):
        sys.exit("GRAVITY 2018: the sentence on the date of pericentre is not in the TeX source")
    for row in table(t18, "tab:a1"):
        if row[0] in NAMES:
            q, unit = NAMES[row[0]]
            for fit, cell in (("gravity2018-kepler", row[1]), ("gravity2018-precession", row[2])):
                v, e = number(cell)
                elements.append([fit, q, v, e, unit])
    t20 = tex(G20)
    for row in table(t20, "tab:t1"):
        if row[0] in NAMES:
            q, unit = NAMES[row[0]]
            v, _ = number(row[1])
            e = row[3] if len(row) > 3 else ""
            elements.append(["gravity2020", q, v, e if e != "fixed" else "", unit])
    write("s2-elements.csv", ["fit", "quantity", "value", "error", "unit"], elements)

    fits = {}
    for fit, q, v, e, unit in elements:
        fits.setdefault(fit, {})[q] = float(v) * (1000.0 if unit == "arcsec" else 1.0)   # a in mas
    derived = []
    for fit, el in fits.items():
        a_mas, e, P, R0, M = el["a"], el["e"], el["P"], el["R0"], el["M"]
        if not (abs(P - 16.0) < 0.1 and abs(a_mas - 125.0) < 1.0 and abs(e - 0.88) < 0.01):
            sys.exit(f"{fit}: P = {P}, a = {a_mas} mas, e = {e}")
        t = el["tperi"] if el["tperi"] > 2010 else el["tperi"] + P
        if not 2018.30 < t < 2018.42:
            sys.exit(f"{fit}: the pericentre of 2018 at {t}")
        a_au = a_mas / 1000.0 * R0
        mk = 4 * math.pi ** 2 * (a_au * AU) ** 3 / (GM_SUN * (P * YEAR) ** 2) / 1e6      # 1e6 solar masses
        tol = 0.05 if fit == "gillessen2017" else 0.005
        if abs(mk / M - 1) > tol:
            sys.exit(f"{fit}: Kepler mass {mk:.3f}e6 against the fitted {M}e6")
        rp, ra = a_au * (1 - e), a_au * (1 + e)
        vp = math.sqrt(GM_SUN * M * 1e6 * (1 + e) / (rp * AU)) / 1000.0
        derived += [[fit, "a", f"{a_au:.1f}", "AU"], [fit, "r_peri", f"{rp:.1f}", "AU"],
                    [fit, "r_apo", f"{ra:.0f}", "AU"], [fit, "M_kepler", f"{mk:.3f}", "1e6 Msun"],
                    [fit, "v_peri", f"{vp:.0f}", "km/s"], [fit, "tperi_2018", f"{t:.3f}", "yr"],
                    [fit, "tperi_2018_date", date(t), ""]]
        print(f"{fit}: a = {a_au:.1f} AU, r_peri = {rp:.1f} AU, M_kepler = {mk:.3f}e6 (fit {M}e6), "
              f"v_peri = {vp:.0f} km/s, pericentre {t:.3f} = {date(t)}")
    write("s2-derived.csv", ["fit", "quantity", "value", "unit"], derived)

    names = ["s-stars.csv", "s2-astrometry.csv", "s2-derived.csv", "s2-elements.csv", "s2-rv.csv"]
    sums = os.path.join(HERE, "SHA256SUMS")
    new = "".join(f"{hashlib.sha256(open(os.path.join(EXTRACT, p), 'rb').read()).hexdigest()}  extract/{p}\n"
                  for p in sorted(names))
    if os.path.exists(sums):
        old = open(sums).read()
        print("the extract is as before" if old == new else f"a checksum changed:\nnow\n{new}before\n{old}")
    else:
        with open(sums, "w") as fh:
            fh.write(new)


if __name__ == "__main__":
    main()
