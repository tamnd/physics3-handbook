"""Fetch the light curves of type Ia supernovae of the Carnegie Supernova Project for A1 Chapter 11.

Source, fetched on 2026-12-23: K. Krisciunas et al., "The Carnegie Supernova Project. I. Third photometry data
release of low-redshift type Ia supernovae and other white dwarf explosions", The Astronomical Journal 154, 211
(2017), in VizieR as J/AJ/154/211, from the mirror https://vizier.cfa.harvard.edu/viz-bin/asu-tsv. Two tables:

- catalog: the 134 supernovae, with the heliocentric redshift z of the host, the spectral subtype, the date of the
  maximum in B, T(Bmax), and the two measures of the width of the light curve, Dm15(B) (the fall in B magnitude in
  the 15 days after the maximum) and sBV (the colour stretch).
- OptPhot: the magnitudes in B and V of every night.

The choice of supernovae, fixed before any fit of their brightness:
1. subtype "normal", with T(Bmax), Dm15(B) and sBV all given, and z >= 0.015, so that a peculiar velocity of
   300 km/s changes the distance from z by at most 7 percent;
2. at least four points in B within 5 days of T(Bmax), one point more than 1 day before it, and one between 10
   and 25 days after it;
3. the magnitude at maximum from a parabola through the points within 5 days of T(Bmax), and the colour B - V at
   maximum from a straight line through B - V there; keep B - V < 0.1, so that the light is little dimmed by dust.

The extract keeps the chosen supernovae (snia.csv) and their B and V magnitudes from 15 days before to 60 days
after the maximum (snia-bv.csv).

Run: python fetch.py  (standard library only; the cache is $XDG_CACHE_HOME/physics3/csp-snia)
"""
import csv
import hashlib
import http.client
import os
import socket
import sys
import time
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "csp-snia")
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}
VIZIER = "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv"
Q_CAT = ("-source=J/AJ/154/211/catalog&-out=SN,Host,Morph,z,Subtype1,T(Bmax),e_T(Bmax),Dm15(B),e_Dm15(B),sBV,e_sBV"
         "&-out.max=500")
Q_PHOT = "-source=J/AJ/154/211/OptPhot&-out=Camera,SN,JD,Bmag,e_Bmag,Vmag,e_Vmag&-out.max=50000"
Z_MIN, NEAR, BV_MAX = 0.015, 5.0, 0.1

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
    lines = [ln for ln in open(path, encoding="utf-8").read().splitlines() if ln.strip() and not ln.startswith("#")]
    head = [h.strip() for h in lines[0].split("\t")]
    return [dict(zip(head, [x.strip() for x in ln.split("\t")])) for ln in lines[3:]]


def polyfit(x: list[float], y: list[float], deg: int) -> list[float]:
    """Least-squares polynomial coefficients c[0] + c[1] x + ... by the normal equations (small degree only)."""
    n = deg + 1
    a = [[sum(xi ** (i + j) for xi in x) for j in range(n)] + [sum(yi * xi ** i for xi, yi in zip(x, y))]
         for i in range(n)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(a[k][i]))
        a[i], a[p] = a[p], a[i]
        for k in range(n):
            if k != i:
                f = a[k][i] / a[i][i]
                a[k] = [u - f * v for u, v in zip(a[k], a[i])]
    return [a[i][n] / a[i][i] for i in range(n)]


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
    cat = vizier(Q_CAT, "catalog.tsv")
    phot = vizier(Q_PHOT, "optphot.tsv")
    if len(cat) != 134:
        sys.exit(f"the catalogue has {len(cat)} supernovae, not 134")
    chosen, curves = [], []
    for r in cat:
        if r["Subtype1"] != "normal" or not (r["T(Bmax)"] and r["Dm15(B)"] and r["sBV"]) or float(r["z"]) < Z_MIN:
            continue
        t0 = float(r["T(Bmax)"])
        pts = [(float(p["JD"]) - 2400000.5 - t0, p) for p in phot if p["SN"] == r["SN"] and p["Bmag"]]
        pts = [(t, p) for t, p in pts if -15 < t < 60]
        near = [(t, p) for t, p in pts if abs(t) <= NEAR]
        if len(near) < 4 or not any(t < -1 for t, _ in pts) or not any(10 < t < 25 for t, _ in pts):
            continue
        bmax = polyfit([t for t, _ in near], [float(p["Bmag"]) for _, p in near], 2)[0]
        nv = [(t, float(p["Bmag"]) - float(p["Vmag"])) for t, p in near if p["Vmag"]]
        if len(nv) < 3:
            continue
        bv = polyfit([t for t, _ in nv], [c for _, c in nv], 1)[0]
        if bv >= BV_MAX:
            continue
        chosen.append([r["SN"], r["Host"], r["Morph"], r["z"], r["T(Bmax)"], r["Dm15(B)"], r["e_Dm15(B)"], r["sBV"],
                       r["e_sBV"], f"{bmax:.3f}", f"{bv:.3f}", len(pts)])
        for t, p in sorted(pts, key=lambda u: u[0]):
            curves.append([r["SN"], p["Camera"], p["JD"], f"{t:.2f}", p["Bmag"], p["e_Bmag"], p["Vmag"], p["e_Vmag"]])
    chosen.sort(key=lambda x: float(x[5]))
    for c in chosen:
        print(f"SN {c[0]}: z = {c[3]}, Dm15(B) = {c[5]}, sBV = {c[7]}, B at maximum {c[9]}, B - V {c[10]}, {c[11]} points")
    sums = write("snia.csv", "# Carnegie Supernova Project DR3 (Krisciunas et al. 2017): the normal type Ia supernovae "
                 "chosen by the rule of fetch.py; z heliocentric; T(Bmax) in MJD; bmax and bv_max fitted here",
                 ["sn", "host", "morph", "z", "t_bmax_mjd", "dm15_b", "e_dm15_b", "s_bv", "e_s_bv", "bmax", "bv_max",
                  "n_points"], chosen)
    sums += write("snia-bv.csv", "# Carnegie Supernova Project DR3 (Krisciunas et al. 2017): B and V magnitudes in the "
                  "natural system of the camera, from 15 days before to 60 days after T(Bmax); t in observed days",
                  ["sn", "camera", "jd", "t_days", "b", "e_b", "v", "e_v"], curves)
    print(f"{len(chosen)} supernovae, {len(curves)} nights")
    path = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(path):
        if open(path).read() != sums:
            sys.exit("the extract differs from SHA256SUMS")
        print("SHA256SUMS checked")
    else:
        with open(path, "w") as fh:
            fh.write(sums)


if __name__ == "__main__":
    main()
