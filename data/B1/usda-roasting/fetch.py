"""Write the extract of the roasting times of a turkey in an oven at 325 °F, and check it (B1 Chapter 6, Cooking).

Source: U.S. Department of Agriculture, Food Safety and Inspection Service, "Let's Talk Turkey: A Consumer Guide to
Safely Roasting a Turkey", released as leaflet W 849 (10/19) by Janie Burney, University of Tennessee Extension,
https://giles.tennessee.edu/wp-content/uploads/sites/194/2023/11/W849.pdf (SHA-256 of the PDF below).

The leaflet prints its tables as text in a PDF, not as a data file, so there is nothing to download as data. The rows
below were typed from the table "Timetable for roasting turkey at 325 F". Each row gives a range of mass in pounds and
a range of time in hours; the extract keeps both ends and adds the midpoints in kg and in h. The table says to check
the end with a food thermometer (74 °C, 165 °F), so the times are a guide and not a measurement.

Run: python3 -I fetch.py           writes extract/roasting.csv, then SHA256SUMS
     python3 -I fetch.py --check   checks the extract against SHA256SUMS and the table, and writes nothing
     python3 -I fetch.py --pdf     downloads the leaflet to $XDG_CACHE_HOME/physics3/usda-roasting and checks its hash
The script needs only the Python standard library.
"""
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "roasting.csv")
URL = "https://giles.tennessee.edu/wp-content/uploads/sites/194/2023/11/W849.pdf"
PDF_SHA256 = "b279454e701387788d7323570e36b72c0d0985f99e36b3b8b8908feed2da01c0"
LB = 0.45359237

# kind (whole or breast), stuffed (0 or 1), mass from and to (lb), time from and to (h)
ROWS = [
    ("breast", 0, 4, 8, 1.5, 3.25),
    ("whole", 0, 8, 12, 2.75, 3.0),
    ("whole", 0, 12, 14, 3.0, 3.75),
    ("whole", 0, 14, 18, 4.0, 4.25),
    ("whole", 0, 18, 20, 4.25, 4.5),
    ("whole", 0, 20, 24, 4.75, 5.0),
    ("breast", 1, 6, 8, 2.5, 3.5),
    ("whole", 1, 8, 12, 3.0, 3.5),
    ("whole", 1, 12, 14, 3.5, 4.0),
    ("whole", 1, 14, 18, 4.0, 4.25),
    ("whole", 1, 18, 20, 4.25, 4.75),
    ("whole", 1, 20, 24, 4.75, 5.25),
]


def table() -> str:
    lines = ["# Roasting times of a turkey at 325 F (163 C), typed from USDA FSIS, Let's Talk Turkey (UT Extension W 849,"
             " 2019), by data/B1/usda-roasting/fetch.py; mass in lb and kg, time in h",
             "kind,stuffed,m_from_lb,m_to_lb,t_from_h,t_to_h,m_mid_kg,t_mid_h"]
    for kind, st, m0, m1, t0, t1 in ROWS:
        lines.append(f"{kind},{st},{m0},{m1},{t0},{t1},{(m0 + m1) / 2 * LB:.3f},{(t0 + t1) / 2:.3f}")
    return "\n".join(lines) + "\n"


def sha(path: str) -> str:
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def checks():
    assert len(ROWS) == 12
    for st in (0, 1):
        whole = [r for r in ROWS if r[0] == "whole" and r[1] == st]
        assert all(a[3] == b[2] for a, b in zip(whole, whole[1:])), "the mass ranges join"
        mids = [(r[4] + r[5]) / 2 for r in whole]
        assert all(a < b for a, b in zip(mids, mids[1:])), "a larger turkey takes longer"
    assert abs(16 * LB - 7.257) < 1e-3


def pdf():
    cache = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "usda-roasting")
    os.makedirs(cache, exist_ok=True)
    path = os.path.join(cache, "W849.pdf")
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    print("the leaflet is as before" if sha(path) == PDF_SHA256 else "the leaflet changed; check the table again")


if __name__ == "__main__":
    checks()
    if "--pdf" in sys.argv:
        pdf()
        sys.exit(0)
    if "--check" in sys.argv:
        want = open(os.path.join(HERE, "SHA256SUMS")).read().split()[0]
        assert open(OUT).read() == table(), "the extract differs from the table"
        print("ok" if sha(OUT) == want else "changed: roasting.csv")
        sys.exit(0 if sha(OUT) == want else 1)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, "w").write(table())
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        f.write(f"{sha(OUT)}  extract/roasting.csv\n")
    print(f"{len(ROWS)} rows")
