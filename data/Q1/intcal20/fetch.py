"""Fetch IntCal20, the radiocarbon calibration curve of the Northern Hemisphere, and write a thinned extract.

Source: the file intcal20.14c at https://intcal.org/curves/intcal20.14c, the curve of P. J. Reimer and others, "The
IntCal20 Northern Hemisphere radiocarbon age calibration curve (0-55 cal kBP)", Radiocarbon 62, 725-757 (2020),
doi:10.1017/RDC.2020.41. Fetched on 2026-12-23.

The file has 11 comment lines and 9501 rows: the calendar age in years before 1950 (cal BP), the radiocarbon age
(14C yr BP) and its standard uncertainty, and Delta 14C (per mil) and its standard uncertainty. The grid is 20 years
from 55000 to 25000 cal BP, 10 years to 15000, 5 years to 5000 and 1 year to 0. The extract keeps every row whose
calendar age is a multiple of 100 years, and every row from 12500 to 13500 cal BP, for the close view of Q1
fig:dcy-intcal. The numbers are kept as printed.

Run: python3 -I fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/intcal20.
"""
import hashlib
import os
import urllib.request

URL = "https://intcal.org/curves/intcal20.14c"
RAW_SHA = "974a66649f2ac8a53e6c99e256b019ac6982f999b12dcf7193162d4c1c09168e"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "intcal20")
OUT = os.path.join(HERE, "extract", "intcal20.csv")


def fetch() -> list[list[str]]:
    path = os.path.join(RAW, "intcal20.14c")
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    data = open(path, "rb").read()
    assert hashlib.sha256(data).hexdigest() == RAW_SHA, "intcal20.14c is not the file of IntCal20"
    rows = [ln.split(",") for ln in data.decode("utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
    assert len(rows) == 9501 and all(len(r) == 5 for r in rows)
    return [[x.strip() for x in r] for r in rows]


def main():
    os.makedirs(RAW, exist_ok=True)
    rows = fetch()
    look = {int(r[0]): r for r in rows}
    assert look[55000] == ["55000", "50100", "1024", "528.5", "193.9"]
    assert look[13000] == ["13000", "11057", "20", "216.6", "3.0"] and look[0] == ["0", "199", "11", "-24.5", "1.4"]
    assert look[13090][1:3] == ["11131", "27"] and look[13095][1:3] == ["11161", "33"]
    keep = [r for r in rows if int(r[0]) % 100 == 0 or 12500 <= int(r[0]) <= 13500]
    keep.sort(key=lambda r: int(r[0]))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="") as f:
        f.write("# IntCal20 (Reimer and others 2020, Radiocarbon 62, 725-757; intcal.org/curves/intcal20.14c), the rows"
                " at multiples of 100 cal yr and all rows from 12500 to 13500 cal BP, by data/Q1/intcal20/fetch.py\n")
        f.write("cal_bp,c14_age,c14_sigma,delta14c,delta14c_sigma\n")
        f.writelines(",".join(r) + "\n" for r in keep)
    digest = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(sums):
        old = open(sums).read().split()[0]
        print("the extract is as before" if old == digest else f"the extract changed: SHA-256 {digest}, before {old}")
    else:
        with open(sums, "w") as f:
            f.write(f"{digest}  extract/intcal20.csv\n")
        print("wrote", OUT, len(keep), "rows")


if __name__ == "__main__":
    main()
