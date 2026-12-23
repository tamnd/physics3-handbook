"""The burning stages of massive stars, from Table I of Woosley, Heger and Weaver (2002), for A1 Chapter 9.

Source: S. E. Woosley, A. Heger and T. A. Weaver, "The evolution and explosion of massive stars", Reviews of Modern
Physics 74, 1015 (2002), doi:10.1103/RevModPhys.74.1015, Table I, "Burning stages of stars" (pages 1018 and 1019).
The PDF was read on 23 December 2026 from the copy on a page of the California Institute of Technology:
https://sites.astro.caltech.edu/~lah/review/massivestarevolution.whw2002.pdf

The table was typed from the PDF into burning-stages-typed.csv (in this folder), for the models of 13, 15, 20 and 25
solar masses of solar metallicity, and checked number by number against the output of `pdftotext -raw`. The rows of
1 and 75 solar masses are left out. The units of the paper are changed to SI and plain numbers: the temperature in K
(the paper gives it in 1e7, 1e8 or 1e9 K), the density in kg/m^3 (the paper gives g/cm^3 times 1, 1e3, 1e5, 1e6 or
1e7), the luminosity in L_sun (the paper gives 1e3 L_sun). The duration keeps the unit of the paper (Myr, kyr, yr or
days) and is also given in years, with the Julian year of 365.25 days for the days.

What the script does (standard library only):
- downloads the PDF into the cache and checks its SHA-256, so that the typed table refers to one fixed file;
- reads the typed table, checks it (four masses, six stages each, the duration in years agrees with the duration
  and its unit, the temperature rises from stage to stage), and writes extract/burning-stages.csv;
- prints the durations of the 15 and 25 solar mass models.

Run: python fetch.py  (the cache is $XDG_CACHE_HOME/physics3/burning-stages)
"""
import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "burning-stages")
URL = "https://sites.astro.caltech.edu/~lah/review/massivestarevolution.whw2002.pdf"
SHA = "928e307f16454e734a72067c4937f5cf85060035871bb371eaa56cf62edf7196"
UA = "Mozilla/5.0 (data check)"
STAGES = ["H", "He", "C", "Ne", "O", "Si"]
YEAR_OF = {"Myr": 1e6, "kyr": 1e3, "yr": 1.0, "d": 1 / 365.25}


def fetch():
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, "whw2002.pdf")
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=120) as r, open(path + ".part", "wb") as f:
            f.write(r.read())
        os.replace(path + ".part", path)
    with open(path, "rb") as f:
        got = hashlib.sha256(f.read()).hexdigest()
    if got != SHA:
        sys.exit(f"SHA-256 of {path} is {got}, expected {SHA}")


def main():
    fetch()
    with open(os.path.join(HERE, "burning-stages-typed.csv"), newline="") as f:
        rows = list(csv.DictReader(f))
    masses = sorted({int(r["mass_initial_msun"]) for r in rows})
    assert masses == [13, 15, 20, 25], masses
    for m in masses:
        rs = [r for r in rows if int(r["mass_initial_msun"]) == m]
        assert [r["stage"] for r in rs] == STAGES, m
        temps = [float(r["T_c_K"]) for r in rs]
        assert temps == sorted(temps), (m, temps)
        for r in rs:
            yr = float(r["duration"]) * YEAR_OF[r["duration_unit"]]
            assert abs(yr / float(r["duration_yr"]) - 1) < 1e-4, (m, r["stage"])
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    out = os.path.join(HERE, "extract", "burning-stages.csv")
    with open(out, "w", newline="") as f:
        f.write("# Table I of Woosley, Heger and Weaver 2002 (RMP 74, 1015), in SI units; see CITATION.md\n")
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    for m in (15, 25):
        print(m, [(r["stage"], r["duration"], r["duration_unit"]) for r in rows if int(r["mass_initial_msun"]) == m])


if __name__ == "__main__":
    main()
