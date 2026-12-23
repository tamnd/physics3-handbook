"""F4, Chapter 7, fig:sep-plate. The square plate of the opening of section 5, 20 cm on a side, the hot edge at 70 C.

plate_u of _f4_07b (@eq:sep-plate). (a) The plate with the hot edge on the left (the distance y from it runs to the
right, x up): grey bands, darker where hotter, between the isotherms 25, 30, 40, 50 and 60 C (isotherm of
_f4_07b), the hot edge as an accent bar, the centre as a dot, at 32.5 C (asserted). (b) T on the centre line
x = a/2 against y from 0 to 20 cm: the full series (accent) and the first mode by itself (dashed); they differ by
1.79 K at y = 5 cm and by less than 0.2 K from y = 10 cm on (asserted).
"""

import math

import numpy as np
from _f4_07b import A_PL, U0_PL, centre_first, isotherm, plate_u

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

LEVELS = [25, 30, 40, 50, 60]
TINTS = [0.92, 0.82, 0.70, 0.58, 0.46]
ISO = {lev: 100 * isotherm(lev - 20) for lev in LEVELS}
YC = np.linspace(0, A_PL, 401)
FULLC = 20 + plate_u(A_PL / 2, YC, n_modes=1999)
FULLC[0] = 70.0
FIRST = 20 + 4 * U0_PL / math.pi * np.sinh(math.pi * (A_PL - YC) / A_PL) / math.sinh(math.pi)
assert round(float(FULLC[200]), 3) == 32.5 and round(20 + centre_first(), 3) == 32.686
assert round(float(FIRST[100] - FULLC[100]), 2) == 1.79
assert float(np.max(np.abs(FIRST[200:] - FULLC[200:]))) < 0.2
LAB = {lev: ISO[lev][np.argmin(np.abs(ISO[lev][:, 0] - 6.0))] for lev in LEVELS}

ALT = ("(a) A square plate seen from above, 20 centimetres on a side, with its hot edge on the left. Grey bands, "
       "darkest at the hot edge, are bounded by curves marked 60, 50, 40, 30 and 25 degrees. Each curve leaves the "
       "hot edge at one corner, bulges into the plate and comes back to the other corner; the cooler ones bulge "
       "further. A dot marks the middle. (b) The temperature along the middle line of the plate "
       "against the distance from the hot edge, from 0 to 20 centimetres. It falls from 70 degrees, steeply at "
       "first, through 32.5 degrees at the middle to 20 at the far edge. A dashed curve for the first mode starts "
       "near 84 degrees and joins the full curve from about 8 centimetres on.")


@figure("f4-07-plate", size=(FULL, 2.3), panels=2, ratios=(1.25, 1.0), share=False, alt=ALT)
def plate(a, b):
    a.view(-5.0, 21.0, -3.4, 21.0)
    a.region([(0, 0), (20, 0), (20, 20), (0, 20)], color="muted", k=0.97)
    for lev, k in zip(LEVELS, TINTS):
        pts = [(y, x) for x, y in ISO[lev]]
        a.region(pts, color="muted", k=k)
    for lev in LEVELS:
        a.path([(y, x) for x, y in ISO[lev]], color="ink", width=style.CTRL)
    a.path([(0, 0), (20, 0), (20, 20), (0, 20)], color="ink", width=style.VECTOR, closed=True)
    a.path([(0, 0), (0, 20)], color="accent", width=3.0)
    a.label((0, 10), "70\\,\\mathrm{°C}", pos="left", size="small", color="accent", gap=4)
    a.label((10, 0), "20\\,\\mathrm{°C}", pos="below", size="small", gap=3)
    for lev in LEVELS:
        x, y = LAB[lev]
        a.label((y, x), f"{lev}", pos="center", size="small", halo=True)
    a.point((10, 10), r=1.8)
    a.caption = "the isotherms"

    f = ph.Frame(b, (0, 20), (15, 90), box=(0, 0, 1.9, 1.5))
    f.axes("y", "T", "cm", "°C", xticks=[0, 5, 10, 15, 20], yticks=[20, 40, 60, 80], grid=False)
    b.path([f(0, 20), f(20, 20)], color="ink", width=style.CTRL, dash="dotted")
    f.curve((100 * YC, FIRST), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((100 * YC, FULLC), color="accent", width=style.CURVE)
    f.point(10.0, 32.5, r=1.8)
    b.label(f(10.0, 32.5), "32.5\\,\\mathrm{°C}", pos="above right", size="small", gap=3)
    b.text(f(1.2, float(FIRST[24])), "first mode", pos="right", size="small", gap=4)
    b.text(f(4.2, 30.0), "full series", pos="center", size="small", color="accent")
    b.caption = "on the centre line"
