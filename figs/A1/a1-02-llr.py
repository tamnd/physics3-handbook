"""A1, Chapter 2, fig:ems-llr. Lunar laser ranging: a telescope on the Earth sends a pulse to a corner reflector on
the Moon and times its return, 2.564 s at the mean distance. The inset is a section of a corner reflector: two of its
three mirrors at right angles, which send a ray back parallel to itself.

The drawing is not to scale. The program checks the numbers of the text: 2 d_M/c = 2.564 s at 384 400 km, 6.7 ps for
1 mm, and the ray of the inset, reflected by the two mirrors, leaves antiparallel to the ray that came in.
"""

import math

import numpy as np

import _a1_02 as k
from phb.figlib import WIDE, figure, style, tint

C_LIGHT = 299792.458             # km/s
T_ROUND = 2 * k.D_MOON / C_LIGHT
assert round(T_ROUND, 3) == 2.564 and round(2e-6 / C_LIGHT * 1e12, 1) == 6.7

# the inset: a corner of two mirrors at right angles, opening to the left
K = np.array([3.55, -1.85])                       # the corner
ARM = 0.75
M1 = np.array([-math.cos(math.radians(45)), math.sin(math.radians(45))])      # along the upper mirror
M2 = np.array([-math.cos(math.radians(45)), -math.sin(math.radians(45))])     # along the lower mirror


def reflect(v, m):
    """The direction v reflected by a mirror along the unit vector m."""
    n = np.array([-m[1], m[0]])
    return v - 2 * (v @ n) * n


def hit(p, v, m):
    """Where the ray p + t v meets the line of the mirror K + s m."""
    A = np.array([v, -m]).T
    t, _ = np.linalg.solve(A, K - p)
    return p + t * v


V_IN = np.array([math.cos(math.radians(-8)), math.sin(math.radians(-8))])
P_IN = np.array([2.2, -1.30])
H1 = hit(P_IN, V_IN, M1)
V2 = reflect(V_IN, M1)
H2 = hit(H1, V2, M2)
V_OUT = reflect(V2, M2)
P_OUT = H2 + 1.45 * V_OUT
assert np.allclose(V_OUT, -V_IN)

ALT = ("At the left, the edge of the Earth with a telescope; at the right, the Moon with a corner reflector on the "
       "side that faces the Earth. A laser pulse goes from the telescope to the reflector and comes back along the "
       "same line; the round trip takes 2.564 seconds at the mean distance. An inset below shows a section of the "
       "corner reflector: two mirrors at right angles. A ray that comes in bounces off one mirror, then the other, "
       "and goes back parallel to the way it came. The drawing is not to scale.")


@figure("a1-02-llr", size=(WIDE, 2.4), alt=ALT)
def llr(c):
    # the Earth and the telescope
    c.arc((-3.6, 0), 3.6, -28, 28, color="ink", width=style.VECTOR)
    c.polygon([(-0.02, -0.09), (0.32, -0.06), (0.32, 0.06), (-0.02, 0.09)], fill=tint("muted", 0.5),
              color="ink", width=style.CTRL)
    c.text((-0.8, -0.9), "Earth", pos="center")
    c.text((0.15, 0.1), "telescope", pos="above", gap=3)
    # the Moon and its reflector
    MC = np.array([6.2, 0.0])
    RM = 0.9
    c.circle(MC, RM, color="ink", width=style.VECTOR, fill=tint("muted", 0.75))
    R = MC - (RM, 0)
    c.polygon([R + (-0.04, -0.07), R + (0.06, -0.07), R + (0.06, 0.07), R + (-0.04, 0.07)], fill="ink",
              color="ink", width=style.CTRL)
    c.text(MC + (0.1, 0), "Moon", pos="center")
    # the pulse out and back
    c.arrow((0.4, 0.07), R + (-0.08, 0.07), color="accent", width=style.CURVE)
    c.arrow(R + (-0.08, -0.07), (0.4, -0.07), color="accent", width=style.CURVE, dash="dashed")
    c.text((2.9, 0.07), "pulse out", pos="above", gap=2, color="accent")
    c.text((2.9, -0.07), "pulse back", pos="below", gap=2, color="accent")
    c.text((2.9, 0.62), "round trip 2.564 s", pos="above", gap=0)
    # the inset: a corner reflector in section
    c.segment(R + (0, -0.1), K + 0.55 * ARM * M1 + (0.3, 0.1), color="muted", width=style.CONSTR, dash="dotted")
    c.segment(K, K + ARM * M1, color="ink", width=1.6)
    c.segment(K, K + ARM * M2, color="ink", width=1.6)
    c.right_angle(K, K + M1, K + M2, s=5)
    c.path([P_IN, H1, H2], color="accent", width=style.VECTOR)
    c.arrow(H2, P_OUT, color="accent", width=style.VECTOR)
    c.arrow(P_IN, P_IN + 0.5 * V_IN, color="accent", width=style.VECTOR)
    c.text(K + (0.15, 0), "corner reflector", pos="right", gap=2)
    k.not_to_scale(c, (0.6, -1.85))
