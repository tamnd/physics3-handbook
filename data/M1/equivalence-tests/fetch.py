"""Fetch the results of selected tests of the equivalence principle and write the extract.

Each test measures the Eotvos parameter eta = 2 (a_1 - a_2) / (a_1 + a_2) of two bodies that fall in the same field.
A result is a value with a standard uncertainty (1 sigma), or an upper bound on |eta| when the paper gives only a bound.

Sources. The script reads the five modern results from the abstracts that the arXiv API serves, and checks the number
in each abstract against the value below:
  Schlamminger et al. 2008, Phys. Rev. Lett. 100, 041101, arXiv:0712.0607 (torsion balance, Be and Ti, Earth source).
  Williams, Turyshev and Boggs 2012, Class. Quantum Grav. 29, 184004, arXiv:1203.2150 (lunar laser ranging, Earth and
  Moon falling toward the Sun).
  Touboul et al. 2017, Phys. Rev. Lett. 119, 231101, arXiv:1712.01176 (MICROSCOPE first result, Ti and Pt).
  Touboul et al. 2022, Phys. Rev. Lett. 129, 121102, arXiv:2209.15487 (MICROSCOPE final result, Ti and Pt).
The older results are not on arXiv. Their numbers are typed from the papers:
  Newton 1687, Principia, Book III, Proposition VI: pendulums of gold, silver, lead, glass, sand, salt, wood, water and
  wheat keep the same period; Newton states that a difference of one part in a thousand would have been seen.
  Eotvos, Pekar and Fekete 1922, Annalen der Physik 68, 11-66: torsion balance, several pairs; the differences they
  give are of a few parts in 1e9 or less, so the extract keeps 5e-9 as an order-of-magnitude bound, the level that
  reviews such as Will 2014 (Living Reviews in Relativity 17, 4, Figure 1) show for this test.
  Roll, Krotkov and Dicke 1964, Annals of Physics 26, 442-517: torsion balance, Au and Al, Sun source,
  eta = (1.3 +/- 1.0)e-11.
  Braginsky and Panov 1972, Soviet Physics JETP 34, 463-466: torsion balance, Pt and Al, Sun source, |eta| < 0.9e-12.
For a value with a statistical and a systematic part, the extract adds the two in quadrature.
Fetched on 2026-12-18.

Run: python fetch.py  (standard library only). It writes extract/tests.csv, then SHA256SUMS. The API answer goes to a
cache outside the repository ($XDG_CACHE_HOME/physics3/equivalence-tests). The answer holds the time of the query, so
SHA256SUMS lists only the extract.
"""
import hashlib
import math
import os
import re
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "equivalence-tests")
OUT = os.path.join(HERE, "extract")
IDS = ["0712.0607", "1203.2150", "1712.01176", "2209.15487"]
URL = "https://export.arxiv.org/api/query?id_list=" + ",".join(IDS)

# year, key, method, bodies, eta, sigma (stat), sigma (syst), bound, arXiv id, pattern that the abstract must hold
ROWS = [
    (1687, "newton1687", "pendulums", "gold, silver, lead, wood and others", None, None, None, 1e-3, None, None),
    (1922, "eotvos1922", "torsion balance", "several pairs", None, None, None, 5e-9, None, None),
    (1964, "roll1964", "torsion balance", "Au, Al", 1.3e-11, 1.0e-11, 0.0, None, None, None),
    (1972, "braginsky1972", "torsion balance", "Pt, Al", None, None, None, 0.9e-12, None, None),
    (2008, "schlamminger2008", "torsion balance", "Be, Ti", 0.3e-13, 1.8e-13, 0.0, None, "0712.0607",
     r"eta=\(0\.3\+/-1\.8\)x10\^-13"),
    (2012, "williams2012", "lunar laser ranging", "Earth, Moon", -0.8e-13, 1.3e-13, 0.0, None, "1203.2150",
     r"\(-0\.8 \+/- 1\.3\) x 10\^\{-13\}"),
    (2017, "touboul2017", "satellite", "Ti, Pt", -1e-15, 9e-15, 9e-15, None, "1712.01176",
     r"\[-1 \\pm 9 \(\\mathrm\{stat\}\) \\pm 9 \(\\mathrm\{syst\}\)\] \\times 10\^\{-15\}"),
    (2022, "touboul2022", "satellite", "Ti, Pt", -1.5e-15, 2.3e-15, 1.5e-15, None, "2209.15487",
     r"\[-1\.5 \\pm 2\.3~\{\\rm \(stat\)\} \\pm 1\.5~\{\\rm \(syst\)\}\]~\\times 10\^\{-15\}"),
]


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def get():
    path = os.path.join(RAW, "arxiv-abstracts.xml")
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    return path


def abstracts(xml):
    """The abstract of each arXiv id in the Atom answer, with white space made single."""
    out = {}
    for entry in re.findall(r"<entry>(.*?)</entry>", xml, re.S):
        ident = re.search(r"<id>http://arxiv.org/abs/([0-9.]+)v\d+</id>", entry).group(1)
        summary = re.search(r"<summary>(.*?)</summary>", entry, re.S).group(1)
        out[ident] = " ".join(summary.split())
    return out


if __name__ == "__main__":
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    raw = get()
    found = abstracts(open(raw, encoding="utf-8").read())
    assert sorted(found) == sorted(IDS), found.keys()
    with open(os.path.join(OUT, "tests.csv"), "w") as f:
        f.write("year,key,method,bodies,eta,sigma,bound,arxiv\n")
        for year, key, method, bodies, eta, stat, syst, bound, ident, pattern in ROWS:
            if pattern:
                assert re.search(pattern, found[ident]), (key, found[ident])
            sigma = "" if eta is None else f"{math.hypot(stat, syst):.2g}"
            f.write(f'{year},{key},{method},"{bodies}",{"" if eta is None else f"{eta:.2g}"},{sigma},'
                    f'{"" if bound is None else f"{bound:.2g}"},{ident or ""}\n')
            size = bound if bound is not None else abs(eta) + 2 * math.hypot(stat, syst)
            print(f"{year}  {key:18s} {method:20s} 95% bound on |eta| about {size:.1e}")
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        f.write(f"{sha(os.path.join(OUT, 'tests.csv'))}  extract/tests.csv\n")
