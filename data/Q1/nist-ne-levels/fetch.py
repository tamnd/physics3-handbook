"""Fetch the low energy levels of neutral neon, Ne I, from the NIST ASD.

Source: A. Kramida, Yu. Ralchenko, J. Reader and the NIST ASD Team, NIST Atomic Spectra Database, National Institute
of Standards and Technology, Gaithersburg, MD, https://physics.nist.gov/asd. Fetched on 2026-12-24: the energy levels
of Ne I (cm-1, above the ground level 2p6 1S0), as CSV.

The extract keeps the ground level 2s2.2p6, the four levels 2p5 3s and the ten levels 2p5 3p, in which one 2p
electron has moved to 3s or 3p: the configuration, the term, J, the level in cm-1 and its uncertainty. It also keeps
the first ionization limit, to Ne II 2p5 2P3/2. The Franck-Hertz tube with neon excites mostly the 3p levels, which
fall to the 3s levels with the red, orange and yellow lines of neon.

Run: python3 -I fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/nist-ne-levels.
"""
import csv
import hashlib
import os
import urllib.parse
import urllib.request

LEVELS = {"de": "0", "spectrum": "Ne I", "submit": "Retrieve Data", "units": "0", "format": "2", "output": "0",
          "page_size": "15", "multiplet_ordered": "0", "conf_out": "on", "term_out": "on", "level_out": "on",
          "unc_out": "1", "j_out": "on", "temp": ""}
KEEP = ("2s2.2p6", "2s2.2p5.(2P*<3/2>).3s", "2s2.2p5.(2P*<1/2>).3s", "2s2.2p5.(2P*<3/2>).3p",
        "2s2.2p5.(2P*<1/2>).3p")
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "nist-ne-levels")
OUT = os.path.join(HERE, "extract")
FILE = "ne-levels.csv"


def fetch() -> list[list[str]]:
    path = os.path.join(RAW, "ne-i-levels.csv")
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
            limit = ("Ne II 2p5", "limit", "", level, unc)
        elif conf in KEEP and pre != "[":
            out.append((conf, term, j, level, unc))
    return sorted(out, key=lambda r: float(r[3])) + [limit]


def main():
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    lev = levels()
    by = {(r[0], r[1], r[2]): r[3] for r in lev}
    assert by[("2s2.2p5.(2P*<3/2>).3s", "2[3/2]*", "2")] == "134041.8400", by
    assert by[("2s2.2p5.(2P*<3/2>).3p", "2[1/2]", "1")] == "148257.7898", by
    assert by[("2s2.2p5.(2P*<1/2>).3p", "2[1/2]", "0")] == "152970.7328", by
    assert by[("Ne II 2p5", "limit", "")] == "173929.75", by
    assert len(lev) == 16, lev
    path = os.path.join(OUT, FILE)
    with open(path, "w", newline="") as f:
        f.write("# Ne I levels of the configurations 2p6, 2p5 3s and 2p5 3p and the first ionization limit, from the NIST"
                " Atomic Spectra Database, by data/Q1/nist-ne-levels/fetch.py; cm-1 above 2p6 1S0\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["configuration", "term", "J", "level_cm-1", "unc_cm-1"])
        w.writerows(lev)
    check(path, "extract/" + FILE)
    print(f"{len(lev) - 1} levels of Ne I and the limit")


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
