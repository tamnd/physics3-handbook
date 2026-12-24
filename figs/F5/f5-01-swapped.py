"""F5, Chapter 1, fig:gop-swapped. The correct Land against version C, which updates the velocity first.

The drop of 20 m with dt = 0.1 s and six halvings (_f5_01, the runs of TestOrder). (a) The ratio of successive
errors as the step halves: from 1.996 to 2.007 for Land and from 1.993 to 2.004 for version C, both inside the band
from 1.9 to 2.1 that TestOrder accepts. (b) The error divided by the step: just above 1/2 for Land, inside the window
of eq:gop-bound, and just above -1/2 for version C, outside it. land_c repeats LandC of examples/F5/faults.
"""

import math

from _f5_01 import ERRS, G, H, RATIOS, STEPS, T20

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def land_c(h, g, dt):
    """The landing of version C: the new velocity moves the ball."""
    t, y, v = 0.0, h, 0.0
    while True:
        v -= g * dt
        nxt = y + v * dt
        if nxt <= 0:
            return t - y / v
        t, y = t + dt, nxt


ERRS_C = [land_c(H, G, dt) - T20 for dt in STEPS]
RATIOS_C = [ERRS_C[k] / ERRS_C[k + 1] for k in range(6)]
R = [e / dt for e, dt in zip(ERRS, STEPS)]
R_C = [e / dt for e, dt in zip(ERRS_C, STEPS)]
LX = [math.log10(dt) for dt in STEPS]
assert f"{min(RATIOS_C):.3f}" == "1.993" and f"{max(RATIOS_C):.3f}" == "2.004"
assert f"{land_c(H, G, 0.01):.7f}" == "2.0146200" and f"{ERRS_C[0]:.7f}" == "-0.0499038"
assert all(abs(r - 2) < 0.1 for r in RATIOS + RATIOS_C)
assert all(-0.5 < r < -0.49 for r in R_C) and all(0.5 <= r < 0.502 for r in R)

ALT = ("Two graphs against the step on a logarithmic scale from 0.001 to 0.1 s. (a) The ratio of successive errors, "
       "from 1.8 to 2.2, with a shaded band from 1.9 to 2.1. Six filled dots for the correct code and six open dots "
       "for version C all lie close to 2, inside the band. (b) The error divided by the step, from minus 0.6 to 0.6. "
       "Seven filled dots for the correct code lie just above 0.5, at a thin shaded band labelled window. Seven open "
       "dots for version C lie just above minus 0.5, far below the band.")


@figure("f5-01-swapped", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def swapped(a, b):
    xt, xl = [-3, -2, -1], ["0.001", "0.01", "0.1"]
    f = ph.Frame(a, (-3, -0.8), (1.8, 2.2), box=(0, 0, 2.3, 1.7))
    f.axes("\\Delta t", "e(2\\Delta t)/e(\\Delta t)", "s", "", xticks=xt, xticklabels=xl,
           yticks=[1.8, 1.9, 2, 2.1, 2.2], grid=False)
    a.region([f(-2.95, 1.9), f(-0.85, 1.9), f(-0.85, 2.1), f(-2.95, 2.1)], color="accent", k=0.85)
    for k in range(6):
        x = LX[k + 1]
        f.point(x, RATIOS[k], r=1.7)
        f.point(x, RATIOS_C[k], r=1.7, hollow=True)
    a.text(f(-1.9, 2.1), "TestOrder passes", pos="above")
    a.caption = "convergence test"

    g = ph.Frame(b, (-3, -0.8), (-0.6, 0.6), box=(0, 0, 2.3, 1.7))
    g.axes("\\Delta t", "e/\\Delta t", "s", "", xticks=xt, xticklabels=xl, yticks=[-0.5, 0, 0.5], grid=False)
    b.segment(g(-2.95, 0), g(-0.85, 0), color="muted", width=style.CONSTR)
    b.region([g(-2.95, 0.5), g(-0.85, 0.5), g(-0.85, 0.5 + 10 ** -0.85 / (8 * T20)),
              g(-2.95, 0.5 + 10 ** -2.95 / (8 * T20))], color="accent", k=0.6)
    for x, r, rc in zip(LX, R, R_C):
        g.point(x, r, r=1.7)
        g.point(x, rc, r=1.7, hollow=True)
    b.text(g(-2.05, 0.5), "correct", pos="above")
    b.text(g(-2.05, 0.5), "window", pos="below", color="accent")
    b.text(g(-2.05, -0.5), "version C", pos="above")
    b.caption = "window test"
