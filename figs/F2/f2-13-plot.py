"""F2, Chapter 13, fig:rpt-plot. A fitted line drawn as a report should draw it, simulated readings.

(a) The three means of Part B of lab:sys-corrections with bars of +- u, the weighted line t = a + b h_p, and the band
of +- u of the line from eq:lsq-band, which is narrowest at PL_HMIN. (b) The residuals in units of u, with dashed
lines at +- 1.
"""

import numpy as np

from _f2_13 import PL_A, PL_B, PL_CHI2, PL_H, PL_HMIN, PL_M, PL_RES, PL_UM, pl_band

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

assert f"{PL_HMIN:.3f}" == "0.542" and f"{1e3 * pl_band(PL_HMIN):.3f}" == "0.365"
assert [f"{r:.2f}" for r in PL_RES] == ["-0.31", "0.52", "-0.27"] and f"{PL_CHI2:.2f}" == "0.44"

ALT = ("Two stacked plots against the height of the phone in metres, from 0 to 1. (a) Time in milliseconds, marked "
       "445, 450 and 455: three dots with short bars near 447, 451 and 454 at the heights 0, 0.5 and 1, a rising "
       "straight line through them, and a shaded band about the line, widest at the two ends and narrowest near 0.54. "
       "(b) Residuals z i, marked -1, 0 and 1: three dots near -0.3, 0.5 and -0.3, with dashed horizontal lines at -1 "
       "and 1 and a thin line at 0.")


def line(h):
    return 1e3 * (PL_A + PL_B * h)


@figure("f2-13-plot", size=(FULL, 3.0), aspect="auto", alt=ALT)
def plot(c):
    xr = (-0.1, 1.15)
    fa = ph.Frame(c, xr, (444, 457), box=(0, 0.95, 4.0, 2.65))
    fa.axes("", r"\bar{t}", "", r"\mathrm{ms}", xticks=(0, 0.5, 1.0),
            yticks=(445, 450, 455), grid=False, over=0.1, xticklabels=("", "", ""))
    hs = np.linspace(-0.05, 1.08, 121)
    up = [fa(h, line(h) + 1e3 * pl_band(h)) for h in hs]
    dn = [fa(h, line(h) - 1e3 * pl_band(h)) for h in hs[::-1]]
    c.region(up + dn, color="accent")
    fa.curve(line, -0.05, 1.08, color="accent", width=style.CURVE)
    fa.errorbars(PL_H, 1e3 * np.asarray(PL_M), yerr=1e3 * np.asarray(PL_UM))
    c.label(fa(0.0, 456), r"\text{(a)}", pos="right")
    fb = ph.Frame(c, xr, (-1.5, 1.5), box=(0, 0, 4.0, 0.65))
    fb.axes(r"h_\mathrm{p}", r"z_i", r"\mathrm{m}", "", xticks=(0, 0.5, 1.0), yticks=(-1, 0, 1), grid=False,
            over=0.1)
    for v in (-1, 1):
        c.segment(fb(xr[0], v), fb(1.08, v), color="muted", width=style.CTRL, dash="dashed")
    c.segment(fb(xr[0], 0), fb(1.08, 0), color="muted", width=style.CONSTR)
    for h, r in zip(PL_H, PL_RES):
        fb.point(h, r, color="ink", r=1.8)
    c.label(fb(0.0, 1.45), r"\text{(b)}", pos="right")
