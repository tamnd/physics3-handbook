"""Q1, Chapter 8, fig:bhr-solar-lines. H-alpha and D2 of sodium in the flux spectrum of the Sun, from the Kitt Peak
flux atlas of Kurucz (2005) in data/A1/solar-spectrum: H-alpha from atlas.csv (boxes 0.01 nm wide), D2 from the window
Na D of windows.csv (step 0.0005 nm), air wavelengths in the frame of the Sun, the flux 1 at the continuum. On each
line the thin curve is a Doppler profile 1 - (1 - F_min) exp(-4 ln 2 (lambda - lambda_min)^2 / w^2) with the depth and
centre of the line and the width w of eq:bhr-doppler-width at 5772 K: v = sqrt(2 k_B T / m) with the masses of H and
Na (CODATA 2022) and the atomic masses of 1H, 1.00782503 u,
and 23Na, 22.98976928 u (AME2020), w = 2 sqrt(ln 2) v lambda / c. The program
checks the depths, the widths at half depth and the ratios that Section 7 and the alt text name.
"""

import csv
import math
import os

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels of the solar flux divided by the continuum against the wavelength. Panel a, H alpha, from 655.5 to"
       " 657.1 nm: a dip with its bottom at 0.18 near 656.28 nm and wide sloping sides that reach about 0.9 half a "
       "nanometre from the centre. A thin narrow dip of the same depth, much narrower, is drawn on its centre. Panel "
       "b, sodium D2, from 588.9 to 589.1 nm: a dip with its bottom at 0.045 near 588.995 nm and steep sides. A thin "
       "dip of the same depth is drawn on it, about eight times narrower.")

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "A1", "solar-spectrum", "extract")


def read(name: str) -> list[dict]:
    with open(os.path.join(SRC, name + ".csv")) as f:
        return list(csv.DictReader(ln for ln in f if not ln.startswith("#")))


HA = [(float(r["wl_air_nm"]), float(r["residual_flux"])) for r in read("atlas")
      if 655.5 <= float(r["wl_air_nm"]) <= 657.1]
D2 = [(float(r["wl_air_nm"]), float(r["residual_flux"])) for r in read("windows")
      if r["window"] == "Na D" and 588.9 <= float(r["wl_air_nm"]) <= 589.1]
K_B, U, C = 1.380649e-23, 1.66053906892e-27, 299792458.0
T = 5772.0


def doppler(lam: float, mass_u: float) -> float:
    v = math.sqrt(2 * K_B * T / (mass_u * U))
    return 2 * math.sqrt(math.log(2)) * v / C * lam


def fwhm(data) -> float:
    """The full width of a dip at half its depth, by linear interpolation between the samples."""
    i0 = min(range(len(data)), key=lambda i: data[i][1])
    half = (1 + data[i0][1]) / 2
    j = i0
    while data[j][1] < half:
        j -= 1
    left = data[j][0] + (half - data[j][1]) * (data[j + 1][0] - data[j][0]) / (data[j + 1][1] - data[j][1])
    k = i0
    while data[k][1] < half:
        k += 1
    right = data[k - 1][0] + (half - data[k - 1][1]) * (data[k][0] - data[k - 1][0]) / (data[k][1] - data[k - 1][1])
    return right - left


MIN_HA, MIN_D2 = min(HA, key=lambda p: p[1]), min(D2, key=lambda p: p[1])
W_HA, W_D2 = doppler(MIN_HA[0], 1.00782503), doppler(MIN_D2[0], 22.98976928)
assert f"{MIN_HA[1]:.2f}" == "0.18" and f"{MIN_HA[0]:.2f}" == "656.28"
assert f"{MIN_D2[1]:.3f}" == "0.045" and f"{MIN_D2[0]:.3f}" == "588.995"
assert f"{W_HA:.4f}" == "0.0356" and f"{W_D2:.4f}" == "0.0067"
assert f"{fwhm(HA):.2f}" == "0.14" and f"{fwhm(D2):.4f}" == "0.0549"
assert f"{fwhm(HA) / W_HA:.1f}" == "3.9" and f"{fwhm(D2) / W_D2:.1f}" == "8.2"
assert all(0.88 < f < 0.93 for lam, f in HA if abs(abs(lam - MIN_HA[0]) - 0.5) < 0.005)


def panel(c, data, lo, hi, ticks, cmin, w):
    g = ph.Frame(c, (lo, hi), (0, 1.1), box=(0, 0, 4.4, 2.6))
    g.axes(r"\lambda", r"F/F_\mathrm{c}", "nm", "", xticks=ticks, yticks=[0, 0.5, 1], grid=False, over=(0.3, 0.3))
    c.curve([g(x, y) for x, y in data], color="ink", width=style.CURVE)
    x0, f0 = cmin
    g.curve(lambda x: 1 - (1 - f0) * math.exp(-4 * math.log(2) * (x - x0) ** 2 / w ** 2), max(lo, x0 - 3 * w),
            min(hi, x0 + 3 * w), color="accent", width=style.CTRL, n=300)
    return g


@figure("q1-08-solar-lines", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def solar_lines(a, b):
    panel(a, HA, 655.5, 657.1, [655.5, 656.0, 656.5, 657.0], MIN_HA, W_HA)
    a.caption = r"H$\alpha$"
    panel(b, D2, 588.9, 589.1, [588.9, 589.0, 589.1], MIN_D2, W_D2)
    b.caption = "D2"
