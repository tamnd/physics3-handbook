"""Fetch the energy levels of neutral helium, He I, from the NIST ASD.

Source: A. Kramida, Yu. Ralchenko, J. Reader and the NIST ASD Team, NIST Atomic Spectra Database, National Institute
of Standards and Technology, Gaithersburg, MD, https://physics.nist.gov/asd. Fetched on 2026-12-29: the energy levels
of He I (eV, above the ground level 1s2 1S0), as CSV.

The extract keeps the ground level 1s2 and the levels 1s.nl with n = 2, 3 and 4, in which one electron has moved to nl:
the configuration, the term, J, the level in eV and its uncertainty. It also keeps the ionization limit, He II 1s.

Run: python3 -I fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/nist-he-levels.
"""
import csv
import hashlib
import os
import urllib.parse
import urllib.request

LEVELS = {"de": "0", "spectrum": "He I", "submit": "Retrieve Data", "units": "1", "format": "2", "output": "0",
          "page_size": "15", "multiplet_ordered": "0", "conf_out": "on", "term_out": "on", "level_out": "on",
          "unc_out": "1", "j_out": "on", "temp": ""}
KEEP = ("1s2",) + tuple(f"1s.{n}{x}" for n in (2, 3, 4) for x in "spdf"[:n])
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "nist-he-levels")
OUT = os.path.join(HERE, "extract")
FILE = "he-levels.csv"


def fetch() -> list[list[str]]:
    path = os.path.join(RAW, "he-i-levels.csv")
    if not os.path.exists(path):
        url = "https://physics.nist.gov/cgi-bin/ASD/energy1.pl?" + urllib.parse.urlencode(LEVELS)
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    return [rows[0]] + [[x.strip().lstrip("=").strip('"') for x in r] for r in rows[1:] if r]


def levels() -> list[tuple]:
    rows = fetch()
    assert rows[0][:7] == ["Configuration", "Term", "J", "Prefix", "Level (eV)", "Suffix",
                           "Uncertainty (eV)"], rows[0]
    out, limit = [], None
    for conf, term, j, pre, level, _, unc, *_ in rows[1:]:
        if term == "Limit" and limit is None:
            limit = ("He II 1s", "limit", "", level, unc)
        elif conf in KEEP:
            out.append((conf, term, j, level, unc))
    return sorted(out, key=lambda r: float(r[3])) + [limit]


def main():
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    lev = levels()
    by = {(r[0], r[1], r[2]): r[3] for r in lev}
    assert by[("1s.2s", "3S", "1")] == "19.819614525", by
    assert by[("1s.2s", "1S", "0")] == "20.615774823", by
    assert by[("He II 1s", "limit", "")] == "24.587389011", by
    assert len(lev) == 32, len(lev)
    path = os.path.join(OUT, FILE)
    with open(path, "w", newline="") as f:
        f.write("# He I levels of the configurations 1s2 and 1s.nl with n = 2 to 4 and the ionization limit, from the NIST"
                " Atomic Spectra Database, by data/Q2/nist-he-levels/fetch.py; eV above 1s2 1S0\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["configuration", "term", "J", "level_eV", "unc_eV"])
        w.writerows(lev)
    check(path, "extract/" + FILE)
    print(f"{len(lev) - 1} levels of He I and the limit")


def check(path, name):
    digest = hashlib.sha256(open(path, "rb").read()).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    old = {}
    if os.path.exists(sums):
        old = {n: h for h, n in (ln.split() for ln in open(sums) if ln.strip())}
    if name in old:
        print(f"{name} is as before" if old[name] == digest else
              f"{name} changed: SHA-256 {digest}, before {old[name]}; check the database")
    else:
        with open(sums, "a") as f:
            f.write(f"{digest}  {name}\n")


if __name__ == "__main__":
    main()
