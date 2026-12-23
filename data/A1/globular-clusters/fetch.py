"""Fetch the catalogue of Milky Way globular clusters of W. E. Harris (Harris 1996, AJ 112, 1487; the "2010 edition",
revision of December 2010) for A1 Chapter 10, and join its Part I (names, places, distances) and Part II
(metallicity and photometry).

Source, fetched on 2026-12-23: https://physics.mcmaster.ca/~harris/mwgc.dat (49364 bytes, SHA-256 checked), the
"Milky Way GC Catalog Data File (2010)" of https://physics.mcmaster.ca/~harris/Databases.html. It is a fixed-width text file. Part I has, per
cluster: ID, other name, RA and Dec (J2000), l and b (deg), R_Sun and R_gc (kpc, R_gc for R_0 = 8.0 kpc) and the
heliocentric X, Y, Z (kpc; X toward the Galactic centre, Y in the direction of rotation, Z toward the north Galactic
pole). Part II has [Fe/H], its weight, E(B-V), V_HB, (m-M)V, V_t and M_V,t = V_t - (m-M)V, then colours, spectral
type and ellipticity (not kept). Blank means not known.

What the script writes:
- extract/globular-clusters.csv: one row per cluster, in the order of the file. Columns: id, name, ra_j2000
  (h m s), dec_j2000 (d m s), l_deg, b_deg, r_sun_kpc, r_gc_kpc, x_kpc, y_kpc, z_kpc, fe_h, ebv, v_hb, dm_v (the
  apparent visual distance modulus (m-M)V), mv_t. Values as in the file.
- extract/summary.csv: the number of clusters, the number within 30 deg of (l, b) = (0, 0) (angular distance,
  cos d = cos b cos l), the number with |l| < 30 and |b| < 30 (a box), the mean of X and of R_Sun over all clusters.
  The rows of M3 (NGC 5272) and M13 (NGC 6205) are printed.

Run: python fetch.py. The cache is $XDG_CACHE_HOME/physics3/globular-clusters.
"""
import csv
import hashlib
import math
import os
import socket
import sys
import time
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "globular-clusters")
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}
URL = "https://physics.mcmaster.ca/~harris/mwgc.dat"
SHA = "b457a690adc422fb2e8e05a23e1de50b62d1d5ac10dce99963c956c1b17ca658"
NOTICE = ("THE DATA IN THIS CATALOG ARE SUPPLIED FREE OF CHARGE TO ALL USERS. ANY THIRD PARTY WHO SUPPLIES THIS "
          "CATALOG IN TURN TO OTHER USERS MUST REFER TO THE ORIGINAL SOURCE, WHICH IS THIS WEBSITE, AND MUST DO SO "
          "WITHOUT CHARGE OF ANY FEE.")
HEAD1 = "   ID        Name           RA   (2000)   DEC         L       B     R_Sun  R_gc    X     Y     Z"
HEAD2 = "   ID       [Fe/H] wt  E(B-V) V_HB (m-M)V V_t   M_V,t"
# Part II: fixed columns (start, end) of [Fe/H], wt, E(B-V), V_HB, (m-M)V, V_t, M_V,t
SLICES2 = [("fe_h", 12, 18), ("wt", 18, 21), ("ebv", 21, 28), ("v_hb", 28, 34), ("dm_v", 34, 40), ("v_t", 40, 46),
           ("mv_t", 46, 53)]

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


def get(url: str, name: str) -> bytes:
    path = os.path.join(RAW, name)
    if not os.path.exists(path):
        data = download(url)
        with open(path, "wb") as f:
            f.write(data)
    return open(path, "rb").read()


def block(lines: list[str], head: str) -> list[str]:
    """The data lines after the header line head, up to the next line of underscores."""
    i = next(k for k, s in enumerate(lines) if s.rstrip().startswith(head.rstrip()))
    out = []
    for s in lines[i + 1:]:
        if s.startswith("____"):
            break
        if s.strip():
            out.append(s.rstrip("\n"))
    return out


def main() -> None:
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(EXTRACT, exist_ok=True)
    data = get(URL, "mwgc.dat")
    got = hashlib.sha256(data).hexdigest()
    if got != SHA:
        sys.exit(f"mwgc.dat: SHA-256 {got}, expected {SHA}")
    print("mwgc.dat: SHA-256 checked")
    t = data.decode("latin-1")
    if NOTICE not in " ".join(t.split()):
        sys.exit("the copyright notice is not in the file")
    if "This revision:  December 2010" not in t:
        sys.exit("not the revision of December 2010")
    lines = t.splitlines()
    p1, p2 = block(lines, HEAD1), block(lines, HEAD2)
    rows, ids = [], []
    for s in p1:
        cid, name, rest = s[:12].strip(), s[12:25].strip(), s[25:].split()
        if len(rest) != 13:
            sys.exit(f"Part I: cannot read {s!r}")
        ids.append(cid)
        rows.append(dict(id=cid, name=name, ra_j2000=" ".join(rest[0:3]), dec_j2000=" ".join(rest[3:6]),
                         l_deg=rest[6], b_deg=rest[7], r_sun_kpc=rest[8], r_gc_kpc=rest[9], x_kpc=rest[10],
                         y_kpc=rest[11], z_kpc=rest[12]))
    part2 = {}
    for s in p2:
        s = s.ljust(53)
        vals = {k: s[a:b].strip() for k, a, b in SLICES2}
        if " ".join(v for v in vals.values() if v) != " ".join(s[12:53].split()):
            sys.exit(f"Part II: a value is across a column edge in {s!r}")
        for k, v in vals.items():
            if v:
                float(v)
        part2[s[:12].strip()] = vals
    if sorted(part2) != sorted(ids):
        sys.exit("Part I and Part II do not list the same clusters")
    for r in rows:
        v = part2[r["id"]]
        r.update(fe_h=v["fe_h"], ebv=v["ebv"], v_hb=v["v_hb"], dm_v=v["dm_v"], mv_t=v["mv_t"])
    with open(os.path.join(EXTRACT, "globular-clusters.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

    def ang(r: dict) -> float:
        l, b = math.radians(float(r["l_deg"])), math.radians(float(r["b_deg"]))
        return math.degrees(math.acos(max(-1.0, min(1.0, math.cos(b) * math.cos(l)))))

    lp = [((float(r["l_deg"]) + 180) % 360) - 180 for r in rows]
    n30 = sum(ang(r) < 30 for r in rows)
    box = sum(abs(x) < 30 and abs(float(r["b_deg"])) < 30 for x, r in zip(lp, rows))
    mean_x = sum(float(r["x_kpc"]) for r in rows) / len(rows)
    mean_r = sum(float(r["r_sun_kpc"]) for r in rows) / len(rows)
    n_l = sum(abs(x) < 90 for x in lp)
    print(f"{len(rows)} clusters; {n30} within 30 deg of (0, 0), {box} in |l|, |b| < 30; {n_l} with |l| < 90; "
          f"mean X {mean_x:.3f} kpc, mean R_Sun {mean_r:.3f} kpc")
    for r in rows:
        if r["id"] in ("NGC 5272", "NGC 6205"):
            print(r)
    summary = [("n_clusters", len(rows), "clusters in the catalogue"),
               ("n_within_30deg", n30, "angular distance from (l, b) = (0, 0) below 30 deg"),
               ("n_box_30deg", box, "|l| < 30 deg and |b| < 30 deg"),
               ("n_inner_half", n_l, "|l| < 90 deg, the half of the sky toward the Galactic centre"),
               ("mean_x_kpc", f"{mean_x:.3f}", "mean of X over all clusters (X toward the Galactic centre)"),
               ("mean_r_sun_kpc", f"{mean_r:.3f}", "mean of R_Sun over all clusters"),
               ("r0_kpc", "8.0", "the R_0 that the catalogue assumes for R_gc")]
    with open(os.path.join(EXTRACT, "summary.csv"), "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["quantity", "value", "meaning"])
        w.writerows(summary)
    names = ["globular-clusters.csv", "summary.csv"]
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
