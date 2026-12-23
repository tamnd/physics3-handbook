"""Fetch the binned TT power spectrum of the cosmic microwave background from Planck 2018, for A1 Chapter 12.

Source: the file COM_PowerSpect_CMB-TT-binned_R3.01.txt of the Planck Legacy Archive (PLA) of ESA,
https://pla.esac.esa.int/pla/aio/product-action?COSMOLOGY.FILE_ID=COM_PowerSpect_CMB-TT-binned_R3.01.txt
(the same file, byte for byte, is on the IRSA mirror of NASA/IPAC,
https://irsa.ipac.caltech.edu/data/Planck/release_3/ancillary-data/cosmoparams/COM_PowerSpect_CMB-TT-binned_R3.01.txt,
which the script uses if the PLA does not answer). It is the spectrum of Planck Collaboration, "Planck 2018 results.
V. CMB power spectra and likelihoods", Astron. Astrophys. 641, A5 (2020) (planck2020v), Figure 1 there, binned in
bins of 30 multipoles from l = 30 up (the points below l = 30 are in another file, not used here). Fetched on
2026-12-23: 7143 bytes, SHA-256 ed2b8b51b033e668e661f6cf4eb7705f15bcaf358189dfc4a4481cc7020130cd (the script
checks it).

The columns of the file (from its header line "# l Dl -dDl +dDl BestFit"):
1. l, the mean multipole of the bin;
2. D_l = l (l + 1) C_l / (2 pi), in microkelvin squared (uK^2), the measured value;
3. and 4. the lower and upper 1-sigma errors of D_l, in uK^2 (equal in this file);
5. D_l of the best-fit LCDM model of Planck 2018, in uK^2, at the same l.

The checks (the script stops if one fails):
- 83 rows of five numbers, l from 47.7 to 2499.0, in steps of about 30
  (24.5 before the last bin, which ends at l = 2508); the two error columns are equal.
- The largest D_l of the file is in the bin at l = 225.2 (5793 uK^2, error 87 uK^2).
- The first peak: the vertex of the parabola through the three largest neighbouring bins is at l = 223 for the
  data and l = 221 for the best fit; the script asserts that both lie between 200 and 240. An angle on the sky of
  about 180 degrees / l, or 0.8 degree, goes with l = 220 (the "about one degree" of the text).

What the script writes: extract/planck-tt-binned.csv, with the columns ell, Dl_uK2, sigma_uK2, bestfit_uK2 (all 83
rows; sigma is the 1-sigma error, columns 3 and 4 being equal), and SHA256SUMS on the first run (later runs compare
the extract with it).

Run: python3 -I fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/planck-tt.
"""
import csv
import hashlib
import os
import socket
import sys
import time
import urllib.error
import urllib.request

NAME = "COM_PowerSpect_CMB-TT-binned_R3.01.txt"
URLS = ["https://pla.esac.esa.int/pla/aio/product-action?COSMOLOGY.FILE_ID=" + NAME,
        "https://irsa.ipac.caltech.edu/data/Planck/release_3/ancillary-data/cosmoparams/" + NAME]
SHA = "ed2b8b51b033e668e661f6cf4eb7705f15bcaf358189dfc4a4481cc7020130cd"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "planck-tt")
OUT = os.path.join(HERE, "extract", "planck-tt-binned.csv")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}

_getaddrinfo = socket.getaddrinfo
socket.getaddrinfo = lambda *a, **k: sorted(_getaddrinfo(*a, **k), key=lambda x: x[0] != socket.AF_INET)


def download() -> bytes:
    for url in URLS:
        for attempt in range(3):
            try:
                with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180) as r:
                    data = r.read()
                if hashlib.sha256(data).hexdigest() == SHA:
                    return data
                break
            except (urllib.error.HTTPError, OSError):
                time.sleep(5 * (attempt + 1))
    sys.exit(f"{NAME}: no copy with SHA-256 {SHA}; check the PLA and IRSA")


def vertex(rows, col):
    """The l of the vertex of the parabola through the largest value of column col and its two neighbours."""
    i = max(range(1, len(rows) - 1), key=lambda j: rows[j][col])
    (l0, y0), (l1, y1), (l2, y2) = [(rows[j][0], rows[j][col]) for j in (i - 1, i, i + 1)]
    h = (l2 - l0) / 2
    assert abs(l1 - l0 - h) < 0.5 and abs(l2 - l1 - h) < 0.5, (l0, l1, l2)
    return l1 + h * (y0 - y2) / (2 * (y0 - 2 * y1 + y2))


def main():
    os.makedirs(RAW, exist_ok=True)
    path = os.path.join(RAW, NAME)
    if not os.path.exists(path):
        data = download()
        with open(path, "wb") as f:
            f.write(data)
    data = open(path, "rb").read()
    got = hashlib.sha256(data).hexdigest()
    if got != SHA:
        sys.exit(f"{NAME}: SHA-256 {got}, expected {SHA}; check the file of the PLA")
    text = data.decode("ascii")
    assert text.splitlines()[0].split() == ["#", "l", "Dl", "-dDl", "+dDl", "BestFit"], text.splitlines()[0]
    num = [[float(v) for v in ln.split()] for ln in text.splitlines() if ln.strip() and not ln.startswith("#")]
    assert len(num) == 83 and all(len(r) == 5 for r in num), len(num)
    assert abs(num[0][0] - 47.71) < 0.01 and abs(num[-1][0] - 2499.02) < 0.01, (num[0][0], num[-1][0])
    assert all(20 < b[0] - a[0] < 35 for a, b in zip(num, num[1:]))
    assert all(r[2] == r[3] > 0 for r in num)
    top = max(num, key=lambda r: r[1])
    assert abs(top[0] - 225.16) < 0.01 and abs(top[1] - 5793.4) < 0.1 and abs(top[2] - 87.13) < 0.01, top
    peak_data, peak_fit = vertex(num, 1), vertex(num, 4)
    assert 200 < peak_data < 240 and 200 < peak_fit < 240, (peak_data, peak_fit)
    assert abs(peak_data - 223.3) < 0.1 and abs(peak_fit - 220.8) < 0.1, (peak_data, peak_fit)

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="") as f:
        f.write("# Planck 2018 binned TT power spectrum D_l in uK^2 (planck2020v; PLA " + NAME +
                "), by data/A1/planck-tt/fetch.py\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["ell", "Dl_uK2", "sigma_uK2", "bestfit_uK2"])
        for ln in text.splitlines():
            if ln.strip() and not ln.startswith("#"):
                v = ln.split()
                w.writerow([v[0], v[1], v[2], v[4]])
    digest = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(sums):
        old = open(sums).read().split()[0]
        print("the extract is as before" if old == digest else
              f"the extract changed: SHA-256 {digest}, before {old}; check the file of the PLA")
    else:
        with open(sums, "w") as f:
            f.write(f"{digest}  extract/planck-tt-binned.csv\n")
    print(f"{len(num)} bins, l from {num[0][0]:.1f} to {num[-1][0]:.1f}; largest D_l {top[1]:.0f} +- {top[2]:.0f}"
          f" uK^2 at l = {top[0]:.1f}; first peak (parabola) at l = {peak_data:.1f} (data), {peak_fit:.1f} (best fit)")


if __name__ == "__main__":
    main()
