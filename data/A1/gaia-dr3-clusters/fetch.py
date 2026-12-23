"""Fetch the Gaia DR3 photometry and parallaxes of the members of three open clusters, the Pleiades, the Hyades and
M67, for the cluster diagrams of A1 chapter 8.

Sources: (1) the members in Tables A.1a (the Pleiades and the Hyades) and A.1b (NGC 2682, which is M67) of Gaia
Collaboration, Babusiaux and others (2018), A&A 616, A10, read from VizieR (catalogue J/A+A/616/A10, tables tablea1a
and tablea1b) at the mirror of the CfA, or at the CDS when the mirror does not answer; the tables give Gaia DR2 source
identifiers. (2) The Gaia archive of ESA (https://gea.esac.esa.int/tap-server/tap), Gaia DR3, by ADQL queries.
Fetched on 2026-12-23.

The program finds the DR3 source of each member in the table gaiadr3.dr2_neighbourhood that the archive gives for
this purpose, and keeps the one at the smallest angular distance. It writes the DR3 values; the DR2 values of the paper
are not used. No member is dropped here: the filters of a diagram (on the parallax, the colour or the photometry) are
left to the user of the extract.

Extract:
  extract/members.csv: one row per member, the Pleiades first, then the Hyades, then M67, each in the order of the
    VizieR table: cluster (Pleiades, Hyades or M67), source_id (DR3), dr2_source_id, ra and dec (degrees, ICRS, epoch
    2016.0), parallax and parallax_error (mas), phot_g_mean_mag, bp_rp (mag, empty where DR3 has none) and ruwe.

Use:
    python3 -I fetch.py DIR

DIR is a new, empty directory for the downloaded files, which are not in the repository. The program writes the
extract and compares its SHA-256 with SHA256SUMS (or writes SHA256SUMS if it is missing).

Checks: 1326 members of the Pleiades, 515 of the Hyades and 1520 of M67, as in the tables; every member has a DR3
match within 1 arcsec; the median parallaxes lie between 7.1 and 7.6 mas (Pleiades), 20 and 23 mas (Hyades) and 1.1
and 1.2 mas (M67).
"""

import csv
import hashlib
import os
import sys
import time
import urllib.parse
import urllib.request

VIZIER = ["https://vizier.cfa.harvard.edu/viz-bin/asu-tsv", "https://vizier.cds.unistra.fr/viz-bin/asu-tsv"]
TABLE = "?-source=J/A%2bA/616/A10/{t}&Cluster={c}&-out.max=unlimited&-out=Source,Cluster"
CLUSTERS = [("Pleiades", "tablea1a", "Pleiades", 1326, (7.1, 7.6)),
            ("Hyades", "tablea1a", "Hyades", 515, (20.0, 23.0)),
            ("M67", "tablea1b", "NGC2682", 1520, (1.1, 1.2))]
TAP = "https://gea.esac.esa.int/tap-server/tap/async"
HERE = os.path.dirname(os.path.abspath(__file__))
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}
COLS = ("g.source_id, g.ra, g.dec, g.parallax, g.parallax_error, g.phot_g_mean_mag, g.bp_rp, g.ruwe")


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


def members(table: str, name: str, path: str) -> list[int]:
    if not os.path.exists(path):
        for base in VIZIER:
            try:
                raw = get(base + TABLE.format(t=table, c=name))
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
            if len(p) >= 2 and p[0].strip().isdigit() and p[1].strip() == name:
                ids.append(int(p[0]))
    return ids


def num(s: str, fmt: str) -> str:
    return "" if s in ("", None) else format(float(s), fmt)


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit("use: python3 -I fetch.py DIR")
    d = sys.argv[1]
    os.makedirs(EXTRACT, exist_ok=True)
    rows = []
    for label, table, name, count, (lo, hi) in CLUSTERS:
        ids = members(table, name, os.path.join(d, f"members-{label}.tsv"))
        assert len(ids) == count, (label, len(ids))
        q = ("SELECT n.dr2_source_id, n.angular_distance, " + COLS + " FROM gaiadr3.dr2_neighbourhood AS n "
             "JOIN gaiadr3.gaia_source AS g ON g.source_id = n.dr3_source_id WHERE n.dr2_source_id IN ("
             + ",".join(map(str, ids)) + ")")
        best: dict[int, dict] = {}
        for r in adql(q, os.path.join(d, f"dr3-{label}.csv")):
            k = int(r["dr2_source_id"])
            if k not in best or float(r["angular_distance"]) < float(best[k]["angular_distance"]):
                best[k] = r
        assert set(best) == set(ids), (label, len(set(ids) - set(best)))
        assert max(float(r["angular_distance"]) for r in best.values()) < 1000
        part = []
        for k in ids:
            r = best[k]
            part.append([label, r["source_id"], str(k), num(r["ra"], ".7f"), num(r["dec"], ".7f"),
                         num(r["parallax"], ".4f"), num(r["parallax_error"], ".4f"), num(r["phot_g_mean_mag"], ".4f"),
                         num(r["bp_rp"], ".4f"), num(r["ruwe"], ".3f")])
        plx = sorted(float(x[5]) for x in part if x[5])
        assert lo < plx[len(plx) // 2] < hi, (label, plx[len(plx) // 2])
        print(label, len(part), "median parallax", plx[len(plx) // 2])
        rows += part

    out = os.path.join(EXTRACT, "members.csv")
    with open(out, "w", newline="") as f:
        f.write("# Members of the Pleiades, the Hyades and M67 of Gaia Collaboration, Babusiaux and others (2018), with "
                "Gaia DR3 (Gaia Collaboration, Vallenari and others 2023), ESA Gaia archive, by "
                "data/A1/gaia-dr3-clusters/fetch.py\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["cluster", "source_id", "dr2_source_id", "ra", "dec", "parallax", "parallax_error",
                    "phot_g_mean_mag", "bp_rp", "ruwe"])
        w.writerows(rows)

    sums = os.path.join(HERE, "SHA256SUMS")
    with open(out, "rb") as f:
        line = f"{hashlib.sha256(f.read()).hexdigest()}  extract/{os.path.basename(out)}"
    if os.path.exists(sums):
        with open(sums) as f:
            print("as before:" if line in f.read().split("\n") else "changed:", line)
    else:
        with open(sums, "w") as f:
            f.write(line + "\n")
        print("wrote SHA256SUMS")


if __name__ == "__main__":
    main()
