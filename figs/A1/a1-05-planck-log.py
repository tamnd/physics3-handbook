"""A1, Chapter 5, fig:spc-planck-log. The same three curves as fig:spc-planck-linear, pi B_lambda (eq:spc-planck) at
3000, 5800 and 10 000 K, in W m^-2 nm^-1, on log scales of both the wavelength, from 100 nm to 100 um, and the power,
from 10^-4 to 10^7. The curves have one shape, shifted to the left and up as T grows; they never cross. The dots mark
the peaks at b/T. On the long side each falls as 1/lambda^4 (checked below at 100 um). The band of visible light,
400 to 700 nm, is shaded.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

import _a1_05 as s

TS = (3000.0, 5800.0, 10000.0)
COLS = ("series2", "series1", "series3")
U = 1e9                                     # W m^-2 m^-1 in one W m^-2 nm^-1


def lpib(x: float, t: float) -> float:
    """log10 of pi B_lambda in W m^-2 nm^-1 at the wavelength 10^x nm."""
    return math.log10(s.exitance(10 ** x * 1e-9, t) / U)


XR, YR = (2.0, 5.0), (-4.0, 7.0)
# the long tail falls as lambda^-4: the local slope at 100 um is close to -4
for t in TS:
    slope = (lpib(5.0, t) - lpib(4.9, t)) / 0.1
    assert -4.2 < slope < -3.9, slope
# the curves never cross: the hotter is higher at every wavelength
assert all(lpib(x / 10, 3000) < lpib(x / 10, 5800) < lpib(x / 10, 10000) for x in range(20, 51))

ALT = ("A plot on log scales of the power that one square metre of a black body sends out per nanometre, from 10 to "
       "the minus 4 to 10 to the 7 watts per square metre per nanometre, against the wavelength from 100 nanometres "
       "to 100 micrometres. Three humped curves for 3000, 5800 and 10 000 K, named in a key, have the same shape; "
       "the hotter curve lies higher and further to the left, and the curves never cross. Dots mark the peaks. On "
       "the right each curve falls along a straight line. A shaded band marks the visible light.")


@figure("a1-05-planck-log", size=(FULL, 2.7), aspect="auto", alt=ALT)
def planck_log(c):
    f = ph.Frame(c, XR, YR, box=(0, 0, 9.0, 3.5))
    f.axes(r"\lambda", r"\pi B_\lambda", "", r"W\,m^{-2}\,nm^{-1}", xticks=[2, 3, 4, 5],
           xticklabels=[r"100\ \mathrm{nm}", r"1\ \mu\mathrm{m}", r"10\ \mu\mathrm{m}", r"100\ \mu\mathrm{m}"],
           yticks=[-4, -2, 0, 2, 4, 6], yticklabels=[r"10^{-4}", r"10^{-2}", "1", r"10^{2}", r"10^{4}", r"10^{6}"])
    for d in range(2, 5):
        for m in range(2, 10):
            c.tick(f(d + math.log10(m), YR[0]), (0, 1), length=1.8)
    c.region([f(math.log10(400), YR[0]), f(math.log10(700), YR[0]), f(math.log10(700), YR[1]),
              f(math.log10(400), YR[1])], color="series3", k=0.85)
    c.text(f(math.log10(530), YR[1]), "visible", pos="below", size="footnotesize")
    for t, col in zip(TS, COLS):
        x0 = 2.0
        while lpib(x0, t) < YR[0]:
            x0 += 0.01
        f.curve(lambda x, t=t: lpib(x, t), x0, 5.0, color=col, n=500)
        lp = s.peak_nm(t)
        c.point(f(math.log10(lp), lpib(math.log10(lp), t)), color=col, r=1.8)
    for i, (t, col) in enumerate(zip(reversed(TS), reversed(COLS))):
        y = 6.2 - 0.95 * i
        c.segment(f(4.15, y), f(4.3, y), color=col, width=style.VECTOR)
        c.label(f(4.32, y), rf"{t:.0f}\ \mathrm{{K}}", pos="right", size="footnotesize", color=col)
