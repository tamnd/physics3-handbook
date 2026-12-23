"""Fetch the Gaia DR3 astrometry of the Hyades members and of a few nearby stars, and the parallax uncertainty of
Gaia DR3 against the G magnitude, for A1 chapter 6.

Sources: (1) the members of the Hyades in Table A.1a of Gaia Collaboration, Babusiaux and others (2018), A&A 616,
A10, read from VizieR (catalogue J/A+A/616/A10/tablea1a); the table gives Gaia DR2 source identifiers. (2) The Gaia
archive of ESA (https://gea.esac.esa.int/tap-server/tap), Gaia DR3, by ADQL queries. Fetched on 2026-12-22.

The member list gives 515 stars of the Hyades by their DR2 identifiers. The program finds the DR3 source of each in
the table gaiadr3.dr2_neighbourhood that the archive gives for this purpose, and keeps the one at the smallest angular
distance. For each member it writes the DR3 values; the DR2 values of the paper are not used.

The program also evaluates, for each five-parameter solution of 6 <= G <= 21 and 1.1 <= nu_eff <= 1.9 per micrometre,
the parallax zero point Z5 of Lindegren and others (2021), A&A 649, A4, Table 9 with Eqs. (A.1) to (A.4): a sum of
coefficients that are linear in G between the knots of the table, times functions of the colour nu_eff and of the
sine of the ecliptic latitude. The corrected parallax is parallax - zpt. The column is empty where the recipe does
not apply.

The parallax uncertainty against G comes from two server-side counts of sources in bins of G (0.5 mag) and of
log10(parallax_error) (0.02 dex), over a random subset of DR3 (random_index < 2 000 000 for all G, and
random_index < 40 000 000 for G < 13, where the first subset has few stars). The program takes the median in each G bin
from the counts, interpolating inside the bin of the median. No row of the catalogue is downloaded for this part.

Extracts:
  extract/hyades.csv: one row per member: source_id (DR3), dr2_source_id, ra and dec (degrees, ICRS, epoch 2016.0),
    parallax and parallax_error (mas), pmra (the proper motion in right ascension times cos(dec)), pmra_error, pmdec,
    pmdec_error (mas/yr), phot_g_mean_mag, bp_rp (mag), radial_velocity and radial_velocity_error (km/s, empty where
    DR3 has none), astrometric_params_solved (31 or 95), zpt (mas, the Z5 above).
  extract/nearby-stars.csv: Barnard's star, 61 Cygni A and 61 Cygni B, with the same astrometric columns and the
    radial velocity.
  extract/barnard-field.csv: the DR3 sources of G < 18 in a box 6 arcmin square around the 2016.0 position of
    Barnard's star, with ra, dec, parallax, pmra, pmdec and G.
  extract/parallax-error-by-g.csv: G_lo, G_hi, n (sources in the subset), the median parallax_error (mas) and the
    random_index limit of the subset.

Use:
    python3 -I fetch.py DIR

DIR is a new, empty directory for the downloaded files, which are not in the repository. The program writes the
extracts and compares their SHA-256 with SHA256SUMS (or writes SHA256SUMS if it is missing).

Checks: 515 members; every member has a DR3 match within 1 arcsec; the median parallax of the members lies between 20
and 23 mas; the median parallax error grows with G from G = 13 to G = 20.
"""

import csv
import hashlib
import math
import os
import sys
import time
import urllib.parse
import urllib.request

VIZIER = ["https://vizier.cfa.harvard.edu/viz-bin/asu-tsv", "https://vizier.cds.unistra.fr/viz-bin/asu-tsv"]
MEMBERS = "?-source=J/A%2bA/616/A10/tablea1a&Cluster=Hyades&-out.max=unlimited&-out=Source,Cluster"
TAP = "https://gea.esac.esa.int/tap-server/tap/async"
HERE = os.path.dirname(os.path.abspath(__file__))
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}
BARNARD = 4472832130942575872

ASTRO = ("g.source_id, g.ra, g.dec, g.parallax, g.parallax_error, g.pmra, g.pmra_error, g.pmdec, g.pmdec_error, "
         "g.phot_g_mean_mag, g.bp_rp, g.radial_velocity, g.radial_velocity_error, g.astrometric_params_solved, "
         "g.nu_eff_used_in_astrometry, g.ecl_lat")

# Lindegren and others (2021), A&A 649, A4, Table 9: knots in G and the coefficients q00 q01 q02 q10 q11 q20 q30 q40
# (micro-arcsec, micro-arcsec micrometre, micro-arcsec micrometre^3); a dash in the table is 0.
L21_G = [6.0, 10.8, 11.2, 11.8, 12.2, 12.9, 13.1, 15.9, 16.1, 17.5, 19.0, 20.0, 21.0]
L21_Q = [
    [-26.98, -9.62, 27.40, -25.1, -0.0, -1257, 0, 0],
    [-27.23, -3.07, 23.04, 35.3, 15.7, -1257, 0, 0],
    [-30.33, -9.23, 9.08, -88.4, -11.8, -1257, 0, 0],
    [-33.54, -10.08, 13.28, -126.7, 11.6, -1257, 0, 0],
    [-13.65, -0.07, 9.35, -111.4, 40.6, -1257, 0, 0],
    [-19.53, -1.64, 15.86, -66.8, 20.6, -1257, 0, 0],
    [-37.99, 2.63, 16.14, -5.7, 14.0, -1257, 107.9, 104.3],
    [-38.33, 5.61, 15.42, 0, 18.7, -1189, 243.8, 155.2],
    [-31.05, 2.83, 8.59, 0, 15.5, -1404, 105.5, 170.7],
    [-29.18, -0.09, 2.41, 0, 24.5, -1165, 189.7, 325.0],
    [-18.40, 5.98, -6.46, 0, 5.5, 0, 0, 276.6],
    [-12.65, -4.57, -7.46, 0, 97.9, 0, 0, 0],
    [-18.22, -15.24, -18.54, 0, 128.2, 0, 0, 0],
]


def z5(g: float, nu: float, ecl_lat: float) -> float:
    """The parallax zero point of a five-parameter solution in mas (Lindegren and others 2021, Table 9)."""
    i = max(j for j in range(len(L21_G) - 1) if L21_G[j] <= g) if g < L21_G[-1] else len(L21_G) - 2
    t = (g - L21_G[i]) / (L21_G[i + 1] - L21_G[i])
    q = [a + t * (b - a) for a, b in zip(L21_Q[i], L21_Q[i + 1])]
    c1 = max(-0.24, min(0.24, nu - 1.48))
    c2 = min(0.24, max(0.0, 1.48 - nu)) ** 3
    c3 = min(0.0, nu - 1.24)
    c4 = max(0.0, nu - 1.72)
    s = math.sin(math.radians(ecl_lat))
    b1, b2 = s, s * s - 1 / 3
    z = q[0] + q[1] * b1 + q[2] * b2 + q[3] * c1 + q[4] * c1 * b1 + q[5] * c2 + q[6] * c3 + q[7] * c4
    return z / 1000


def get(url: str) -> bytes:
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=300) as r:
        return r.read()


def adql(query: str, path: str) -> list[dict]:
    """Run one query as an asynchronous job of the Gaia archive (the synchronous service turns jobs away when it is
    busy), keep the CSV result in path, and return its rows."""
    if not os.path.exists(path):
        body = urllib.parse.urlencode({"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "PHASE": "RUN",
                                       "QUERY": query}).encode()
        with urllib.request.urlopen(urllib.request.Request(TAP, data=body, headers=UA), timeout=300) as r:
            job = r.geturl()
        for _ in range(300):
            phase = get(job + "/phase").decode().strip()
            if phase == "COMPLETED":
                break
            if phase in ("ERROR", "ABORTED"):
                sys.exit(f"the archive job {job} ended in {phase}")
            time.sleep(4)
        else:
            sys.exit(f"the archive job {job} did not finish")
        with open(path, "wb") as f:
            f.write(get(job + "/results/result"))
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def members(path: str) -> list[int]:
    if not os.path.exists(path):
        for base in VIZIER:
            try:
                raw = get(base + MEMBERS)
                break
            except OSError:
                continue
        else:
            sys.exit("VizieR did not answer")
        with open(path, "wb") as f:
            f.write(raw)
    ids = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            p = line.rstrip("\n").split("\t")
            if len(p) >= 2 and p[0].strip().isdigit() and p[1].strip() == "Hyades":
                ids.append(int(p[0]))
    return ids


def num(s: str, fmt: str) -> str:
    return "" if s in ("", None) else format(float(s), fmt)


def write(name: str, header: str, cols: list[str], rows: list[list[str]]) -> str:
    out = os.path.join(EXTRACT, name)
    with open(out, "w", newline="") as f:
        f.write(header + "\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(cols)
        w.writerows(rows)
    return out


def median_by_g(rows: list[dict], gmin: float, gmax: float) -> dict[float, tuple[int, float]]:
    bins: dict[int, dict[int, int]] = {}
    for r in rows:
        bins.setdefault(int(float(r["gq"])), {})[int(float(r["eq"]))] = int(r["n"])
    out = {}
    for gq, h in bins.items():
        g = gq / 2
        n = sum(h.values())
        if not (gmin <= g < gmax) or n < 20:
            continue
        c = 0
        for e in sorted(h):
            if c + h[e] >= n / 2:
                out[g] = (n, 10 ** ((e + (n / 2 - c) / h[e]) / 50))
                break
            c += h[e]
    return out


ASTRO_COLS = ["source_id", "ra", "dec", "parallax", "parallax_error", "pmra", "pmra_error", "pmdec", "pmdec_error",
              "phot_g_mean_mag", "bp_rp", "radial_velocity", "radial_velocity_error"]


def astro(r: dict) -> list[str]:
    return ([r["source_id"], num(r["ra"], ".8f"), num(r["dec"], ".8f")]
            + [num(r[k], ".4f") for k in ASTRO_COLS[3:11]] + [num(r[k], ".2f") for k in ASTRO_COLS[11:]])


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit("use: python3 -I fetch.py DIR")
    d = sys.argv[1]
    os.makedirs(EXTRACT, exist_ok=True)
    tag = "Gaia DR3 (Gaia Collaboration, Vallenari and others 2023), ESA Gaia archive, by data/A1/gaia-dr3-hyades/fetch.py"
    outs = []

    ids = members(os.path.join(d, "members.tsv"))
    assert len(ids) == 515, len(ids)
    q = ("SELECT n.dr2_source_id, n.angular_distance, " + ASTRO + " FROM gaiadr3.dr2_neighbourhood AS n "
         "JOIN gaiadr3.gaia_source AS g ON g.source_id = n.dr3_source_id WHERE n.dr2_source_id IN ("
         + ",".join(map(str, ids)) + ")")
    best: dict[int, dict] = {}
    for r in adql(q, os.path.join(d, "hyades.csv")):
        k = int(r["dr2_source_id"])
        if k not in best or float(r["angular_distance"]) < float(best[k]["angular_distance"]):
            best[k] = r
    assert set(best) == set(ids), len(set(ids) - set(best))
    assert max(float(r["angular_distance"]) for r in best.values()) < 1000
    rows = []
    for k in ids:
        r = best[k]
        z = ""
        if r["astrometric_params_solved"] == "31" and r["nu_eff_used_in_astrometry"]:
            g, nu = float(r["phot_g_mean_mag"]), float(r["nu_eff_used_in_astrometry"])
            if 6 <= g <= 21 and 1.1 <= nu <= 1.9:
                z = format(z5(g, nu, float(r["ecl_lat"])), ".4f")
        a = astro(r)
        rows.append(a[:1] + [str(k)] + a[1:] + [r["astrometric_params_solved"], z])
    plx = sorted(float(r[4]) for r in rows if r[4])
    assert 20 < plx[len(plx) // 2] < 23, plx[len(plx) // 2]
    outs.append(write("hyades.csv", "# Hyades members of Gaia Collaboration, Babusiaux and others (2018), with " + tag,
                      ASTRO_COLS[:1] + ["dr2_source_id"] + ASTRO_COLS[1:] + ["astrometric_params_solved", "zpt"], rows))

    q = ("SELECT " + ASTRO + " FROM gaiadr3.gaia_source AS g WHERE g.source_id = " + str(BARNARD)
         + " OR (1 = CONTAINS(POINT(g.ra, g.dec), CIRCLE(316.75, 38.76, 0.05)) AND g.phot_g_mean_mag < 7)")
    near = adql(q, os.path.join(d, "nearby.csv"))
    assert len(near) == 3, len(near)
    cyg = sorted((r for r in near if int(r["source_id"]) != BARNARD), key=lambda r: float(r["phot_g_mean_mag"]))
    names = {cyg[0]["source_id"]: "61 Cyg A", cyg[1]["source_id"]: "61 Cyg B", str(BARNARD): "Barnard's star"}
    near.sort(key=lambda r: names[r["source_id"]])
    outs.append(write("nearby-stars.csv", "# Barnard's star and 61 Cygni A and B, " + tag, ["name"] + ASTRO_COLS,
                      [[names[r["source_id"]]] + astro(r) for r in near]))

    b = next(r for r in near if int(r["source_id"]) == BARNARD)
    ra0, de0 = float(b["ra"]), float(b["dec"])
    half = 3 / 60
    dra = half / math.cos(math.radians(de0))
    q = (f"SELECT g.source_id, g.ra, g.dec, g.parallax, g.pmra, g.pmdec, g.phot_g_mean_mag FROM gaiadr3.gaia_source AS g "
         f"WHERE g.ra BETWEEN {ra0 - dra:.6f} AND {ra0 + dra:.6f} AND g.dec BETWEEN {de0 - half:.6f} AND "
         f"{de0 + half:.6f} AND g.phot_g_mean_mag < 18 AND g.source_id <> {BARNARD}")
    field = adql(q, os.path.join(d, "field.csv"))
    field.sort(key=lambda r: float(r["phot_g_mean_mag"]))
    outs.append(write("barnard-field.csv", "# Sources of G < 18 in a box 6 arcmin square around Barnard's star "
                      f"(centre ra {ra0:.6f}, dec {de0:.6f}, epoch 2016.0), " + tag,
                      ["source_id", "ra", "dec", "parallax", "pmra", "pmdec", "phot_g_mean_mag"],
                      [[r["source_id"], num(r["ra"], ".8f"), num(r["dec"], ".8f"), num(r["parallax"], ".4f"),
                        num(r["pmra"], ".4f"), num(r["pmdec"], ".4f"), num(r["phot_g_mean_mag"], ".4f")]
                       for r in field]))

    count = ("SELECT FLOOR(phot_g_mean_mag*2) AS gq, FLOOR(LOG10(parallax_error)*50) AS eq, COUNT(*) AS n "
             "FROM gaiadr3.gaia_source WHERE random_index < {lim} AND parallax IS NOT NULL "
             "AND phot_g_mean_mag IS NOT NULL{extra} GROUP BY gq, eq")
    faint = median_by_g(adql(count.format(lim=2000000, extra=""), os.path.join(d, "count-all.csv")), 13, 21)
    bright = median_by_g(adql(count.format(lim=40000000, extra=" AND phot_g_mean_mag < 13"),
                              os.path.join(d, "count-bright.csv")), 0, 13)
    med = sorted([(g, n, m, 40000000) for g, (n, m) in bright.items()]
                 + [(g, n, m, 2000000) for g, (n, m) in faint.items()])
    by = {g: m for g, _, m, _ in med}
    assert by[13.0] < by[15.0] < by[17.0] < by[19.0] < by[20.0], by
    outs.append(write("parallax-error-by-g.csv", "# Median parallax_error of Gaia DR3 in bins of G, from counts over "
                      "a random subset (random_index below the limit), " + tag,
                      ["G_lo", "G_hi", "n", "median_parallax_error_mas", "random_index_limit"],
                      [[f"{g:.1f}", f"{g + 0.5:.1f}", str(n), f"{m:.4f}", str(lim)] for g, n, m, lim in med]))

    sums = os.path.join(HERE, "SHA256SUMS")
    lines = []
    for o in outs:
        with open(o, "rb") as f:
            lines.append(f"{hashlib.sha256(f.read()).hexdigest()}  extract/{os.path.basename(o)}")
    if os.path.exists(sums):
        with open(sums) as f:
            old = f.read().split("\n")
        for line in lines:
            print("as before:" if line in old else "changed:", line)
    else:
        with open(sums, "w") as f:
            f.write("\n".join(lines) + "\n")
        print("wrote SHA256SUMS")


if __name__ == "__main__":
    main()
