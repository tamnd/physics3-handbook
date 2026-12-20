"""Fetch the source of the thomson1897 data set and check it.

J. J. Thomson, "Cathode Rays", Philosophical Magazine, Series 5, 44, 293-316 (1897),
doi:10.1080/14786449708621070.

The files in extract/ are a transcription of the two tables of the paper, in the units of the paper
(the electromagnetic units of the CGS system):

  electric.csv  The table of the electric and magnetic deflexions (7 rows). For each row: the gas; the
                angle theta of the electric deflexion, printed as a fraction (theta_num/theta_den, in
                radians); the magnetic field H (gauss) that gives the same deflexion; the electric field F
                (abvolt/cm); the length l of the plates (cm); and the m/e (g per abcoulomb) and v (cm/s) that
                Thomson computed from v = F/H and m/e = H^2 l/(F theta).
  thermal.csv   The table of the first method (26 rows, tubes 1 to 3): the gas, W/Q, I = H rho, m/e and v.

In SI units: 1 gauss = 1e-4 T, 1 abvolt/cm = 1e-6 V/m, 1 g/abcoulomb = 1e-4 kg/C, 1 cm/s = 0.01 m/s.

The source of the transcription is the text of the paper on the Classic Chemistry pages of Carmen Giunta
(Le Moyne College), which follows the printed paper. Two places in that text: in the last row of the
electric table F is "1.x10^10"; the printed paper (page 309) has "1x10^10", so the extract has 1.0e10. In
the last row of tube 3, m/e is printed "1.0[sic]x10^-7"; the extract has 1.0e-7. The seven rows of
electric.csv agree with a scan of page 309 (see CITATION.md).

Use:
    python3 -I fetch.py DIR

The program downloads the page into DIR (a new, empty directory), compares its SHA-256 with SHA256SUMS
(a web page can change, so a different hash is reported but is not an error), reads the two tables from
the page and compares them with the extract, and checks that each row of electric.csv agrees with
v = F/H and m/e = H^2 l/(F theta) within 10 %. Four rows differ by 6 to 8 %, because Thomson rounded the
inputs that he printed: inputs within that rounding (H and F to 0.05, the numerator of theta to 0.25) give
every printed m/e and v to the two figures of the table.
"""

import csv
import hashlib
import html
import os
import re
import sys
import urllib.request

URL = "https://web.lemoyne.edu/~giunta/thomson1897.html"
NAME = "thomson1897.html"
HERE = os.path.dirname(os.path.abspath(__file__))


def sums():
    out = {}
    with open(os.path.join(HERE, "SHA256SUMS")) as f:
        for line in f:
            h, name = line.split()
            out[name] = h
    return out


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def rows(name):
    with open(os.path.join(HERE, "extract", name), newline="") as f:
        return list(csv.DictReader(f))


def number(s):
    """A number of the page, as '1.5x10 10', '.57x10 -7' or '230'."""
    s = s.replace("[sic-CJG]", "").replace("1.x10", "1.0x10")
    m = re.fullmatch(r"([\d.]+)(?:x10 (-?\d+))?", s)
    return float(m.group(1)) * (10.0 ** int(m.group(2)) if m.group(2) else 1.0)


def page_tables(path):
    text = html.unescape(re.sub(r"<[^>]+>", " ", open(path, encoding="latin-1").read()))
    text = re.sub(r"[ \t\r]+", " ", text)
    gas = r"(Air|Hydrogen|Carbonic [Aa]cid)"
    num = r"([\d.]+(?:\[sic-CJG\])?(?:x10 -?\d+)?)"
    electric = re.findall(gas + r" (\d+(?:\.\d+)?)/110 " + r" ".join([num] * 5), text)
    thermal = re.findall(gas + r" " + r" ".join([num] * 4) + r" ?\n", text)
    return electric, thermal


def main(folder):
    bad = 0
    path = os.path.join(folder, NAME)
    if not os.path.exists(path):
        with urllib.request.urlopen(URL, timeout=60) as r, open(path, "wb") as f:
            f.write(r.read())
    got, want = sha256(path), sums()[NAME]
    print(f"{NAME}: sha256 {'matches' if got == want else 'differs (the page changed): ' + got}")
    for name in ("extract/electric.csv", "extract/thermal.csv"):
        ok = sha256(os.path.join(HERE, name)) == sums()[name]
        bad += not ok
        print(f"{name}: sha256 {'matches' if ok else 'DIFFERS'}")
    electric, thermal = page_tables(path)
    ex, th = rows("electric.csv"), rows("thermal.csv")
    if len(electric) != len(ex) or len(thermal) != len(th):
        print(f"page has {len(electric)} electric and {len(thermal)} thermal rows; extract {len(ex)} and {len(th)}")
        bad += 1
    for p, r in zip(electric, ex):
        vals = [float(p[1])] + [number(x) for x in p[2:]]
        mine = [float(r[k]) for k in ("theta_num", "H_gauss", "F_emu", "l_cm", "m_over_e_emu", "v_cm_per_s")]
        if p[0].lower() != r["gas"] or any(abs(a - b) > 1e-9 * abs(b) for a, b in zip(vals, mine)):
            print("electric row differs:", p, r)
            bad += 1
    for p, r in zip(thermal, th):
        vals = [number(x) for x in p[1:]]
        mine = [float(r[k]) for k in ("W_over_Q_emu", "I_emu", "m_over_e_emu", "v_cm_per_s")]
        if p[0].lower() != r["gas"] or any(abs(a - b) > 1e-9 * abs(b) for a, b in zip(vals, mine)):
            print("thermal row differs:", p, r)
            bad += 1
    for r in ex:
        theta = float(r["theta_num"]) / float(r["theta_den"])
        h, f, l = float(r["H_gauss"]), float(r["F_emu"]), float(r["l_cm"])
        v, me = f / h, h * h * l / (f * theta)
        for name, a, b in (("v", v, float(r["v_cm_per_s"])), ("m/e", me, float(r["m_over_e_emu"]))):
            if abs(a / b - 1) > 0.1:
                print(f"row {r}: {name} = {a:.3g} from the other columns, printed {b:.3g}")
                bad += 1
    print("all checks pass" if not bad else f"{bad} checks fail")
    return bad


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(1 if main(sys.argv[1]) else 0)
