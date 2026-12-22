"""F2, Chapter 6, fig:prp-slopes. The sensitivity coefficients of g = 4 pi^2 L / T^2 (_f2_06) as the slopes of two
slices.

(a) g against L from 0.70 to 0.90 m with T = 1.794 s held: a straight line of slope c_L = 12.27 s^-2. (b) g against
T from 1.70 to 1.90 s with L = 0.800 m held: a falling curve, with its tangent (dashed) of slope c_T = -10.94 m/s^3 at
T = 1.794 s. In each panel the band of +-u of the input (u(L) = 2 mm, u(T) = 2 ms) rises from the axis to the line,
and the band of g it gives, +-0.0245 and +-0.0219 m/s^2, runs across to the g axis. The asserts check the printed
slopes and the widths of the bands of g.
"""

import numpy as np

from _f2_06 import C_L, C_T, G, L, PI, T, U_L, U_T, UL_G, UT_G

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

assert f"{C_L:.2f}" == "12.27" and f"{C_T:.2f}" == "-10.94" and f"{T:.3f}" == "1.794" and f"{L:.3f}" == "0.800"
assert abs(C_L * U_L - UL_G) < 1e-12 and abs(abs(C_T) * U_T - UT_G) < 1e-12

ALT = ("Two graphs of g in metres per second squared. (a) g against L from 0.70 to 0.90 m: a rising straight line "
       "labelled c_L = 12.27 s^-2, with a dot at L = 0.800. A thin grey band around 0.800 rises from the L axis "
       "to the line, and a thin shaded band runs from the line across to the g axis. (b) g against T from 1.70 to "
       "1.90 s: a falling, slightly bent curve with a dashed tangent at T = 1.794, labelled c_T = -10.94 m/s^3, and "
       "the same pair of thin bands at the dot.")

SLICES = (
    (lambda x: 4 * PI ** 2 * x / T ** 2, L, U_L, C_L, (0.70, 0.90), (8.5, 11.1), (0.7, 0.8, 0.9), "L", "m",
     rf"c_L = {C_L:.2f}\ \mathrm{{s^{{-2}}}}", "the length", "left"),
    (lambda t: 4 * PI ** 2 * L / t ** 2, T, U_T, C_T, (1.70, 1.90), (8.5, 11.1), (1.7, 1.8, 1.9), "T", "s",
     rf"c_T = {C_T:.2f}\ \mathrm{{m/s^3}}", "the period", "right"),
)


@figure("f2-06-slopes", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def slopes(a, b):
    for c, (fn, x0, u, m, xr, yr, xt, name, unit, lab, cap, side) in zip((a, b), SLICES):
        f = ph.Frame(c, xr, yr, box=(0, 0, 2.0, 1.8))
        f.axes(name, "g", unit, "m/s^2", xticks=xt, xticklabels=[f"{v:.1f}" for v in xt], yticks=(9, 10, 11),
               grid=False, over=0.12)
        c.region([f(x0 - u, yr[0]), f(x0 + u, yr[0]), f(x0 + u, G + m * u), f(x0 - u, G - m * u)], color="muted",
                 k=0.55)
        lo, hi = sorted(((x0 - u, G - m * u), (x0 + u, G + m * u)), key=lambda p: p[1])
        c.region([f(xr[0], lo[1]), f(*lo), f(*hi), f(xr[0], hi[1])], color="accent", k=0.55)
        if name == "T":
            xs = np.array(xr)
            c.segment(f(xs[0], G + m * (xs[0] - x0)), f(xs[1], G + m * (xs[1] - x0)), color="ink",
                      width=style.VECTOR, dash="dashed")
        f.curve(fn, xr[0], xr[1], color="accent", width=style.CURVE)
        c.point(f(x0, G), color="ink")
        if side == "left":
            c.label(f(xr[0], yr[1]) + (0.12, 0), lab, pos="below right", gap=0)
        else:
            c.label(f(xr[1], yr[1]), lab, pos="below left", gap=0)
        c.caption = cap
