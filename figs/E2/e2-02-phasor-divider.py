"""E2, Chapter 2, fig:sig-phasor-divider. The phasors of the RC low-pass at its corner.

The current is along the real axis. V_R = R I is along it, V_C = I/(i omega C) is 90 deg behind, and at the corner
the two have the same size, 1/sqrt(2) = 0.707 of the input. They add to V_in, 45 deg ahead of V_C. The output V_C is
45 deg behind the input.
"""

import math

from phb.figlib import WIDE, figure, style

S = 1 / math.sqrt(2)
assert abs(S - 0.7071) < 1e-4

ALT = ("A phasor diagram. A short arrow along the real axis is the current I hat. The voltage of the resistor, V R "
       "hat, is an arrow along the real axis of length 0.707. From its tip, the voltage of the capacitor, V C hat, "
       "points straight down, also of length 0.707, at right angles to it. The input V in hat, of length 1, runs from "
       "the origin to the tip of V C hat, at 45 degrees below the real axis. The output is V C hat, 45 degrees "
       "behind the input.")


@figure("e2-02-phasor-divider", size=(WIDE, 2.2), alt=ALT)
def phasor_divider(c):
    L = 2.0
    c.path([(-0.3, 0), (L * S + 0.6, 0)], color="ink", width=style.AXIS, arrow="->")
    c.label((L * S + 0.6, 0), r"\mathrm{Re}", pos="right", size="footnotesize")
    c.path([(0, 0.4), (0, -L * S - 0.2)], color="ink", width=style.AXIS)
    o = (0.0, 0.0)
    r = (L * S, 0.0)
    v = (L * S, -L * S)
    c.path([o, (0.45, 0)], color="ink", width=style.VECTOR, arrow="->")
    c.label((0.25, 0), r"\hat{I}", pos="above", size="footnotesize")
    c.path([o, r], color="accent", width=style.CURVE, arrow="->")
    c.label(((L * S) * 0.6, 0), r"\hat{V}_R", pos="above", color="accent")
    c.path([r, v], color="accent", width=style.CURVE, arrow="->")
    c.label((L * S, -L * S / 2), r"\hat{V}_C = \hat{V}_\mathrm{out}", pos="right", color="accent")
    c.path([o, v], color="ink", width=style.CURVE, arrow="->")
    c.label((L * S / 2, -L * S / 2), r"\hat{V}_\mathrm{in}", pos="below left")
    c.right_angle(r, o, v)
    c.angle(o, r, v, r"45^\circ", r=26.0)
