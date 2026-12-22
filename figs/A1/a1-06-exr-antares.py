"""A1, Chapter 6, fig:dst-exr-antares (exr:dst-antares). The distance d = 1/parallax (eq:dst-parsec) against the
parallax, from 3 to 9 mas, for the Hipparcos parallax of Antares, 5.89 mas with a standard error of 1.00 mas
(van Leeuwen 2007; data/A1/nearby-stars). The shaded band is the parallax from 4.89 to 6.89 mas, and the dashed lines
carry its ends and its middle across to the distance axis: 145.1, 169.8 and 204.5 pc. The curve is steeper at the small
parallax, so the distance reaches 34.7 pc further out but only 24.7 pc further in.
"""

from phb.figlib import figure, style
from phb.figlib import physics as ph

import _a1_06 as t

A = t.hip_named("Antares")
PLX, ERR = A["plx_mas"], A["e_plx_mas"]
D, NEAR, FAR = t.d_range(PLX, ERR)
assert (PLX, ERR) == (5.89, 1.00)
assert (round(D, 1), round(NEAR, 1), round(FAR, 1)) == (169.8, 145.1, 204.5)

XR, YR = (3.0, 9.0), (0.0, 340.0)
BOX = (0.0, 0.0, 4.0, 2.5)

ALT = ("A graph of distance in parsecs, from 0 to 340, against parallax from 3 to 9 milliarcseconds: a curve that "
       "falls steeply at small parallax and flattens at large parallax. A shaded band covers the parallaxes from 4.89 "
       "to 6.89, and dashed lines carry 4.89, 5.89 and 6.89 up to the curve and across to the distance axis, at "
       "204.5, 169.8 and 145.1 parsecs. The upper gap, 34.7 parsecs, is wider than the lower gap, 24.7 parsecs.")


@figure("a1-06-exr-antares", size=(4.25, 2.7), aspect="auto", alt=ALT)
def antares(c):
    f = ph.Frame(c, XR, YR, box=BOX)
    f.axes(r"\varpi", r"d", "mas", "pc", xticks=[3, 4, 5, 6, 7, 8, 9], yticks=[0, 100, 200, 300],
           over=(0.2, 0.15))
    lo, hi = PLX - ERR, PLX + ERR
    c.region([f(lo, YR[0]), f(hi, YR[0]), f(hi, YR[1]), f(lo, YR[1])])
    c.path(f.fn(lambda p: 1000 / p, 1000 / YR[1], XR[1]), color="accent", width=style.CURVE)
    for p in (lo, PLX, hi):
        d = 1000 / p
        c.path([f(p, YR[0]), f(p, d), f(XR[0], d)], color="muted", width=style.CTRL, dash="dashed")
        c.label(f(XR[0], d), f"{d:.1f}", pos="right", gap=2, size="footnotesize", halo=True)
    c.point(f(PLX, D), color="accent", r=1.9)
    c.text(f(PLX, D), "Antares", pos="above right", gap=3, size="footnotesize", halo=True)
