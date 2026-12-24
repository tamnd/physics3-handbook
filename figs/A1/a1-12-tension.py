"""A1, Chapter 12, fig:bbg-tension. The Hubble constant from the early universe and from the nearby one: four
measurements with their 1-sigma (68 %) uncertainties, in km/s/Mpc.

- Planck 2018, from the cosmic microwave background in the flat Lambda-CDM model: 67.4 +- 0.5 (planck2020, abstract).
- DESI 2025, the baryon acoustic oscillations of the second data release with the deuterium of Big Bang
  nucleosynthesis and the acoustic angle theta* of the CMB: 68.51 +- 0.58 (desi2025).
- CCHP 2025, the Chicago-Carnegie Hubble Program, supernovae calibrated with the tip of the red giant branch measured
  by JWST: 70.39 +- 1.22 (stat) +- 1.33 (sys) +- 0.70 (supernovae), drawn with the three added in quadrature, +- 1.94
  (freedman2025, arXiv v3 of 2025-03-17; the published erratum, ApJ 993, 252, was not read).
- SH0ES 2022, supernovae calibrated with Cepheids measured by HST: 73.04 +- 1.04 (riess2022).
The two bands are the Planck and SH0ES values with their 1-sigma widths.

Numbers checked below: the CCHP total 1.94; the gap between SH0ES and Planck, 5.64 km/s/Mpc, is 4.9 times the two
errors added in quadrature (1.15); DESI is 1.4 sigma above Planck; CCHP lies between the bands, 1.2 sigma below SH0ES
and 1.5 sigma above Planck.
"""

import math

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

# label, H0, 1-sigma error
ROWS = [
    ("Planck 2018, CMB", 67.4, 0.5),
    ("DESI 2025, BAO + BBN", 68.51, 0.58),
    ("CCHP 2025, red giants", 70.39, math.sqrt(1.22 ** 2 + 1.33 ** 2 + 0.70 ** 2)),
    ("SH0ES 2022, Cepheids", 73.04, 1.04),
]
PL, SH = ROWS[0], ROWS[3]
VALUE = [r"67.4 \pm 0.5", r"68.51 \pm 0.58", r"70.39 \pm 1.94", r"73.04 \pm 1.04"]


def sigmas(a, b):
    """The gap between two rows in units of their errors added in quadrature."""
    return (b[1] - a[1]) / math.hypot(a[2], b[2])


assert abs(ROWS[2][2] - 1.94) < 0.005, ROWS[2][2]
GAP = SH[1] - PL[1]
assert abs(GAP - 5.64) < 1e-9 and abs(math.hypot(PL[2], SH[2]) - 1.15) < 0.005
assert round(sigmas(PL, SH), 1) == 4.9, sigmas(PL, SH)
assert round(sigmas(PL, ROWS[1]), 1) == 1.4 and round(sigmas(ROWS[2], SH), 1) == 1.2
assert round(sigmas(PL, ROWS[2]), 1) == 1.5, sigmas(PL, ROWS[2])

XR = (64.0, 77.0)
ROW = 0.62                                 # the rows, top to bottom, in cm

ALT = ("A chart of four measurements of the Hubble constant in kilometres per second per megaparsec, on a scale from "
       "64 to 77. From the early universe: Planck 2018, from the cosmic microwave background, 67.4 plus or minus 0.5, "
       "and DESI 2025, from baryon acoustic oscillations, 68.5 plus or minus 0.6. From the nearby universe: CCHP "
       "2025, with red giants, 70.4 plus or minus 1.9, and SH0ES 2022, with Cepheids, 73.0 plus or minus 1.0. Two "
       "bands mark the Planck and SH0ES values; the gap between them is 4.9 standard deviations.")


@figure("a1-12-tension", size=(WIDE, 2.75), aspect="auto", alt=ALT)
def tension(c):
    n = len(ROWS)
    top = (n + 0.2) * ROW
    f = ph.Frame(c, XR, (0, top), box=(3.9, 0, 10.6, top))
    # the x axis only, with its name below the numbers
    c.path([f(XR[0], 0), f(XR[1], 0) + (0.25, 0)], color="ink", width=style.AXIS, arrow="->")
    for t in range(64, 78, 2):
        c.tick(f(t, 0), (0, 1))
        c.label(f(t, 0), f"{t}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label(f(sum(XR) / 2, 0) + (0, -0.3), r"H_0\;(\mathrm{km/s/Mpc})", pos="below", size="footnotesize")
    for (_, h, e), shade in ((PL, tint("accent", 0.8)), (SH, tint("muted", 0.8))):
        c.path([f(h - e, 0), f(h + e, 0), f(h + e, top), f(h - e, top)], closed=True, fill=shade, color=None)
    c.label(f((PL[1] + SH[1]) / 2, top) + (0, 0.08), rf"\text{{gap}}\ {GAP:.2f} = 4.9\,\sigma", pos="above",
            size="footnotesize")
    for i, (name, h, e) in enumerate(ROWS):
        y = (n - i - 0.4) * ROW
        c.text((0.0, f(XR[0], y)[1]), name, pos="right", size="footnotesize", gap=0)
        f.errorbars([h], [y], None, [e], color="ink", r=1.8, cap=2.4, hollow=i >= 2)
        c.label(f(h, y) + (0, 0.1), VALUE[i], pos="above", size="footnotesize")
