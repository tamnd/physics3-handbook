"""F2, Chapter 9, fig:lsq-opening. The phone pendulum at six lengths and its straight line (_f2_09, chapter opening).

(a) The simulated squares of the period PE_T2 against the lengths PE_L, with bars of PE_UEFF (smaller than the dots),
the line of the fit F of the chapter from L = 0 to 1.6 m, and a grey band of +-F.u_at(L) about it at its true width,
thinner than the line. The line meets the axis L = 0 at F.A > 0. (b) The residuals in units of their standard
uncertainties, PE_NRES = F.res / PE_UEFF, in a grey band from -1 to 1. The asserts check the numbers of the caption:
the bars are smaller than the dots, the intercept is above zero and no residual is larger than 1.
"""

import numpy as np

from _f2_09 import PE_L, PE_NRES, PE_T2, PE_UEFF, F

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

X1, Y1 = 1.6, 7.0
BOX = (0, 0, 2.2, 2.0)
assert F.A > 0 and max(abs(v) for v in PE_NRES) < 1 and f"{max(PE_NRES):.3f}" == "0.961"
assert max(PE_UEFF) / Y1 * BOX[3] * 72 < 1.8      # the half-bar in pt is smaller than the dot of radius 1.8 pt
assert max(F.u_at(x) for x in (0, X1)) / Y1 * BOX[3] * 72 < 0.6      # the band is thinner than the line
assert (f"{F.A:.3f}", f"{F.at(X1):.2f}", f"{PE_T2[0]:.2f}", f"{PE_T2[-1]:.2f}") == ("0.327", "6.76", "1.53", "6.36")
assert [f"{v:.2f}" for v in PE_NRES] == ["-0.64", "0.96", "0.24", "-0.17", "0.17", "-0.36"]

ALT = ("Two panels. (a) A plot of T^2 in s^2, from 0 to 7, against L in m, from 0 to 1.6. Six dots at L = 0.30, "
       "0.54, 0.78, 1.02, 1.26 and 1.50 m, from T^2 = 1.53 to 6.36 s^2, lie on a straight line that starts at "
       "0.327 s^2 at L = 0 and rises to 6.76 s^2 at L = 1.6 m. The error bars and the grey band about the line are "
       "thinner than the dots and the line. The word simulated stands in the lower right corner. (b) The residuals "
       "d/u of the six points, from -1.5 to 1.5, against L, inside a grey band from -1 to 1 about a dashed zero "
       "line: -0.64, 0.96, 0.24, -0.17, 0.17 and -0.36.")


def plot(c):
    f = ph.Frame(c, (0, X1), (0, Y1), box=BOX)
    f.axes("L", "T^2", "m", "s^2", xticks=(0, 0.4, 0.8, 1.2, 1.6), yticks=(0, 2, 4, 6), grid=False, over=0.12)
    xs = np.linspace(0, X1, 81)
    band = [f(x, F.at(x) + F.u_at(x)) for x in xs] + [f(x, F.at(x) - F.u_at(x)) for x in xs[::-1]]
    c.polygon(band, color=None, fill=tint("muted", 0.5))
    f.curve(F.at, 0, X1, color="accent")
    f.errorbars(PE_L, PE_T2, yerr=PE_UEFF, color="ink", r=1.8, cap=3.0)
    c.label(f(X1, 0.3), r"\text{simulated}", pos="above left", gap=0, color="muted")


def residuals(c):
    f = ph.Frame(c, (0, X1), (-1.5, 1.5), box=BOX)
    c.region([f(0, -1), f(X1, -1), f(X1, 1), f(0, 1)], color="muted")
    c.segment(f(0, 0), f(X1, 0), color="muted", width=style.CTRL, dash="dashed")
    f.axes("L", "d/u", "m", "", xticks=(0, 0.4, 0.8, 1.2, 1.6), yticks=(-1.5, -1, 0, 1, 1.5),
           yticklabels=["", "-1", "0", "1", ""], grid=False, over=0.12)
    for x, v in zip(PE_L, PE_NRES):
        f.point(x, v, color="accent", r=1.9)


@figure("f2-09-opening", size=(FULL, 2.5), panels=2, share=False, ratios=(1, 1), alt=ALT)
def opening(a, b):
    plot(a)
    residuals(b)
