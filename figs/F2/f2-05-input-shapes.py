"""F2, Chapter 5, fig:bdg-input-shapes. The distributions assigned to four inputs of the pendulum, with the band
of plus or minus one standard uncertainty about the estimate shaded.

(a) ell: the two rounded ends and the class of the tape, three rectangles of half-width 0.5 mm, convolved on a grid
of 0.001 mm; the result has u = 0.500 mm. (b) d before the pencil: a rectangle of 20 mm, u = 5.77 mm. (c) T: a
normal curve about the mean 1.800226 s of the simulated runs (seed 20261301), u = 0.1225 ms. (d) theta_0: a rectangle
from 0.110 rad to 0.130 rad, u = 0.0058 rad. The asserts check the four values of u that the caption prints.
"""

import math

import numpy as np

from _f2_05 import R3, TBAR, U_D_BEFORE, U_ELL, U_T

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

DX = 0.001
_x = np.arange(-0.5, 0.5 + DX / 2, DX)
_r = np.ones_like(_x) / (len(_x) * DX)
CONV = np.convolve(np.convolve(_r, _r), _r) * DX * DX
XC = np.arange(len(CONV)) * DX - 1.5
SD_ELL = math.sqrt(float(np.sum(XC ** 2 * CONV) * DX))
assert round(SD_ELL, 3) == 0.500 and round(U_ELL * 1e3, 3) == 0.500
assert round(U_D_BEFORE * 1e3, 2) == 5.77 and round(20 / math.sqrt(12), 2) == 5.77
assert round(U_T * 1e3, 4) == 0.1225 and round(0.020 / math.sqrt(12), 4) == 0.0058 and round(TBAR, 6) == 1.800226

ALT = ("Four small plots, each a curve or a rectangle over a horizontal axis, with a vertical line at the estimate "
       "and a shaded band of plus or minus u about it. (a) The length of the thread in millimetres, 702 to 706: a "
       "rounded bell that ends at 702.5 and 705.5 mm, with u = 0.500 mm. (b) The distance d in millimetres, 85 to "
       "115: a rectangle from 90 to 110 mm, with u = 5.77 mm. (c) The period in seconds, 1.7998 to 1.8006: a "
       "normal curve centred near 1.8002, with u = 0.1225 ms. (d) The amplitude in radians, 0.10 to 0.14: a "
       "rectangle from 0.110 to 0.130, with u = 0.0058 rad.")


def panel(c, xr, xs, ys, est, u, sym, unit, ticks, ulab, tlabs=None):
    ymax = max(ys) * 1.25
    f = ph.Frame(c, xr, (0, ymax), box=(0, 0, 2.0, 0.85))
    f.axes(sym, "", unit, "", xticks=ticks, yticks=[], grid=False, over=0.12, xticklabels=tlabs)
    xs, ys = np.asarray(xs), np.asarray(ys)
    m = (xs >= est - u) & (xs <= est + u)
    lo, hi = float(np.interp(est - u, xs, ys)), float(np.interp(est + u, xs, ys))
    band = [f(est - u, 0), f(est - u, lo)] + [f(x, y) for x, y in zip(xs[m], ys[m])] + [f(est + u, hi), f(est + u, 0)]
    c.polygon(band, color=None, width=style.CTRL, fill=tint("accent", 0.7))
    c.path([f(x, y) for x, y in zip(xs, ys)], color="accent", width=style.CURVE)
    c.segment(f(est, 0), f(est, max(ys)), color="ink", width=style.CTRL, dash="dashed")
    c.label(f(xr[1], ymax), ulab, pos="below left", gap=0)


def rect(a, b, n=4):
    h = 1 / (b - a)
    return [a, a, b, b], [0, h, h, 0]


@figure("f2-05-input-shapes", size=(FULL, 3.2), panels=4, cols=2, share=False, alt=ALT)
def shapes(a, b, c, d):
    panel(a, (702, 706), 704 + XC, CONV, 704.0, SD_ELL, r"\ell", "mm", [702, 703, 704, 705, 706],
          r"u = 0.500\ \mathrm{mm}")
    a.caption = "the length of the thread"
    xs, ys = rect(90, 110)
    panel(b, (85, 115), [85] + xs + [115], [0] + ys + [0], 100, U_D_BEFORE * 1e3, "d", "mm", [85, 95, 105, 115],
          r"u = 5.77\ \mathrm{mm}")
    b.caption = "the distance to the centre of mass"
    t = np.linspace(1.7998, 1.8006, 401)
    g = np.exp(-0.5 * ((t - TBAR) / U_T) ** 2) / (U_T * math.sqrt(2 * math.pi))
    panel(c, (1.7998, 1.8006), t, g, TBAR, U_T, "T", "s", [1.7998, 1.8002, 1.8006], r"u = 0.1225\ \mathrm{ms}",
          tlabs=["1.7998", "1.8002", "1.8006"])
    c.caption = "the period"
    xs, ys = rect(0.110, 0.130)
    panel(d, (0.10, 0.14), [0.10] + xs + [0.14], [0] + ys + [0], 0.120, 0.010 / R3, r"\theta_0", "rad",
          [0.10, 0.11, 0.12, 0.13, 0.14], r"u = 0.0058\ \mathrm{rad}",
          tlabs=["0.10", "0.11", "0.12", "0.13", "0.14"])
    d.caption = "the amplitude"
