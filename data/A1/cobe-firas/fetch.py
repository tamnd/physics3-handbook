"""Fetch the spectrum of the cosmic microwave background measured by FIRAS on COBE, for A1 Chapter 12.

Source: the file firas_monopole_spec_v1.txt of the Legacy Archive for Microwave Background Data Analysis (LAMBDA) of
NASA, https://lambda.gsfc.nasa.gov/product/cobe/firas_monopole_get.html (the description is on
https://lambda.gsfc.nasa.gov/product/cobe/firas_monopole_spect.html). It is Table 4 of D. J. Fixsen, E. S. Cheng,
J. M. Gales, J. C. Mather, R. A. Shafer and E. L. Wright, "The Cosmic Microwave Background Spectrum from the Full
COBE FIRAS Data Set", Astrophys. J. 473, 576 (1996) (fixsen1996), with the spectrum written out as the sum of a
blackbody at 2.725 K (the temperature of Fixsen and Mather, Astrophys. J. 581, 817 (2002), fixsen2002) and the
residual of the table. The header of the file says "v1 : initial release, May 2005". Fetched on 2026-12-23: 2388
bytes, SHA-256 df793c3dca09ebfa7dbc5aa0ec1951daa8884431bc30eff28a710d7516cf50fa (the script checks it).

The same file is in data/Q1/cobe-firas (Q1, Chapters 1 and 3); this copy serves A1 Chapter 12, with the checks
that chapter quotes.

The columns of the file (from its header):
1. the frequency as a wavenumber, in cm^-1 (1/cm); 29.9792458 GHz per 1/cm;
2. the monopole spectrum, the 2.725 K blackbody plus column 3, in MJy/sr (1 MJy/sr = 1e-20 W m^-2 Hz^-1 sr^-1);
3. the residual from the blackbody, in kJy/sr;
4. "spectrum uncertainty (1-sigma)", in kJy/sr; these are the diagonal errors only (Fixsen and others 1996 also
   discuss errors that are correlated from one frequency to the next, which the file does not give);
5. the model of the Galaxy at the Galactic poles that the analysis took away, in kJy/sr.

The checks (the script stops if one fails):
- 43 rows, from 2.27 to 21.33 per cm, five numbers each.
- Column 2 minus the Planck law B_nu(T = 2.725 K), with the SI constants of 2019 (h, k and c exact), is column 3
  to within 10 kJy/sr. (The largest difference is 7.6 kJy/sr, below 0.6 sigma; the file was made with older
  constants.)
- The largest value of column 2 is at 5.45 per cm (383.5 MJy/sr). The Planck law at 2.725 K peaks at
  2.8214 kT/(hc) = 5.344 per cm, or 160.2 GHz.
- The residuals: rms 71.5 kJy/sr over the 43 points and 28.2 kJy/sr over the first 42 (the last point, at 21.33 per
  cm, is -432 +- 282 kJy/sr); chi^2 = sum (residual / sigma)^2 = 45.0 for 43 points.

What the script writes: extract/firas-monopole.csv, with the columns wavenumber_per_cm, intensity_MJy_sr,
residual_kJy_sr, sigma_kJy_sr, galaxy_kJy_sr (all 43 rows, as in the file), and SHA256SUMS on the first run (later
runs compare the extract with it).

Run: python3 -I fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/cobe-firas.
"""
import csv
import hashlib
import math
import os
import socket
import sys
import time
import urllib.error
import urllib.request

URL = "https://lambda.gsfc.nasa.gov/data/cobe/firas/monopole_spec/firas_monopole_spec_v1.txt"
SHA = "df793c3dca09ebfa7dbc5aa0ec1951daa8884431bc30eff28a710d7516cf50fa"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "cobe-firas")
OUT = os.path.join(HERE, "extract", "firas-monopole.csv")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}
H, K, C = 6.62607015e-34, 1.380649e-23, 299792458.0   # SI 2019, exact
T_FILE = 2.725                                        # K, the blackbody of column 2 (fixsen2002)

_getaddrinfo = socket.getaddrinfo
socket.getaddrinfo = lambda *a, **k: sorted(_getaddrinfo(*a, **k), key=lambda x: x[0] != socket.AF_INET)


def download(url: str) -> bytes:
    for attempt in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180) as r:
                return r.read()
        except (urllib.error.HTTPError, OSError):
            if attempt == 4:
                raise
        time.sleep(5 * (attempt + 1))
    raise OSError(url)


def planck_mjy(sigma_cm: float, t: float) -> float:
    """B_nu(T) in MJy/sr at the wavenumber sigma_cm (1/cm)."""
    nu = C * 100 * sigma_cm
    return 2 * H * nu ** 3 / C ** 2 / math.expm1(H * nu / (K * t)) / 1e-20


def main():
    os.makedirs(RAW, exist_ok=True)
    path = os.path.join(RAW, "firas_monopole_spec_v1.txt")
    if not os.path.exists(path):
        data = download(URL)
        with open(path, "wb") as f:
            f.write(data)
    data = open(path, "rb").read()
    got = hashlib.sha256(data).hexdigest()
    if got != SHA:
        sys.exit(f"firas_monopole_spec_v1.txt: SHA-256 {got}, expected {SHA}; check the file of LAMBDA")
    text = data.decode("utf-8")
    assert "Table 4 of Fixsen et al. 1996" in text and "spectrum uncertainty (1-sigma)" in text
    rows = [ln.split() for ln in text.splitlines() if ln.strip() and not ln.startswith("#")]
    assert len(rows) == 43 and all(len(r) == 5 for r in rows), len(rows)
    assert rows[0][0] == "2.27" and rows[-1][0] == "21.33", (rows[0], rows[-1])
    num = [[float(v) for v in r] for r in rows]

    diff = max(abs(1000 * (i - planck_mjy(s, T_FILE)) - res) for s, i, res, _, _ in num)
    assert diff < 10, diff
    top = max(num, key=lambda r: r[1])
    assert top[0] == 5.45 and abs(top[1] - 383.478) < 1e-3, top
    x = 2.821439372                                    # the root of 3 (1 - e^-x) = x
    peak = x * K * T_FILE / (H * C) / 100
    assert abs(peak - 5.344) < 0.001 and abs(peak * C / 1e7 - 160.2) < 0.1, peak
    res = [r[2] for r in num]
    rms43 = math.sqrt(sum(v * v for v in res) / 43)
    rms42 = math.sqrt(sum(v * v for v in res[:42]) / 42)
    chi2 = sum((r[2] / r[3]) ** 2 for r in num)
    assert abs(rms43 - 71.5) < 0.1 and abs(rms42 - 28.2) < 0.1 and abs(chi2 - 45.0) < 0.1, (rms43, rms42, chi2)
    assert num[-1][2:4] == [-432.0, 282.0], num[-1]

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="") as f:
        f.write("# COBE FIRAS monopole spectrum (Fixsen and others 1996, Table 4; NASA LAMBDA"
                " firas_monopole_spec_v1.txt), by data/A1/cobe-firas/fetch.py\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["wavenumber_per_cm", "intensity_MJy_sr", "residual_kJy_sr", "sigma_kJy_sr", "galaxy_kJy_sr"])
        w.writerows(rows)
    digest = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(sums):
        old = open(sums).read().split()[0]
        print("the extract is as before" if old == digest else
              f"the extract changed: SHA-256 {digest}, before {old}; check the file of LAMBDA")
    else:
        with open(sums, "w") as f:
            f.write(f"{digest}  extract/firas-monopole.csv\n")
    print(f"{len(rows)} frequencies, from {rows[0][0]} to {rows[-1][0]} per cm; largest at {top[0]} per cm "
          f"({top[1]} MJy/sr); Planck peak at 2.725 K {peak:.3f} per cm; |column 2 - B - column 3| <= "
          f"{diff:.1f} kJy/sr; residual rms {rms43:.1f} (43) and {rms42:.1f} (42) kJy/sr; chi^2 {chi2:.2f}")


if __name__ == "__main__":
    main()
