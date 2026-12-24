"""Fetch the source of the andrews-1869 data set and check the typed tables.

T. Andrews, "The Bakerian Lecture: On the Continuity of the Gaseous and Liquid States of Matter", Philosophical
Transactions of the Royal Society of London 159, 575-590 (1869). Tables I to VI are on pages 581 to 586, which are
pages 7 to 12 of the scan at the Internet Archive, record philtrans03983400.

The file in extract/ is a hand transcription of the six tables:

  isotherms.csv  67 states of carbon dioxide at six temperatures. air_ratio is how many times the air in the gauge has
                 been squeezed, counted from one atmosphere at the temperature t_air_C (the paper prints delta =
                 1/air_ratio). Andrews takes this number as the approximate pressure in atmospheres. co2_ratio is the
                 same number for the carbon dioxide at t_co2_C (the paper prints epsilon = 1/co2_ratio). l is the volume
                 that 17000 volumes of carbon dioxide at 0 deg C and 760 mm fill in this state. All temperatures are in
                 degrees Celsius.

Use:
    python3 -I fetch.py DIR

The program downloads the PDF into DIR (a new, empty directory), checks its SHA-256 against SHA256SUMS and then runs the
check of the extract. The PDF is not in the repository.

Consistency check (it runs on the extract only): l must equal 17000 (1 + 0.0037 t) / co2_ratio, with the coefficient
0.0037 per degree that Andrews gives for carbon dioxide. The program allows half a unit of the last printed digit of
co2_ratio and of l. Four rows miss this by up to 0.05 in l, and the extract keeps the printed values.
"""

import csv
import hashlib
import os
import sys
import urllib.request

URL = "https://archive.org/download/philtrans03983400/03983400.pdf"
PDF = "03983400.pdf"
HERE = os.path.dirname(os.path.abspath(__file__))
OFF = [("II", "67.26"), ("III", "383.0"), ("V", "88.94"), ("VI", "198.5")]


def sums():
    with open(os.path.join(HERE, "SHA256SUMS")) as f:
        return {name: h for h, name in (line.split() for line in f if line.strip())}


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def half_unit(s):
    """Half a unit of the last printed digit of the number s."""
    return 0.5 * 10.0 ** -len(s.split(".")[1]) if "." in s else 0.5


def check_extract():
    bad = 0
    path = os.path.join(HERE, "extract/isotherms.csv")
    if sha256(path) != sums()["extract/isotherms.csv"]:
        print("checksum differs: extract/isotherms.csv")
        bad += 1
    with open(path) as f:
        rows = list(csv.DictReader(f))
    flagged = []
    for r in rows:
        ratio, t, l_printed = float(r["co2_ratio"]), float(r["t_co2_C"]), float(r["l"])
        l_calc = 17000 * (1 + 0.0037 * t) / ratio
        if abs(l_calc - l_printed) > l_calc / ratio * half_unit(r["co2_ratio"]) + half_unit(r["l"]):
            print("table", r["table"], "ratio", r["co2_ratio"], ": l =", round(l_calc, 2), "printed", r["l"])
            flagged.append((r["table"], r["co2_ratio"]))
            bad += abs(l_calc - l_printed) > 0.1
    print(len(rows), "rows,", len(flagged), "of them off by a rounding")
    return bad + (len(rows) != 67) + (flagged != OFF)


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    pdf = os.path.join(out, PDF)
    if not os.path.exists(pdf):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req) as r, open(pdf, "wb") as f:
            f.write(r.read())
    if sha256(pdf) != sums()[PDF]:
        print("the PDF differs from the checked copy; compare the tables by hand")
    return 1 if check_extract() else 0


if __name__ == "__main__":
    sys.exit(main())
