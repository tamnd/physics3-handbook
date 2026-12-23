"""Fetch modern distances from Cosmicflows-4 for the Hubble law of A1 Chapter 11.

Source, fetched on 2026-12-23: Cosmicflows-4 (Tully et al. 2023, ApJ 944, 94), table 2 in VizieR
(J/ApJ/944/94/table2), from the mirror https://vizier.cfa.harvard.edu/viz-bin/asu-tsv. Three queries:

1. All the galaxies with a distance modulus from a type Ia supernova (DMsnIa > 0) and Vcmb <= 40000 km/s, on the
   whole sky. The extract cf4-snia.csv keeps those with d = 10^(DMsnIa/5 - 5) Mpc <= 400.
2. For each of the 24 objects of Hubble's Table 1 of 1929 (data set hubble1929), the galaxy of table 2 nearest to
   the position that VizieR finds for its name (radius 5 arcmin; 5 deg for the Magellanic Clouds). The extract
   hubble1929-cf4.csv keeps its PGC number, its distance modulus from all methods (DM, e_DM), and the methods
   that have a value. A few large galaxies, M81 (NGC 3031) among them, are not in table 2; for them the script
   takes the PGC number of the galaxy from HyperLEDA in VizieR (VII/237, within 2 arcmin of the position of its
   name), then the group of table "groups" (J/ApJ/944/94/groups) whose main galaxy (1PGC) it is, and the distance
   modulus of that group, DMzp. It also keeps the J2000 position of the name of each object, as VizieR gives it in
   the header of the answer ("#INFO -c="): the position that the CDS name resolver Sesame finds for the name.
3. The distance moduli of every galaxy of table 2 from each of its eight methods. The extract cf4-methods.csv keeps,
   for each method, the number of galaxies and the spread of their distances (least, 5th percentile, median,
   95th percentile, largest), the range over which the method works.

Run: python fetch.py  (standard library only; the cache is $XDG_CACHE_HOME/physics3/cf4-hubble)
"""
import csv
import http.client
import hashlib
import math
import os
import re
import socket
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "cf4-hubble")
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}
VIZIER = "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv"
METHODS = ["snIa", "tf", "fp", "sbf", "snII", "trgb", "ceph", "mas"]
OUT = "PGC,Vcmb,DM,e_DM," + ",".join(f"DM{m},e_DM{m}" for m in METHODS) + ",RAJ2000,DEJ2000"
Q_SN = f"-source=J/ApJ/944/94/table2&-out={OUT}&-out.max=50000&Vcmb=..40000&DMsnIa=>0"
Q_ALL = "-source=J/ApJ/944/94/table2&-out=PGC," + ",".join(f"DM{m}" for m in METHODS) + "&-out.max=60000"
Q_ONE = "-source=J/ApJ/944/94/table2&-out={out}&-c={c}&-c.r{u}={r}&-sort=_r&-out.add=_r"
Q_LEDA = "-source=VII/237/pgc&-out=PGC&-c={c}&-c.rm=2&-sort=_r&-out.add=_r"
Q_GROUP = "-source=J/ApJ/944/94/groups&-out=1PGC,Ngal,DMzp,e_DMzp&1PGC={pgc}"
HUBBLE = ["SMC", "LMC", "NGC 6822", "NGC 598", "NGC 221", "NGC 224", "NGC 5457", "NGC 4736", "NGC 5194", "NGC 4449",
          "NGC 4214", "NGC 3031", "NGC 3627", "NGC 4826", "NGC 5236", "NGC 1068", "NGC 5055", "NGC 7331", "NGC 4258",
          "NGC 4151", "NGC 4382", "NGC 4472", "NGC 4486", "NGC 4649"]

# Where IPv6 does not work, urllib waits for its time-out before it tries IPv4. So try IPv4 first.
_getaddrinfo = socket.getaddrinfo
socket.getaddrinfo = lambda *a, **k: sorted(_getaddrinfo(*a, **k), key=lambda x: x[0] != socket.AF_INET)


def download(url: str) -> bytes:
    for attempt in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=300) as r:
                return r.read()
        except (urllib.error.HTTPError, OSError, http.client.HTTPException):
            if attempt == 4:
                raise
        time.sleep(10 * (attempt + 1))
    raise OSError(url)


def vizier(query: str, name: str) -> list[dict]:
    path = os.path.join(RAW, name)
    if not os.path.exists(path):
        data = download(VIZIER + "?" + query)
        if not data.startswith(b"#"):
            raise SystemExit(f"VizieR gave no table for {name}; run again later")
        with open(path, "wb") as f:
            f.write(data)
    lines = [ln for ln in open(path, encoding="utf-8").read().splitlines() if ln and not ln.startswith("#")]
    if not lines:
        return []
    head = [h.strip() for h in lines[0].split("\t")]
    return [dict(zip(head, [x.strip() for x in ln.split("\t")])) for ln in lines[3:]]


def position(name: str) -> tuple[float, float]:
    """The J2000 position (ra, dec) in degrees at which VizieR put the cone of a cached query: the position of the
    name as the CDS name resolver Sesame gives it, written in the answer as "#INFO -c=RRR.rrrrrr+DD.dddddd"."""
    for ln in open(os.path.join(RAW, name), encoding="utf-8"):
        m = re.match(r"#INFO\t-c=(\d+\.\d+)([+-]\d+\.\d+)", ln)
        if m:
            return float(m.group(1)), float(m.group(2))
    raise SystemExit(f"no position in {name}")


def write(name: str, head: str, cols: list[str], rows: list[list]) -> str:
    with open(os.path.join(EXTRACT, name), "w", newline="") as fh:
        fh.write(head + "\n")
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(cols)
        w.writerows(rows)
    return f"{hashlib.sha256(open(os.path.join(EXTRACT, name), 'rb').read()).hexdigest()}  extract/{name}\n"


def main() -> None:
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(EXTRACT, exist_ok=True)
    rows = []
    for r in vizier(Q_SN, "cf4-snia.tsv"):
        dm, e = float(r["DMsnIa"]), float(r["e_DMsnIa"])
        d = 10 ** (dm / 5 - 5)
        if d <= 400:
            rows.append([int(r["PGC"]), int(r["Vcmb"]), f"{dm:.3f}", f"{e:.2f}", f"{d:.1f}",
                         f"{d * math.log(10) / 5 * e:.1f}"])
    rows.sort(key=lambda x: float(x[4]))
    if len(rows) < 500:
        sys.exit(f"only {len(rows)} supernova galaxies")
    sums = write("cf4-snia.csv", "# Cosmicflows-4 (Tully et al. 2023), galaxies with a SN Ia distance, d <= 400 Mpc; "
                 "Vcmb in km/s (CMB frame); d and e_d in Mpc", ["pgc", "vcmb", "dm_snia", "e_dm_snia", "d_mpc",
                                                              "e_d_mpc"], rows)
    print(f"cf4-snia.csv: {len(rows)} galaxies, d {rows[0][4]} to {rows[-1][4]} Mpc")
    hub = []
    for name in HUBBLE:
        big = name in ("SMC", "LMC")
        q = Q_ONE.format(out=OUT, c=urllib.parse.quote(name), u="d" if big else "m", r=5)
        found = vizier(q, "one-" + name.replace(" ", "") + ".tsv")
        ra, dec = position("one-" + name.replace(" ", "") + ".tsv")
        if found:
            r = found[0]
            meth = " ".join(m for m in METHODS if r.get(f"DM{m}"))
            dm, e = float(r["DM"]), float(r["e_DM"])
        else:    # not in table 2: the group of which it is the main galaxy
            leda = vizier(Q_LEDA.format(c=urllib.parse.quote(name)), "leda-" + name.replace(" ", "") + ".tsv")
            found = vizier(Q_GROUP.format(pgc=int(leda[0]["PGC"])), "group-" + name.replace(" ", "") + ".tsv")
            found[0]["_r"] = leda[0]["_r"]
            if not found:
                sys.exit(f"{name}: no galaxy or group of Cosmicflows-4 near it")
            r = found[0]
            r["PGC"] = r["1PGC"]
            meth = f"group of {r['Ngal']}" if int(r["Ngal"]) > 0 else "group"
            dm, e = float(r["DMzp"]), float(r["e_DMzp"])
        d = 10 ** (dm / 5 - 5)
        hub.append([name, int(r["PGC"]), f"{float(r['_r']):.2f}", f"{dm:.3f}", f"{e:.3f}", f"{d:.3f}",
                    f"{d * math.log(10) / 5 * e:.3f}", meth, f"{ra:.5f}", f"{dec:.5f}"])
        print(f"{name}: PGC {r['PGC']} at {r['_r']}, DM {dm} +- {e} ({meth}), d = {d:.3f} Mpc")
    sums += write("hubble1929-cf4.csv", "# The 24 objects of Hubble (1929) in Cosmicflows-4 (Tully et al. 2023): distance "
                  "modulus from all methods; sep in arcmin (deg for SMC and LMC); d in Mpc; ra, dec (J2000, deg) of the name "
                  "from the CDS resolver Sesame", ["object", "pgc", "sep", "dm", "e_dm", "d_mpc", "e_d_mpc", "methods",
                                                   "ra_deg", "dec_deg"], hub)
    # The range of each method: the distances of all the galaxies of table 2 that have a modulus from it.
    every = vizier(Q_ALL, "cf4-all.tsv")
    if len(every) < 50000:
        sys.exit(f"only {len(every)} galaxies in table 2")
    meth = []
    for m in METHODS:
        d = sorted(10 ** (float(r[f"DM{m}"]) / 5 - 5) for r in every if r.get(f"DM{m}"))
        q = lambda f: d[min(len(d) - 1, int(f * len(d)))]
        meth.append([m, len(d), f"{d[0]:.2f}", f"{q(0.05):.2f}", f"{q(0.5):.2f}", f"{q(0.95):.2f}", f"{d[-1]:.2f}"])
        print(f"{m}: {len(d)} galaxies, d from {d[0]:.2f} to {d[-1]:.2f} Mpc, 90 percent between {q(0.05):.2f} and "
              f"{q(0.95):.2f}")
    sums += write("cf4-methods.csv", f"# The distances of the {len(every)} galaxies of table 2 of Cosmicflows-4 (Tully "
                  "et al. 2023) by method: number of galaxies with a modulus from the method, and the least, 5th "
                  "percentile, median, 95th percentile and largest distance in Mpc",
                  ["method", "n", "d_min", "d_p05", "d_med", "d_p95", "d_max"], meth)
    path = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(path):
        old = open(path).read()
        print("the extracts are as before" if old == sums else f"a checksum changed:\nnow\n{sums}before\n{old}")
    else:
        with open(path, "w") as fh:
            fh.write(sums)


if __name__ == "__main__":
    main()
