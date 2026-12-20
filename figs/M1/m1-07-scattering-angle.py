"""M1, Chapter 7, fig:scattering-angle. The lab scattering angle theta_1 of disc 1 against b/d for elastic collisions
of smooth hard discs, disc 2 at rest, for m1/m2 = 0.25, 1 and 4. The CM angle comes from eq:hard-disc-angle,
theta' = 180 - 2 alpha with sin(alpha) = b/d, and the lab angle from eq:lab-scattering-angle, theta_1 = atan2(sin
theta', cos theta' + m1/m2). For m1/m2 = 4 the largest angle is theta_max = asin(1/4) = 14.48 degrees
(eq:max-scattering-angle), printed as 14.5 in the caption."""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

# m1/m2, the printed ratio, the colour, and where its label goes: b/d and the height in degrees
RATIOS = ((0.25, "0.25", "series1", 0.34, None), (1.0, "1", "series2", 0.5, None), (4.0, "4", "series3", 0.47, 18.0))


def theta1(bd, q):
    """The lab angle (degrees) for the impact parameter b/d and the mass ratio q = m1/m2."""
    tp = math.pi - 2 * math.asin(bd)
    return math.degrees(math.atan2(math.sin(tp), math.cos(tp) + q))


TMAX = math.degrees(math.asin(1 / 4))
assert abs(TMAX - 14.48) < 0.005 and f"{TMAX:.1f}" == "14.5"
assert abs(theta1(0.0, 0.25) - 180.0) < 1e-9                                       # head on: straight back
assert all(abs(theta1(x / 100, 1.0) - math.degrees(math.acos(x / 100))) < 1e-9 for x in range(101))   # cos = b/d
assert abs(theta1(1e-9, 1.0) - 90.0) < 1e-6                                        # equal masses: 90 as b -> 0
assert abs(max(theta1(x / 20000, 4.0) for x in range(20001)) - TMAX) < 1e-4        # the largest angle for 4
assert abs(theta1(0.5, 1.0) - 60.0) < 1e-9                                         # ex:half-ball-hit

ALT = ("A graph of the scattering angle theta 1 in degrees, from 0 to 180, against b over d, from 0 to 1, for three "
       "mass ratios m1 over m2. For 0.25 the curve starts at 180 degrees at b equal to 0 and falls to 0 at b equal "
       "to d. For equal masses it starts at 90 degrees and falls to 0, with the cosine of theta 1 equal to b over d. "
       "For 4 the curve starts at 0, rises to 14.5 degrees near b over d of 0.61 and falls back to 0. A dashed "
       "line marks theta max at 14.5 degrees.")


@figure("m1-07-scattering-angle", size=(FULL, 2.6), alt=ALT)
def scattering(c):
    f = ph.Frame(c, (0, 1), (0, 180), box=(0, 0, 6.4, 3.2))
    f.axes("b/d", r"\theta_1\;(^\circ)", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0], yticks=[0, 30, 60, 90, 120, 150, 180],
           over=0.25)
    f.curve(lambda x: TMAX, 0, 1, color="muted", width=style.CONSTR, dash="dashed")
    c.label(f(0.04, TMAX), rf"\theta_\text{{max}} = {TMAX:.1f}^\circ", pos="above right", gap=1.5)
    for q, name, col, x, y in RATIOS:
        f.curve(lambda b, q=q: theta1(b, q), 0, 1, color=col, n=400)
        c.label(f(x, theta1(x, q) if y is None else y), rf"m_1/m_2 = {name}", pos="above right", color=col, gap=2, halo=True)
