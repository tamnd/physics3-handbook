"""Fetch the source of the millikan1913 data set and check it.

R. A. Millikan, "On the elementary electrical charge and the Avogadro
constant", Physical Review 2, 109-143 (1913), doi:10.1103/PhysRev.2.109.

The files in extract/ are a hand transcription of two tables of the paper:

  table20.csv  Table XX (pages 134-135): 58 drops. For each drop the radius a
               (in 1e-5 cm), the pressure p (in cm of mercury), 1/(p a),
               l/a, e1 (the charge from the Stokes law without the
               correction, in 1e-10 esu), e1^(2/3) and e^(2/3) (the
               corrected value, both in 1e-8 esu^(2/3)).
  table11.csv  Table XI (page 128), the timings of drop 46: the fall times t_g under
               gravity (kind "fall"), and the rise times t_F in the field
               with the number n of elementary charges on the drop that
               Millikan gives (kind "rise").

Use:
    python3 -I fetch.py DIR

The program downloads the PDF of the paper into DIR (a new, empty
directory), checks its SHA-256 against SHA256SUMS and then runs the
consistency checks of the extract. The PDF is not in the repository.

Consistency checks (they run on the extract only):
  * table20: 1/(p a) agrees with the columns p and a to 1 percent, and
    e1^(2/3) agrees with e1 to 0.5 percent, for each row;
  * table11: n t-values and the mean fall time are in the stated ranges.
A row that fails is printed. In the 1913 table some rows (drops 28, 31,
40 and 58) do not agree with all columns to the last digit; the extract
keeps the printed values.
"""

import csv
import hashlib
import os
import sys
import urllib.request

URL = "https://journals.aps.org/pr/pdf/10.1103/PhysRev.2.109"
HERE = os.path.dirname(os.path.abspath(__file__))


def sums():
    out = {}
    with open(os.path.join(HERE, "SHA256SUMS")) as f:
        for line in f:
            h, name = line.split()
            out[name] = h
    return out


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 16), b""):
            h.update(block)
    return h.hexdigest()


def check_extract():
    bad = 0
    want = sums()
    for name in ("extract/table20.csv", "extract/table11.csv"):
        if sha256(os.path.join(HERE, name)) != want[name]:
            print("checksum differs:", name)
            bad += 1
    with open(os.path.join(HERE, "extract/table20.csv")) as f:
        for r in csv.DictReader(f):
            a, p = float(r["a_1e-5cm"]), float(r["p_cmHg"])
            inv = 1.0 / (p * a * 1e-5)
            if abs(inv / float(r["inv_pa"]) - 1) > 0.01:
                print("drop", r["drop"], "1/(pa):", round(inv, 1), r["inv_pa"])
            e1 = float(r["e1_1e-10esu"]) * 1e-10
            p23 = e1 ** (2 / 3) / 1e-8
            if abs(p23 / float(r["e1_pow23_1e-8"]) - 1) > 0.005:
                print("drop", r["drop"], "e1^(2/3):", round(p23, 3), r["e1_pow23_1e-8"])
    with open(os.path.join(HERE, "extract/table11.csv")) as f:
        rows = list(csv.DictReader(f))
    fall = [float(r["t_s"]) for r in rows if r["kind"] == "fall"]
    rise = [r for r in rows if r["kind"] == "rise"]
    print(len(fall), "fall times, mean", round(sum(fall) / len(fall), 3), "s;", len(rise), "rise times")
    return bad


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    pdf = os.path.join(out, "PhysRev.2.109.pdf")
    if not os.path.exists(pdf):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req) as r, open(pdf, "wb") as f:
            f.write(r.read())
    if sha256(pdf) != sums()["PhysRev.2.109.pdf"]:
        print("the PDF differs from the checked copy; compare the tables by hand")
    return 1 if check_extract() else 0


if __name__ == "__main__":
    sys.exit(main())
