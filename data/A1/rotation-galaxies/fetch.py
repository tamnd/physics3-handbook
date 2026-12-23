"""Fetch the rotation curves and mass models of seven disk galaxies from SPARC for A1 Chapter 10:
NGC 3198, NGC 2403, NGC 6503, NGC 2841, NGC 7331, UGC 2885 and DDO 154.

SPARC (Spitzer Photometry and Accurate Rotation Curves) is the sample of 175 disk galaxies of Lelli, McGaugh and
Schombert 2016 (AJ 152, 157). For each galaxy it gives the observed rotation curve, from HI and Halpha data of the
papers listed in its Table 1, and the circular velocities that the gas, the stellar disk and the bulge would give
alone, from 21 cm maps and Spitzer 3.6 micrometre photometry.

Sources, fetched on 2026-12-23 from the SPARC page https://astroweb.case.edu/SPARC/ (last updated 29 May 2020):
- MassModels_Lelli2016c.mrt, the Newtonian mass models of all 175 galaxies (Table 2 of the paper; the same numbers as
  the files of Rotmod_LTG.zip), SHA-256 checked.
- SPARC_Lelli2016c.mrt, the galaxy sample (Table 1 of the paper): Hubble type, distance and its method,
  inclination, luminosity at 3.6 micrometres, disk scale length, HI mass and radius, the flat velocity, and the
  references of the rotation curves; SHA-256 checked.

The checks (the script stops if one fails):
- each galaxy has the number of points expected, and the distance in the mass models agrees with Table 1;
- the outer half of each rotation curve is flat: every point beyond half the last radius lies within 15 percent of
  Vflat of Table 1.

What the script writes:
- extract/rotation-curves.csv: galaxy, R_kpc, V_obs, err_V, V_gas, V_disk, V_bul (km/s, as in SPARC). V_disk and
  V_bul are for a mass-to-light ratio of 1 solar unit at 3.6 micrometres; V_gas includes the factor 1.33 for helium
  and is negative where the gas pulls outward.
- extract/galaxies.csv: galaxy (the name in the book), sparc_id, hubble_type, D_Mpc, e_D_Mpc, D_method, inc_deg, e_inc_deg, L36_1e9Lsun,
  Rdisk_kpc, MHI_1e9Msun, RHI_kpc, Vflat, e_Vflat, quality, refs, n_points, R_last_kpc.
- extract/baryons-last-point.csv: galaxy, R_kpc, V_obs, V_bar, ratio; V_bar at the last measured radius for the
  mass-to-light ratios 0.5 (disk) and 0.7 (bulge) that Lelli et al. adopt at 3.6 micrometres:
  V_bar^2 = V_gas|V_gas| + 0.5 V_disk|V_disk| + 0.7 V_bul|V_bul|.

Run: python fetch.py. The cache is $XDG_CACHE_HOME/physics3/rotation-galaxies.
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
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "rotation-galaxies")
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}
BASE = "https://astroweb.case.edu/SPARC/"
FILES = {"MassModels_Lelli2016c.mrt": "9108994b12cc401b94a1768beca61c53ec354779385c9c9cc571049f3043244c",
         "SPARC_Lelli2016c.mrt": "5aa0501f6b0d881fa579030e315e7b5b6ef561a5bd3a07472f9929c7e5728243"}
# SPARC identifier, the name in the book, and the number of points of the rotation curve
GALAXIES = [("NGC3198", "NGC 3198", 43), ("NGC2403", "NGC 2403", 73), ("NGC6503", "NGC 6503", 31),
            ("NGC2841", "NGC 2841", 50), ("NGC7331", "NGC 7331", 36), ("UGC02885", "UGC 2885", 19),
            ("DDO154", "DDO 154", 12)]
# the columns of Table 1, from its byte-by-byte description. The rows are read by splitting at white space (each has
# all 19 fields, and no field holds a space): the bytes of the rows are one place to the right of the description.
T1 = ["Galaxy", "T", "D", "e_D", "f_D", "Inc", "e_Inc", "L", "e_L", "Reff", "SBeff", "Rdisk", "SBdisk", "MHI",
      "RHI", "Vflat", "e_Vflat", "Q", "Ref"]
HUBBLE = "S0 Sa Sab Sb Sbc Sc Scd Sd Sdm Sm Im BCD".split()
METHOD = {"1": "Hubble flow", "2": "tip of the red giant branch", "3": "Cepheids", "4": "Ursa Major cluster",
          "5": "supernovae"}
UPS_DISK, UPS_BUL = 0.5, 0.7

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


def get(name: str) -> str:
    path = os.path.join(RAW, name)
    if not os.path.exists(path):
        data = download(BASE + name)
        with open(path, "wb") as f:
            f.write(data)
    data = open(path, "rb").read()
    got = hashlib.sha256(data).hexdigest()
    if got != FILES[name]:
        sys.exit(f"{name}: SHA-256 {got}, expected {FILES[name]}")
    print(f"{name}: SHA-256 checked")
    return data.decode("ascii")


def write(name: str, header: list[str], rows: list[list]) -> None:
    with open(os.path.join(EXTRACT, name), "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def signed_square(v: float) -> float:
    return v * abs(v)


def main() -> None:
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(EXTRACT, exist_ok=True)
    models, sample = get("MassModels_Lelli2016c.mrt"), get("SPARC_Lelli2016c.mrt")

    t1 = {}
    for line in sample.splitlines():
        p = line.split()
        if len(p) != len(T1) or not p[1].isdigit():
            continue
        row = dict(zip(T1, p, strict=True))
        t1[row["Galaxy"]] = row
    print(f"Table 1: {len(t1)} galaxies")
    if len(t1) != 175:
        sys.exit("Table 1 should hold 175 galaxies")

    points = {g: [] for g, _, _ in GALAXIES}
    for line in models.splitlines():
        p = line.split()
        if len(p) == 10 and p[0] in points:
            points[p[0]].append(p)

    curves, galaxies, last = [], [], []
    for g, name, n in GALAXIES:
        pts, info = points[g], t1[g]
        if len(pts) != n:
            sys.exit(f"{g}: {len(pts)} points, expected {n}")
        if {float(p[1]) for p in pts} != {float(info["D"])}:
            sys.exit(f"{g}: the distance of the mass models {sorted({p[1] for p in pts})} is not {info['D']}")
        r = [float(p[2]) for p in pts]
        if r != sorted(r):
            sys.exit(f"{g}: the radii are not in order")
        vflat = float(info["Vflat"])
        outer = [float(p[3]) for p in pts if float(p[2]) >= r[-1] / 2]
        if any(abs(v / vflat - 1) > 0.15 for v in outer):
            sys.exit(f"{g}: the outer curve {outer} is not within 15 percent of Vflat = {vflat}")
        for p in pts:
            curves.append([name] + p[2:8])
        vg, vd, vb = (float(x) for x in pts[-1][5:8])
        vbar = math.sqrt(max(0.0, signed_square(vg) + UPS_DISK * signed_square(vd) + UPS_BUL * signed_square(vb)))
        vobs = float(pts[-1][3])
        last.append([name, pts[-1][2], pts[-1][3], f"{vbar:.1f}", f"{vbar / vobs:.2f}"])
        galaxies.append([name, g, HUBBLE[int(info["T"])], info["D"], info["e_D"], METHOD[info["f_D"]], info["Inc"],
                         info["e_Inc"], info["L"], info["Rdisk"], info["MHI"], info["RHI"], info["Vflat"],
                         info["e_Vflat"], info["Q"], info["Ref"], str(n), pts[-1][2]])
        print(f"{name}: {n} points, R = {pts[0][2]} to {pts[-1][2]} kpc, D = {info['D']} Mpc "
              f"({METHOD[info['f_D']]}), Vflat = {vflat}, at the last point V_obs = {vobs}, V_bar = {vbar:.1f}")

    write("rotation-curves.csv", ["galaxy", "R_kpc", "V_obs", "err_V", "V_gas", "V_disk", "V_bul"], curves)
    write("galaxies.csv", ["galaxy", "sparc_id", "hubble_type", "D_Mpc", "e_D_Mpc", "D_method", "inc_deg",
                           "e_inc_deg", "L36_1e9Lsun", "Rdisk_kpc", "MHI_1e9Msun", "RHI_kpc", "Vflat", "e_Vflat",
                           "quality", "refs", "n_points", "R_last_kpc"], galaxies)
    write("baryons-last-point.csv", ["galaxy", "R_kpc", "V_obs", "V_bar", "ratio"], last)

    names = ["baryons-last-point.csv", "galaxies.csv", "rotation-curves.csv"]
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
