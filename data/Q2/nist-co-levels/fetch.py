"""Write the constants and the vibration levels of the molecule carbon monoxide (Q2 Chapter 4, The harmonic oscillator).

Source: K. P. Huber and G. Herzberg, "Constants of Diatomic Molecules" (data prepared by J. W. Gallagher and R. D.
Johnson, III), in NIST Chemistry WebBook, NIST Standard Reference Database Number 69, carbon monoxide,
https://webbook.nist.gov/cgi/cbook.cgi?ID=C630080&Units=SI&Mask=1000. Read on 2026-12-28. The constants belong to the
ground state X of the molecule with carbon 12 and oxygen 16. Notes 76, 78 and 79 of the page give the higher terms of
Mantz and Maillard (1975), which hold up to the level n = 37.

The extract has two files:
- constants.csv: the constants in 1/cm (the length r_e in angstrom), as the page gives them, with the sign that they
  have in the sums below; a last digit that the page prints small is kept;
- levels.csv: for n = 0 to 20 the energy of the level above the bottom of the well and above the level n = 0, and the
  rotational constant B_n, all in 1/cm, computed by this script from the constants with x = n + 1/2:
  G = w_e x + a2 x^2 + a3 x^3 + a4 x^4 + a5 x^5 + a6 x^6,   B = B_e + b1 x + b2 x^2 + b3 x^3.
  The levels are sums of a fitted formula and not single measured lines.

Run: python3 -I fetch.py           downloads the page to the cache, writes extract/ and SHA256SUMS
     python3 -I fetch.py --check   checks the extract against SHA256SUMS and the table, and writes nothing
The script needs only the Python standard library. The cache is $XDG_CACHE_HOME/physics3/nist-co-levels.
"""
import hashlib
import html
import os
import re
import sys
import urllib.request

URL = "https://webbook.nist.gov/cgi/cbook.cgi?ID=C630080&Units=SI&Mask=1000"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "nist-co-levels")

# name, value, meaning; the text of the page that must hold the value is in PAGE
TABLE = [
    ("w_e", "2169.81358", "wave number of small vibrations"),
    ("a2", "-13.28831", "factor of (n + 1/2)^2 in the energy"),
    ("a3", "0.010511", "factor of (n + 1/2)^3 in the energy"),
    ("a4", "5.74E-5", "factor of (n + 1/2)^4 in the energy"),
    ("a5", "9.83E-7", "factor of (n + 1/2)^5 in the energy"),
    ("a6", "-3.166E-8", "factor of (n + 1/2)^6 in the energy"),
    ("B_e", "1.93128087", "rotational constant at the bottom of the well"),
    ("b1", "-0.01750441", "factor of (n + 1/2) in the rotational constant"),
    ("b2", "5.487E-7", "factor of (n + 1/2)^2 in the rotational constant"),
    ("b3", "2.54E-8", "factor of (n + 1/2)^3 in the rotational constant"),
    ("D_e", "6.12147E-6", "factor of -J^2 (J + 1)^2 for the stretch of a turning molecule"),
    ("r_e", "1.128323", "distance of the nuclei at the bottom of the well in angstrom"),
]
PAGE = [
    "0 2169.81358 13.28831 76 1.93128087 77 0.01750441 78 6.12147E-06 79 1.128323",
    "+0.010511(v+1/2) 3 + 5.74E-5(v+1/2) 4 + 9.8 3 E-7(v+1/2) 5 - 3.16 6 E-8(v+1/2) 6 ;",
    "+5.487E-7(v+1/2) 2 + 2.5 4 E-8(v+1/2) 3",
]


def download() -> None:
    os.makedirs(RAW, exist_ok=True)
    path = os.path.join(RAW, "co.html")
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    text = html.unescape(re.sub(r"<[^>]+>", " ", open(path, encoding="utf-8").read()))
    text = " ".join(text.split())
    for line in PAGE:
        assert line in text, line


def files() -> dict[str, str]:
    c = {name: float(value) for name, value, _ in TABLE}
    rows = []
    for n in range(21):
        x = n + 0.5
        g = c["w_e"] * x + sum(c[f"a{k}"] * x ** k for k in range(2, 7))
        b = c["B_e"] + sum(c[f"b{k}"] * x ** k for k in range(1, 4))
        rows.append((n, g, b))
    levels = [f"{n},{g:.2f},{g - rows[0][1]:.2f},{b:.5f}" for n, g, b in rows]
    head = "from the NIST Chemistry WebBook (SRD 69; Huber and Herzberg), by data/Q2/nist-co-levels/fetch.py"
    return {
        "constants.csv": "\n".join([f"# Constants of 12C16O in its ground state, {head}; in 1/cm, r_e in angstrom",
                                    "name,value,meaning"] + [f'{n},{v},"{m}"' for n, v, m in TABLE]) + "\n",
        "levels.csv": "\n".join([f"# Vibration levels of 12C16O, computed from constants.csv, {head}; all in 1/cm",
                                 "n,above_bottom,above_n0,B_n"] + levels) + "\n",
    }


def sha(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()


def main() -> int:
    out = files()
    assert out["levels.csv"].splitlines()[3].startswith("1,3224.86,2143.27,")      # the band of the opening
    if "--check" in sys.argv:
        sums = dict(reversed(ln.split()) for ln in open(os.path.join(HERE, "SHA256SUMS")) if ln.strip())
        bad = [f for f, t in out.items()
               if sums.get("extract/" + f) != sha(t) or open(os.path.join(HERE, "extract", f)).read() != t]
        print("bad:", bad or "none")
        return 1 if bad else 0
    download()
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    for f, t in out.items():
        with open(os.path.join(HERE, "extract", f), "w") as fh:
            fh.write(t)
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as fh:
        fh.writelines(f"{sha(t)}  extract/{f}\n" for f, t in out.items())
    print("wrote", ", ".join(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
