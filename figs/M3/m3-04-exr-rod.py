"""M3, Chapter 4, fig:noe-exr-rod. The bead of @exr:noe-rod seen from above: a rod turned at 5.0 rad/s about one end,
and the spiral r = r_0 cosh(Omega t) that the bead traces on the table from 0.050 m to 0.20 m, in 0.41 s."""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

OM, R0, R1 = 5.0, 0.05, 0.20
T1 = math.acosh(R1 / R0) / OM
T = np.linspace(0, T1, 300)
RR = R0 * np.cosh(OM * T)
X, Y = RR * np.cos(OM * T), RR * np.sin(OM * T)
U = np.array([math.cos(OM * T1), math.sin(OM * T1)])
assert abs(T1 - 0.413) < 0.001
ALT = ("Seen from above, a rod pivoted at a point, drawn at its last position, pointing up and to the left. A dotted "
       "line shows where it started, pointing to the right. A spiral starts close to the pivot on the dotted line "
       "and curves outward to the bead at the end of the rod. A curved arrow below and left of the pivot is marked Omega, and "
       "the distance along the rod is marked r.")


@figure("m3-04-exr-rod", size=(2.8, 2.2), alt=ALT)
def exr_rod(a):
    a.segment((0, 0), (0.25, 0), color="muted", width=style.CONSTR, dash="dotted")
    a.segment((0, 0), 0.25 * U, color="ink", width=2.0)
    a.path(np.stack([X, Y], axis=1), color="series1", width=style.VECTOR, dash="dashed")
    a.point((X[0], Y[0]), color="series1", r=1.6)
    ph.particle(a, R1 * U, color="series1", r=2.6)
    a.circle((0, 0), 0.008, color="ink", width=style.CTRL, fill="white")
    a.arc((0, 0), 0.035, 190, 260, color="series2", width=style.VECTOR, arrow="->")
    a.label((0.035 * math.cos(math.radians(225)), 0.035 * math.sin(math.radians(225))), r"\Omega", pos="below left",
            gap=2, color="series2")
    a.label(0.12 * U, "r", pos="below left", gap=3)
