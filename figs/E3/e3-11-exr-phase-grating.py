"""E3, Chapter 11, fig:fop-exr-phase-grating (exercise exr:fop-phase-grating). A clear sheet with cosine ridges.

(a) The phase delay phi = PHI0 cos(2 pi x' / d) with PHI0 = 0.20 rad, against x' / d from 0 to 3 (three periods),
    with the amplitude marked by a dotted line at PHI0 and its value "phi_0 = 0.20 rad".
(b) Its dots in the far field, bars at the orders m = -2 to 2. The transmission e^{i PHI0 cos(2 pi x'/d)} sends the
    field J_m(PHI0) into the order m (the Jacobi-Anger sum), so the order m has the irradiance J_m^2 / J_0^2 of the
    middle dot: 0.0101 for m = 1 (the small-angle answer (PHI0 / 2)^2 = 0.010) and 2.5e-5 for m = 2 (asserted). The
    middle bar has the height 1; the side bars are drawn ten times taller, with the note "x 10" above them, so the
    first orders stand 0.10 high and the second orders, 2.5e-4, do not show. No number is printed on (b): the
    exercise asks for it. J_0 and J_1 come from _e3_10b; J_2 = 2 J_1 / PHI0 - J_0.
"""

import math

import numpy as np

from _e3_10b import j0, j1
from _e3_11b import W
from phb.figlib import figure, style
from phb.figlib import physics as ph

PHI0 = 0.20                       # rad
J0, J1 = float(j0(PHI0)), float(j1(PHI0))
J2 = 2 * J1 / PHI0 - J0
R1, R2 = (J1 / J0) ** 2, (J2 / J0) ** 2
assert round(R1, 4) == 0.0101 and round((PHI0 / 2) ** 2, 3) == 0.010
assert round(R2 * 1e5, 1) == 2.5
SCALE = 10
HT = {0: 1.0, 1: SCALE * R1, -1: SCALE * R1, 2: SCALE * R2, -2: SCALE * R2}

ALT = ("Two panels. (a) The phase delay of a clear sheet with ridges against x prime in units of the period d, "
       "from 0 to 3: a cosine of three periods between minus phi zero and phi zero, with phi zero = 0.20 radians "
       "marked by a dotted line. (b) Its dots in the far field, as bars at the orders minus 2 to 2: a tall middle "
       "bar, and two short bars at the orders 1 and minus 1 drawn on a scale ten times taller, marked times 10. "
       "At the orders 2 and minus 2 nothing shows.")


@figure("e3-11-exr-phase-grating", size=(W(0.75), 1.9), panels=2, ratios=(1.25, 1.0), share=False, alt=ALT)
def phase_grating(a, b):
    # ------------------------------------------------------------------------------------- (a) the phase
    xs = np.linspace(0, 3, 601)
    f = ph.Frame(a, (0, 3), (-0.3, 0.42), box=(0.0, 0.0, 2.4, 1.6))
    f.axes(r"x'/d", r"\phi\;(\mathrm{rad})", xticks=[0, 1, 2, 3], yticks=[-0.2, 0, 0.2], grid=False,
           over=(0.2, 0.12))
    a.path([f(0, 0), f(3, 0)], color="light", width=style.GRID)
    f.curve((xs, PHI0 * np.cos(2 * math.pi * xs)), color="accent", width=style.CURVE)
    a.segment(f(0, PHI0), f(3, PHI0), color="ink", width=style.CONSTR, dash="dotted")
    a.label(f(1.5, PHI0), r"\phi_0 = 0.20\ \mathrm{rad}", pos="above", gap=1.5)
    a.caption = "the phase"
    # ------------------------------------------------------------------------------------- (b) the dots
    g = ph.Frame(b, (-2.6, 2.6), (0, 1.0), box=(0.0, 0.0, 1.8, 1.4))
    g.axes("m", "I", xticks=[-2, -1, 0, 1, 2], yticks=[], grid=False, over=(0.2, 0.12))
    hw = 0.18
    for m, h in HT.items():
        if h < 0.005:
            continue
        col = "accent" if m == 0 else "accent!45"
        b.polygon([g(m - hw, 0), g(m + hw, 0), g(m + hw, h), g(m - hw, h)], fill=col, color="accent",
                  width=style.CONSTR)
    for m in (-1, 1):
        b.label(g(m, HT[m]), r"\times 10", pos="above", gap=1.5)
    b.caption = "the dots"
