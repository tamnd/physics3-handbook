"""Fetch the open clusters of Cantat-Gaudin et al. 2020 (A&A 640, A1, "Painting a portrait of the Galactic disc
with its stellar clusters", VizieR J/A+A/640/A1, table1) for A1 Chapter 10: the place, the size, the mean Gaia DR2
parallax and the age, extinction and distance modulus that the paper infers with a neural network (the columns
"NN") from the Gaia DR2 photometry of the members.

Source, fetched on 2026-12-23: a VizieR ASU query of the needed columns of table1 (the CfA mirror first, then CDS):
    -source=J/A+A/640/A1/table1
    -out=Cluster,GLON,GLAT,r50,nbstars07,plx,e_plx,Flag,AgeNN,AVNN,DMNN,DistPc
    -out.max=unlimited
The column notes of VizieR: r50 is the radius that holds half the members (deg); nbstars07 the number of members of
probability above 0.7; plx and e_plx the mean and the standard deviation of the parallaxes of the members (mas, Gaia
DR2); AgeNN the age (log t, t in years); AVNN the extinction A_V (mag); DMNN the distance modulus (mag); DistPc "Distance
in parsecs (converted distance modulus)", that is 10^(DMNN / 5 + 1), so DistPc is not 1/plx. AgeNN, AVNN, DMNN and DistPc
are blank for some clusters (the reason is in Flag).

What the script writes:
- extract/open-clusters.csv, the clusters with all of l, b, r50, plx, AgeNN, AVNN, DMNN and DistPc, in the order of
  VizieR (by name). Columns: name, l_deg, b_deg, r50_deg, n_members, plx_mas, sd_plx_mas, log_age_yr, av_mag, dm_mag,
  dist_pc (DistPc of VizieR), inv_plx_pc (1000 / plx, no zero-point correction, blank where plx <= 0), and
  d_noext_pc = 10^((DMNN + AVNN) / 5 + 1), the distance that the apparent distance modulus m - M = DMNN + AVNN gives
  when the extinction is left out (as Trumpler did before he found the extinction), rounded to 1 pc.
- extract/summary.csv: the number of rows of table1 and of complete rows, and, for the clusters with dist_pc < 3000
  and |b| < 5 deg, their number and the median of av_mag / (dist_pc / 1000), A_V per kpc, and of
  (d_noext_pc / dist_pc).

Run: python fetch.py. The cache is $XDG_CACHE_HOME/physics3/open-clusters.
"""
import csv
import hashlib
import os
import socket
import statistics
import sys
import time
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "open-clusters")
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}
VIZIER = ["https://vizier.cfa.harvard.edu/viz-bin/asu-tsv", "https://vizier.cds.unistra.fr/viz-bin/asu-tsv"]
COLS = ["Cluster", "GLON", "GLAT", "r50", "nbstars07", "plx", "e_plx", "Flag", "AgeNN", "AVNN", "DMNN", "DistPc"]
QUERY = "-source=J/A%2BA/640/A1/table1&-out=" + ",".join(COLS) + "&-out.max=unlimited"
NEED = ["GLON", "GLAT", "r50", "plx", "AgeNN", "AVNN", "DMNN", "DistPc"]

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


def parse(raw: str) -> list[dict]:
    rows, seen = [], False
    for line in raw.splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        p = [v.strip() for v in line.split("\t")]
        if p == COLS:
            seen = True
            continue
        if seen and len(p) == len(COLS) and not p[0].startswith("-") and p[1] not in ("deg", ""):
            rows.append(dict(zip(COLS, p)))
    return rows


def main() -> None:
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(EXTRACT, exist_ok=True)
    raw = get([b + "?" + QUERY for b in VIZIER], "table1.tsv",
              check=lambda d: b"\nCluster\tGLON" in d).decode("utf-8", "replace")
    rows = parse(raw)
    print(f"table1: {len(rows)} rows")
    out = []
    for r in rows:
        if not all(r[c] for c in NEED):
            continue
        plx, av, dm = float(r["plx"]), float(r["AVNN"]), float(r["DMNN"])
        out.append(dict(name=r["Cluster"], l_deg=r["GLON"], b_deg=r["GLAT"], r50_deg=r["r50"],
                        n_members=r["nbstars07"], plx_mas=r["plx"], sd_plx_mas=r["e_plx"], log_age_yr=r["AgeNN"],
                        av_mag=r["AVNN"], dm_mag=r["DMNN"], dist_pc=r["DistPc"],
                        inv_plx_pc=f"{1000 / plx:.0f}" if plx > 0 else "",
                        d_noext_pc=f"{10 ** ((dm + av) / 5 + 1):.0f}"))
    print(f"complete rows: {len(out)}")
    near = [o for o in out if float(o["dist_pc"]) < 3000 and abs(float(o["b_deg"])) < 5]
    per_kpc = statistics.median(float(o["av_mag"]) / (float(o["dist_pc"]) / 1000) for o in near)
    ratio = statistics.median(float(o["d_noext_pc"]) / float(o["dist_pc"]) for o in near)
    print(f"dist_pc < 3000 and |b| < 5: {len(near)} clusters, median A_V per kpc {per_kpc:.3f} mag, "
          f"median d_noext / dist {ratio:.3f}")
    # check DistPc = 10^(DMNN / 5 + 1)
    worst = max(abs(float(o["dist_pc"]) - 10 ** (float(o["dm_mag"]) / 5 + 1)) / float(o["dist_pc"]) for o in out)
    print(f"largest relative difference of DistPc from 10^(DMNN/5+1): {worst:.4f}")
    with open(os.path.join(EXTRACT, "open-clusters.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(out[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(out)
    summary = [("rows_table1", len(rows), "rows of J/A+A/640/A1/table1"),
               ("rows_complete", len(out), "rows with l, b, r50, plx, AgeNN, AVNN, DMNN and DistPc"),
               ("n_near_plane", len(near), "complete rows with dist_pc < 3000 and |b| < 5 deg"),
               ("median_av_per_kpc", f"{per_kpc:.3f}", "median of av_mag / (dist_pc / 1000) of those, mag per kpc"),
               ("median_dnoext_over_dist", f"{ratio:.3f}", "median of d_noext_pc / dist_pc of those")]
    with open(os.path.join(EXTRACT, "summary.csv"), "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["quantity", "value", "meaning"])
        w.writerows(summary)
    names = ["open-clusters.csv", "summary.csv"]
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
