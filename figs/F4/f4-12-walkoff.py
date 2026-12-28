"""F4, Chapter 12, fig:tns-walkoff. The directions in a light wave in calcite, with k at 45 degrees to the axis.

The axis of the crystal is along x. k is at 45 degrees and D at right angles to it, at 135 degrees. With
eps_perp = 2.7501 and eps_par = 2.2086, E = D/eps component by component is at 141.23 degrees, 38.77 degrees from the
axis and 6.23 degrees from D. The energy flow S, at right angles to E, is at 51.23 degrees, 6.23 degrees from k.
The four arrows are 1.2 units long; dotted lines carry them on to the arcs of the two small angles.
"""

import math

import numpy as np

from _f4_12 import EPAR, EPER, WALK

from phb.figlib import figure, style

KA, L = 45.0, 1.2
DA = KA + 90.0
_d = np.array([math.cos(math.radians(DA)), math.sin(math.radians(DA))])
_e = np.array([_d[0] / EPAR, _d[1] / EPER])
EA = math.degrees(math.atan2(_e[1], _e[0]))
SA = EA - 90.0
assert round(EA, 2) == 141.23 and round(180.0 - EA, 2) == 38.77 and round(EA - DA, 2) == round(WALK, 2) == 6.23
assert round(SA - KA, 2) == 6.23

ALT = ("The axis of a calcite crystal is a dashed line across. From a point on it, the wave vector k points up to "
       "the right at 45 degrees, and D points up to the left at right angles to k. E points up to the left too, "
       "6.23 degrees nearer the axis than D. The highlighted energy flow S points up to the right, 6.23 degrees "
       "farther from the axis than k, at right angles to E.")


def u(deg):
    return np.array([math.cos(math.radians(deg)), math.sin(math.radians(deg))])


@figure("f4-12-walkoff", size=(3.0, 2.0), alt=ALT)
def walkoff(c):
    c.path([(-1.55, 0), (1.55, 0)], color="muted", width=style.CONSTR, dash="dashed")
    c.text((1.55, 0), "axis", pos="right", size="small")
    for deg, name, col, w, side in ((KA, "\\mathbf{k}", "ink", style.VECTOR, -90),
                                    (DA, "\\mathbf{D}", "ink", style.VECTOR, -90),
                                    (EA, "\\mathbf{E}", "ink", style.VECTOR, 90),
                                    (SA, "\\mathbf{S}", "accent", style.CURVE, 90)):
        c.arrow((0, 0), L * u(deg), color=col, width=w)
        c.label(L * u(deg), name, pos=deg + side, gap=3)
        c.path([1.22 * u(deg), 1.42 * u(deg)], color="muted", width=style.CONSTR, dash="dotted")
    c.right_angle((0, 0), u(KA), u(DA))
    c.arc((0, 0), 0.35, 0.0, KA, color="ink", width=style.CTRL)
    c.label(0.35 * u(KA / 2), "45^\\circ", pos="right", size="small", gap=2)
    for a0, a1 in ((DA, EA), (KA, SA)):
        c.arc((0, 0), 1.36, a0, a1, color="ink", width=style.CTRL)
        c.label(1.36 * u((a0 + a1) / 2), f"{WALK:.2f}^\\circ", pos=(a0 + a1) / 2, size="small", gap=2)
