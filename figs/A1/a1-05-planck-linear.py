"""A1, Chapter 5, fig:spc-planck-linear. The power that one square metre of a black body sends out per nanometre of
wavelength, pi B_lambda (eq:spc-planck), at 3000, 5800 and 10 000 K, from 0 to 2000 nm, on linear axes, in
MW m^-2 nm^-1. The visible band, 400 to 700 nm, is a strip of colour along the wavelength axis; the dots mark the
peaks at b/T (eq:spc-wien): 966, 500 and 290 nm.

The program checks the numbers of the caption: the three peaks, and the ratio 412 of the peak of 10 000 K to the peak
of 3000 K, which is (10000/3000)^5.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

import _a1_05 as s

TS = (3000.0, 5800.0, 10000.0)
COLS = ("series2", "series1", "series3")
U = 1e15                                    # W m^-2 m^-1 in one MW m^-2 nm^-1


def pib(nm: float, t: float) -> float:
    """pi B_lambda of a black body at t, in MW m^-2 nm^-1."""
    return s.exitance(max(nm, 20.0) * 1e-9, t) / U


PEAKS = [(s.peak_nm(t), pib(s.peak_nm(t), t)) for t in TS]
assert [round(p[0]) for p in PEAKS] == [966, 500, 290]
assert round(PEAKS[2][1] / PEAKS[0][1]) == 412
assert abs(PEAKS[2][1] - 1.287) < 0.001 and abs(PEAKS[1][1] - 0.0845) < 0.0001

XR, YR = (0.0, 2000.0), (0.0, 1.4)

ALT = ("A plot of the power that one square metre of a black body sends out per nanometre, in megawatts per square "
       "metre per nanometre, from 0 to 1.4, against the wavelength from 0 to 2000 nanometres. A strip of colour "
       "along the axis marks the visible band from 400 to 700 nanometres. The curve for 10 000 K rises steeply to a "
       "peak of about 1.29 at 290 nanometres and falls off slowly. The curve for 5800 K is a low hump with its peak "
       "of about 0.08 at 500 nanometres. The curve for 3000 K stays close to the axis. A key names the three "
       "temperatures, and dots mark the peaks.")


@figure("a1-05-planck-linear", size=(FULL, 2.6), aspect="auto", alt=ALT)
def planck_linear(c):
    f = ph.Frame(c, XR, YR, box=(0, 0, 9.0, 3.4))
    f.axes(r"\lambda", r"\pi B_\lambda", "nm", r"MW\,m^{-2}\,nm^{-1}", xticks=[0, 500, 1000, 1500, 2000],
           yticks=[0, 0.5, 1.0])
    s.colour_strip(c, f, 0.0, 0.045, lo=400, hi=700, step=2.0)
    for t, col in zip(TS, COLS):
        f.curve(lambda x, t=t: pib(x, t), 40, 2000, color=col, n=600)
    for (lp, h), col in zip(PEAKS, COLS):
        c.point(f(lp, h), color=col, r=1.8)
    for i, (t, col) in enumerate(zip(reversed(TS), reversed(COLS))):
        y = 1.25 - 0.16 * i
        c.segment(f(1450, y), f(1560, y), color=col, width=style.VECTOR)
        c.label(f(1580, y), rf"{t:.0f}\ \mathrm{{K}}", pos="right", size="footnotesize", color=col)
