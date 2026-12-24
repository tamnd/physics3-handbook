"""Fetch the low energy levels of neutral mercury, Hg I, from the NIST ASD.

Source: A. Kramida, Yu. Ralchenko, J. Reader and the NIST ASD Team, NIST Atomic Spectra Database, National Institute
of Standards and Technology, Gaithersburg, MD, https://physics.nist.gov/asd. Fetched on 2026-12-24: the energy levels
of Hg I (cm-1, above the ground level 6s2 1S0), as CSV.

The extract keeps the levels in which one electron of the ground configuration 5d10.6s2 has moved from 6s to 6p, 7s,
7p or 6d, and the ground level: the configuration, the term, J, the level in cm-1 and its uncertainty. It also keeps
the first ionization limit, to Hg II 6s 2S1/2. The level 6s6p 3P1 is the upper level of the resonance line near
253.7 nm in vacuum, and 6s6p 1P1 that of the line near 185.0 nm.

Run: python3 -I fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/nist-hg-levels.
"""
import csv
import hashlib
import os
import urllib.parse
import urllib.request

LEVELS = {"de": "0", "spectrum": "Hg I", "submit": "Retrieve Data", "units": "0", "format": "2", "output": "0",
          "page_size": "15", "multiplet_ordered": "0", "conf_out": "on", "term_out": "on", "level_out": "on",
          "unc_out": "1", "j_out": "on", "temp": ""}
KEEP = ("5d10.6s2", "5d10.6s.6p", "5d10.6s.7s", "5d10.6s.7p", "5d10.6s.6d")
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "nist-hg-levels")
OUT = os.path.join(HERE, "extract")
FILE = "hg-levels.csv"


def fetch() -> list[list[str]]:
    path = os.path.join(RAW, "hg-i-levels.csv")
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
    assert rows[0][:7] == ["Configuration", "Term", "J", "Prefix", "Level (cm-1)", "Suffix",
                           "Uncertainty (cm-1)"], rows[0]
    out, limit = [], None
    for conf, term, j, pre, level, _, unc, *_ in rows[1:]:
        if term == "Limit" and limit is None:
            limit = ("Hg II 6s", "limit", "", level, unc)
        elif conf in KEEP and pre != "[":
            out.append((conf, term, j, level, unc))
    return sorted(out, key=lambda r: float(r[3])) + [limit]


def main():
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    lev = levels()
    by = {(r[0], r[1], r[2]): r[3] for r in lev}
    assert by[("5d10.6s.6p", "3P*", "1")] == "39412.237" and by[("5d10.6s.6p", "1P*", "1")] == "54068.6829", by
    assert by[("5d10.6s.6p", "3P*", "0")] == "37644.982" and by[("Hg II 6s", "limit", "")] == "84184.15", by
    assert len(lev) == 16, lev
    path = os.path.join(OUT, FILE)
    with open(path, "w", newline="") as f:
        f.write("# Hg I levels of the configurations 6s2, 6s6p, 6s7s, 6s7p and 6s6d and the first ionization limit, from"
                " the NIST Atomic Spectra Database, by data/Q1/nist-hg-levels/fetch.py; cm-1 above 6s2 1S0\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["configuration", "term", "J", "level_cm-1", "unc_cm-1"])
        w.writerows(lev)
    check(path, "extract/" + FILE)
    print(f"{len(lev) - 1} levels of Hg I and the limit")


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
