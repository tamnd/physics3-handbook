"""Fetch the Gaia DR3 sample of the stars within 100 pc for A1 chapter 8, the Hertzsprung-Russell diagram.

Source: the Gaia archive of ESA (https://gea.esac.esa.int/tap-server/tap), table gaiadr3.gaia_source, by ADQL
queries as asynchronous jobs. Fetched on 2026-12-22.

The stars within 100 pc are the sources with a parallax above 10 mas: 574 531 sources in Gaia DR3. All of them at
full precision would take about 55 MB, far above the 2 MB that an extract may hold (docs/content-format.md, section 7).
So the extract has three parts:

  1. A random subset of all the sources with parallax > 10 mas, with no other cut, so that the reader can make the
     cuts on the parallax error and on the photometry. Gaia gives each source a random_index, a random permutation of
     0 to 1 811 709 770 (one for each source of DR3). The sources with random_index < 40 000 000 are a random 2.21
     percent of the catalogue, and of the 100 pc sample. The query is exact, so a new run gives the same rows.
  2. The counts of the full sample on a grid of colour and absolute magnitude (a Hess diagram), for the sources with
     parallax > 10 mas, a BP - RP colour, and the filters of the Hertzsprung-Russell diagrams of Gaia DR2 (Gaia
     Collaboration, Babusiaux and others 2018, section 2.1 and appendix B): parallax_over_error > 10, flux over error
     above 50 in G and 20 in BP and RP, the BP/RP excess factor between 1.0 + 0.015 (BP-RP)^2 and 1.3 + 0.06
     (BP-RP)^2, more than 8 visibility periods, and their cut on the chi-square of the astrometric fit. Without them
     a smear of faint sources with wrong BP and RP fluxes fills the space between the white dwarfs and the main
     sequence. The counts are made by the archive; no row of the catalogue is downloaded for this part. The absolute
     magnitude is M_G = G + 5 log10(parallax / mas) - 10,
     with no correction for dust (within 100 pc the dimming is a few hundredths of a magnitude) and no correction of
     the parallax zero point (about 0.02 mas, 0.2 percent of a parallax of 10 mas). A few sources have a BP - RP
     colour but no G magnitude; they have no M_G and are left out of the counts.
  3. The number of sources with parallax > 10 mas in bins of log10(parallax_over_error) 0.5 wide, with and without
     the condition of a BP - RP colour.

The queries:

  SAMPLE = SELECT source_id, ra, dec, parallax, parallax_error, phot_g_mean_mag, phot_bp_mean_mag,
           phot_rp_mean_mag, bp_rp, ruwe FROM gaiadr3.gaia_source
           WHERE parallax > 10 AND random_index < 40000000
  HESS   = SELECT FLOOR(bp_rp * 40) AS ci, FLOOR((phot_g_mean_mag + 5 * LOG10(parallax) - 10) * 20) AS mi,
           COUNT(*) AS n FROM gaiadr3.gaia_source
           WHERE parallax > 10 AND parallax_over_error > 10 AND bp_rp IS NOT NULL
           AND phot_g_mean_flux_over_error > 50 AND phot_rp_mean_flux_over_error > 20
           AND phot_bp_mean_flux_over_error > 20
           AND phot_bp_rp_excess_factor < 1.3 + 0.06 * POWER(bp_rp, 2)
           AND phot_bp_rp_excess_factor > 1.0 + 0.015 * POWER(bp_rp, 2)
           AND visibility_periods_used > 8
           AND astrometric_chi2_al / (astrometric_n_good_obs_al - 5)
               < 1.44 * GREATEST(1, EXP(-0.4 * (phot_g_mean_mag - 19.5)))
           GROUP BY ci, mi
  COUNT  = SELECT FLOOR(LOG10(parallax_over_error) * 2) AS lq, COUNT(*) AS n FROM gaiadr3.gaia_source
           WHERE parallax > 10 [AND bp_rp IS NOT NULL] GROUP BY lq

Extracts:
  extract/sample-100pc.csv: one row per source of the random subset, sorted by source_id: source_id, ra and dec
    (degrees, ICRS, epoch 2016.0), parallax and parallax_error (mas), phot_g_mean_mag, phot_bp_mean_mag,
    phot_rp_mean_mag and bp_rp (mag), ruwe (the renormalised unit weight error of the astrometric fit, near 1 for a
    good single-star fit). A field is empty where DR3 has no value.
  extract/hess-100pc.csv: bp_rp_lo (the lower edge of a colour bin 0.025 mag wide), mg_lo (the lower edge of an
    absolute-magnitude bin 0.05 mag wide), n (the number of sources in the cell). Only cells with n > 0.
  extract/counts-100pc.csv: lq_lo and lq_hi (the edges of the bin in log10(parallax_over_error)), n_all (all sources
    with parallax > 10 mas), n_colour (those of them with a BP - RP colour).

Use:
    python3 -I fetch.py DIR

DIR is a new, empty directory for the downloaded files, which are not in the repository. The program writes the
extracts and compares their SHA-256 with SHA256SUMS (or writes SHA256SUMS if it is missing).

Checks: 574 531 sources with parallax > 10 mas; the subset holds between 1.8 and 2.6 percent of them; every
parallax of the subset is above 10 mas; the Hess diagram sums to fewer than the sources with parallax_over_error
> 10 and a colour, and to more than half of them.
"""

import csv
import hashlib
import os
import sys
import time
import urllib.parse
import urllib.request

TAP = "https://gea.esac.esa.int/tap-server/tap/async"
HERE = os.path.dirname(os.path.abspath(__file__))
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}
LIMIT = 40000000
TOTAL = 574531

SAMPLE = ("SELECT source_id, ra, dec, parallax, parallax_error, phot_g_mean_mag, phot_bp_mean_mag, phot_rp_mean_mag, "
          "bp_rp, ruwe FROM gaiadr3.gaia_source WHERE parallax > 10 AND random_index < " + str(LIMIT))
HESS = ("SELECT FLOOR(bp_rp * 40) AS ci, FLOOR((phot_g_mean_mag + 5 * LOG10(parallax) - 10) * 20) AS mi, "
        "COUNT(*) AS n FROM gaiadr3.gaia_source WHERE parallax > 10 AND parallax_over_error > 10 "
        "AND bp_rp IS NOT NULL AND phot_g_mean_flux_over_error > 50 AND phot_rp_mean_flux_over_error > 20 "
        "AND phot_bp_mean_flux_over_error > 20 AND phot_bp_rp_excess_factor < 1.3 + 0.06 * POWER(bp_rp, 2) "
        "AND phot_bp_rp_excess_factor > 1.0 + 0.015 * POWER(bp_rp, 2) AND visibility_periods_used > 8 "
        "AND astrometric_chi2_al / (astrometric_n_good_obs_al - 5) "
        "< 1.44 * GREATEST(1, EXP(-0.4 * (phot_g_mean_mag - 19.5))) GROUP BY ci, mi")
COUNT = ("SELECT FLOOR(LOG10(parallax_over_error) * 2) AS lq, COUNT(*) AS n FROM gaiadr3.gaia_source "
         "WHERE parallax > 10{extra} GROUP BY lq")


def get(url: str) -> bytes:
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=300) as r:
        return r.read()


def adql(query: str, path: str) -> list[dict]:
    """Run one query as an asynchronous job of the Gaia archive, keep the CSV result in path, and return its rows."""
    if not os.path.exists(path):
        body = urllib.parse.urlencode({"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "PHASE": "RUN",
                                       "QUERY": query}).encode()
        with urllib.request.urlopen(urllib.request.Request(TAP, data=body, headers=UA), timeout=300) as r:
            job = r.geturl()
        for _ in range(600):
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


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit("use: python3 -I fetch.py DIR")
    d = sys.argv[1]
    os.makedirs(EXTRACT, exist_ok=True)
    tag = "Gaia DR3 (Gaia Collaboration, Vallenari and others 2023), ESA Gaia archive, by data/A1/gaia-dr3-100pc/fetch.py"
    outs = []

    c_all = {int(float(r["lq"])): int(r["n"]) for r in adql(COUNT.format(extra=""), os.path.join(d, "count-all.csv"))}
    c_col = {int(float(r["lq"])): int(r["n"])
             for r in adql(COUNT.format(extra=" AND bp_rp IS NOT NULL"), os.path.join(d, "count-colour.csv"))}
    assert sum(c_all.values()) == TOTAL, sum(c_all.values())
    outs.append(write("counts-100pc.csv", "# Sources with parallax > 10 mas in bins of log10(parallax_over_error), "
                      + tag, ["lq_lo", "lq_hi", "n_all", "n_colour"],
                      [[f"{k / 2:.1f}", f"{(k + 1) / 2:.1f}", str(c_all[k]), str(c_col.get(k, 0))]
                       for k in sorted(c_all)]))

    rows = adql(SAMPLE, os.path.join(d, "sample.csv"))
    assert 0.018 * TOTAL < len(rows) < 0.026 * TOTAL, len(rows)
    assert all(float(r["parallax"]) > 10 for r in rows)
    rows.sort(key=lambda r: int(r["source_id"]))
    cols = ["source_id", "ra", "dec", "parallax", "parallax_error", "phot_g_mean_mag", "phot_bp_mean_mag",
            "phot_rp_mean_mag", "bp_rp", "ruwe"]
    outs.append(write("sample-100pc.csv", f"# A random subset (random_index < {LIMIT}) of the sources with parallax > "
                      "10 mas, " + tag, cols,
                      [[r["source_id"], num(r["ra"], ".6f"), num(r["dec"], ".6f"), num(r["parallax"], ".4f"),
                        num(r["parallax_error"], ".4f")] + [num(r[k], ".4f") for k in cols[5:9]]
                       + [num(r["ruwe"], ".3f")] for r in rows]))

    hess = adql(HESS, os.path.join(d, "hess.csv"))
    n10 = sum(v for k, v in c_col.items() if k >= 2)
    n_hess = sum(int(r["n"]) for r in hess)
    assert n10 / 2 < n_hess < n10, (n_hess, n10)
    no_g = sum(int(r["n"]) for r in hess if r["mi"] == "")
    assert no_g < 10, no_g
    cells = sorted((int(float(r["ci"])), int(float(r["mi"])), int(r["n"])) for r in hess if r["mi"] != "")
    print(f"{n10} sources with parallax_over_error > 10 and a colour, {n_hess} of them pass the filters, "
          f"{no_g} of these with no G magnitude and left out")
    outs.append(write("hess-100pc.csv", "# Counts of the sources with parallax > 10 mas, a BP-RP colour and the "
                      "filters of Gaia Collaboration, Babusiaux and others (2018) (parallax_over_error > 10 and the "
                      "cuts on the photometry and the astrometric fit), in cells of bp_rp (0.025 mag) and M_G = G + "
                      "5 log10(parallax/mas) - 10 (0.05 mag), " + tag, ["bp_rp_lo", "mg_lo", "n"],
                      [[f"{ci / 40:.3f}", f"{mi / 20:.2f}", str(n)] for ci, mi, n in cells]))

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
