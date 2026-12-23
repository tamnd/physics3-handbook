"""Write Table I of Harvard College Observatory Circular 173 (1912), "Periods of 25 variable stars in the Small
Magellanic Cloud", the statement prepared by Henrietta S. Leavitt and signed by Edward C. Pickering on March 3,
1912, for the data lab of A1 Chapter 11.

No machine-readable copy of the table was found: VizieR has no catalogue of it (a search on 2026-12-23 gave
"Table or Catalog not found"). So the table was read by eye from the scan of the circular in the NASA Astrophysics
Data System (bibcode 1912HarCi.173....1L), and typed into this file (TABLE below). Each row was read twice, the
second time against a scan rendered at 600 dpi.

Source, fetched on 2026-12-23: https://articles.adsabs.harvard.edu/pdf/1912HarCi.173....1L (3 pages, the table on
page 2). The script downloads the scan again, checks its SHA-256 (the scan is the source of the transcription; the
script does not read numbers from it), and writes extract/leavitt1912.csv from TABLE.

Columns of Table I, as the text of page 1 describes them: the Harvard number (H.), the photographic magnitude at
maximum and at minimum "as read from the light curve", the epoch "expressed in days following J.D. 2,410,000", the
period in days, and the residuals of the maximum and of the minimum from the straight lines of Leavitt's Figure 2
(Res. M. and Res. m.). The Harvard numbers in italics mark the stars whose period "has not been published
hitherto"; the column `new` is 1 for them.

Run: python fetch.py  (standard library only; the cache is $XDG_CACHE_HOME/physics3/leavitt1912)
"""
import csv
import hashlib
import os
import socket
import sys
import time
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "leavitt1912")
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}
URL = "https://articles.adsabs.harvard.edu/pdf/1912HarCi.173....1L"
SHA = "12529028ab6bde5983054547c4062a8832c4e570a7ed9cf14b22042139f3ff4d"

# H, italic (period new in 1912), max, min, epoch (d after JD 2410000), period (d), Res. M., Res. m.
# The printed "+C.2" (residual m of H 1742) is read as +0.2. The epochs "4." and "97." are printed so.
TABLE = """
1505 0 14.8 16.1 0.02 1.25336 -0.6 -0.5
1436 0 14.8 16.4 0.02 1.6637 -0.3 +0.1
1446 0 14.8 16.4 1.38 1.7620 -0.3 +0.1
1506 0 15.1 16.3 1.08 1.87502 +0.1 +0.1
1413 1 14.7 15.6 0.35 2.17352 -0.2 -0.5
1460 1 14.4 15.7 0.00 2.913 -0.3 -0.1
1422 1 14.7 15.9 0.6 3.501 +0.2 +0.2
842 0 14.6 16.1 2.61 4.2897 +0.3 +0.6
1425 0 14.3 15.3 2.8 4.547 0.0 -0.1
1742 0 14.3 15.5 0.95 4.9866 +0.1 +0.2
1646 0 14.4 15.4 4.30 5.311 +0.3 +0.1
1649 0 14.3 15.2 5.05 5.323 +0.2 -0.1
1492 1 13.8 14.8 0.6 6.2926 -0.2 -0.4
1400 0 14.1 14.8 4.0 6.650 +0.2 -0.3
1355 1 14.0 14.8 4.8 7.483 +0.2 -0.2
1374 0 13.9 15.2 6.0 8.397 +0.2 -0.3
818 0 13.6 14.7 4.0 10.336 0.0 0.0
1610 1 13.4 14.6 11.0 11.645 0.0 0.0
1365 1 13.8 14.8 9.6 12.417 +0.4 +0.2
1351 1 13.4 14.4 4.0 13.08 +0.1 -0.1
827 0 13.4 14.3 11.6 13.47 +0.1 -0.2
822 1 13.0 14.6 13.0 16.75 -0.1 +0.3
823 0 12.2 14.1 2.9 31.94 -0.3 +0.4
824 0 11.4 12.8 4. 65.8 -0.4 -0.2
821 0 11.2 12.1 97. 127.0 -0.1 -0.4
"""
COLS = ["harvard", "new", "mag_max", "mag_min", "epoch_d", "period_d", "res_max", "res_min"]

# Where IPv6 does not work, urllib waits for its time-out before it tries IPv4. So try IPv4 first.
_getaddrinfo = socket.getaddrinfo
socket.getaddrinfo = lambda *a, **k: sorted(_getaddrinfo(*a, **k), key=lambda x: x[0] != socket.AF_INET)


def download(url: str) -> bytes:
    for attempt in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
                return r.read()
        except (urllib.error.HTTPError, OSError):
            if attempt == 4:
                raise
        time.sleep(5 * (attempt + 1))
    raise OSError(url)


def main() -> None:
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(EXTRACT, exist_ok=True)
    path = os.path.join(RAW, "1912HarCi.173....1L.pdf")
    if not os.path.exists(path):
        with open(path, "wb") as f:
            f.write(download(URL))
    got = hashlib.sha256(open(path, "rb").read()).hexdigest()
    if got != SHA:
        sys.exit(f"the scan has SHA-256 {got}, expected {SHA}")
    print("the scan of Circular 173: SHA-256 checked")
    rows = [line.split() for line in TABLE.strip().splitlines()]
    if len(rows) != 25 or any(len(r) != 8 for r in rows):
        sys.exit("TABLE must have 25 rows of 8 fields")
    periods = [float(r[5]) for r in rows]
    if periods != sorted(periods):
        sys.exit("Table I is in the order of the period")
    if sum(int(r[1]) for r in rows) != 9:
        sys.exit("nine Harvard numbers are in italics")
    for r in rows:
        if not float(r[2]) < float(r[3]):
            sys.exit(f"H {r[0]}: the maximum must be brighter than the minimum")
    name = "leavitt1912.csv"
    with open(os.path.join(EXTRACT, name), "w", newline="") as fh:
        fh.write("# Leavitt (1912), Harvard College Observatory Circular 173, Table I, transcribed from the ADS scan "
                 "1912HarCi.173....1L; photographic magnitudes; epoch in days after JD 2410000\n")
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(COLS)
        w.writerows(rows)
    print(f"{name}: {len(rows)} rows, periods {periods[0]} to {periods[-1]} d")
    sums = os.path.join(HERE, "SHA256SUMS")
    new = f"{hashlib.sha256(open(os.path.join(EXTRACT, name), 'rb').read()).hexdigest()}  extract/{name}\n"
    if os.path.exists(sums):
        old = open(sums).read()
        print("the extract is as before" if old == new else f"a checksum changed:\nnow\n{new}before\n{old}")
    else:
        with open(sums, "w") as fh:
            fh.write(new)


if __name__ == "__main__":
    main()
