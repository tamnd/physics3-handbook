"""Fetch the optical constants of liquid water, the refractive index n and the extinction index kappa, from the
refractiveindex.info database.

Source: M. N. Polyanskiy, Refractiveindex.info database of optical constants, Scientific Data 11, 94 (2024),
https://refractiveindex.info/, the page "H2O (Water), Segelstein 1981", file database/data/main/H2O/nk/Segelstein.yml.
The table is that of D. J. Segelstein, The complex refractive index of water, M.S. thesis, University of
Missouri-Kansas City (1981), http://hdl.handle.net/10355/11599, for liquid water at 25 degC, from 0.034 um to 10 m;
from 0.2 um to 200 um it continues the measurements of G. M. Hale and M. R. Querry, Applied Optics 12, 555-563
(1973). The database is in the public domain (CC0 1.0). Fetched on 2026-12-22.

The extract has one row for each wavelength of the table: the wavelength in um (vacuum), n and kappa, as the database
gives them.

Run: python3 -I fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/water-optical.
"""
import csv
import hashlib
import os
import urllib.request

URL = "https://refractiveindex.info/database/data/main/H2O/nk/Segelstein.yml"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "water-optical")
OUT = os.path.join(HERE, "extract", "water-nk.csv")


def fetch() -> str:
    path = os.path.join(RAW, "Segelstein.yml")
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    return open(path, encoding="utf-8").read()


def table(text: str) -> list[tuple[str, str, str]]:
    assert "Segelstein" in text and "type: tabulated nk" in text
    rows, inside = [], False
    for line in text.splitlines():
        if line.strip() == "data: |":
            inside = True
            continue
        if inside:
            parts = line.split()
            if len(parts) != 3:
                break
            rows.append((parts[0], parts[1], parts[2]))
    return rows


def main():
    os.makedirs(RAW, exist_ok=True)
    rows = table(fetch())
    lam = [float(r[0]) for r in rows]
    assert len(rows) == 1247 and lam == sorted(lam), len(rows)
    assert abs(lam[0] - 0.033962528) < 1e-9 and abs(lam[-1] - 1.0e7) < 1e-3
    near = min(rows, key=lambda r: abs(float(r[0]) - 0.589))
    assert near[1] == "1.333609", near
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="") as f:
        f.write("# The refractive index n and the extinction index kappa of liquid water at 25 degC (Segelstein 1981,"
                " from refractiveindex.info, CC0), by data/F4/water-optical/fetch.py; wavelength in um\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["wavelength_um", "n", "kappa"])
        w.writerows(rows)
    digest = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(sums):
        old = open(sums).read().split()[0]
        print("the extract is as before" if old == digest else
              f"the extract changed: SHA-256 {digest}, before {old}; check the database")
    else:
        with open(sums, "w") as f:
            f.write(f"{digest}  extract/water-nk.csv\n")
    print(f"{len(rows)} wavelengths from {lam[0]} um to {lam[-1]} um; n = {near[1]} at {near[0]} um")


if __name__ == "__main__":
    main()
