"""E1, Chapter 10, fig:far-solenoid-e. The induced electric field round a long solenoid whose field grows.

The end of the solenoid, radius R, seen along its axis. B points out of the page and grows, so the induced field
goes round clockwise (Lenz's rule). Its size is h.solenoid_e: (r/2) dB/dt inside, R^2 dB/dt / (2r) outside. The
arrows sit on circles of r = 0.4R, 0.8R, 1.4R and 2.0R, eight on each, with lengths in proportion to that size.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph
from _e1_10 import out_of_page, solenoid_e

R = 1.0                        # the radius of the winding, in the units of the drawing
RS = (0.4, 0.8, 1.4, 2.0)      # the circles of the arrows, in units of R
LMAX = 0.5                     # the length of an arrow at the winding, where E is largest
E = [float(solenoid_e(r * R, R, 1.0)) for r in RS]
EMAX = float(solenoid_e(R, R, 1.0))
LENS = [LMAX * e / EMAX for e in E]

assert all(e < EMAX for e in E)                                  # the largest field is at the winding
assert math.isclose(E[1] / E[0], 2.0)                            # inside: in proportion to r
assert math.isclose(E[3] / E[2], 1.4 / 2.0)                      # outside: as 1/r
assert math.isclose(float(solenoid_e(2 * R, R, 1.0)), EMAX / 2)

ALT = ("The end of a long solenoid seen along its axis: a circle of radius R with dots inside for a field out of the "
       "page that grows. Thin grey circles at 0.4, 0.8, 1.4 and 2 times R carry eight arrows each, all clockwise. The "
       "arrows grow from the centre out to the winding and get shorter outside it.")


@figure("e1-10-solenoid-e", size=(WIDE, 2.8), alt=ALT)
def solenoid(c):
    # the field inside: dots on a ring between the circles of the arrows, and one at the centre
    out_of_page(c, (0, 0))
    for k in range(1, 8):
        t = math.radians(45 * k)
        out_of_page(c, (0.6 * R * math.cos(t), 0.6 * R * math.sin(t)))
    # the circles and the clockwise arrows of E
    for r, ln in zip(RS, LENS, strict=True):
        c.circle((0, 0), r * R, color="muted", width=style.CONSTR)
        for k in range(8):
            t = math.radians(22.5 + 45 * k)
            p = np.array([r * R * math.cos(t), r * R * math.sin(t)])
            u = np.array([math.sin(t), -math.cos(t)])          # clockwise
            lab = r"\mathbf{E}" if (r == 1.4 and k == 7) else None
            c.arrow(p - 0.5 * ln * u, p + 0.5 * ln * u, color="ink", width=style.CURVE, label=lab, pos="right")
    # the winding and its radius
    c.circle((0, 0), R, color="ink", width=style.CURVE)
    c.segment((0.09, 0), (R, 0), color="muted", width=style.CONSTR)
    c.label((0.55 * R, 0), "R", pos="above", gap=1.5)
    # the key of the field
    out_of_page(c, (2.65, 1.75))
    c.label((2.65, 1.75), r"\mathbf{B}", pos="right", gap=5)
    c.label((2.55, 1.4), r"\mathrm{d}B/\mathrm{d}t > 0", pos="right", gap=0)
