"""F4, Chapter 12, fig:tns-spin. The phone spun about two axes in the plane of its face, omega = 10 rad/s.

The phone is drawn to 10 units per metre, its long edge along x; omega is drawn 0.95 units long and L to 600 units
per kg m^2/s. (a) omega along the long edge, a principal axis: L = I1 omega = 7.39e-4 kg m^2/s, along omega.
(b) omega along the diagonal of the face, 25.9 degrees from the long edge: L = (I1 omega cos, I2 omega sin) =
(6.65e-4, 1.36e-3) kg m^2/s, 63.9 degrees from the long edge and 38.0 degrees off the spin. The moving figure
interactive/tns-spin draws panel (b) for any angle of omega in the face.
"""

import math

import numpy as np

from _f4_12 import DIAG, PA, PB, PI1, PI2, phone

from phb.figlib import FULL, figure, style

S, KL, W, KW = 10.0, 600.0, 10.0, 0.95


def spin(deg):
    t = math.radians(deg)
    return np.array([PI1 * W * math.cos(t), PI2 * W * math.sin(t)])


LA, LB = spin(0.0), spin(DIAG)
ANG = math.degrees(math.atan2(LB[1], LB[0]))
assert round(1e4 * LA[0], 2) == 7.39 and [round(1e4 * x, 2) for x in LB] == [6.65, 13.59]
assert round(ANG, 1) == 63.9 and round(ANG - DIAG, 1) == 38.0

ALT = ("Two drawings of the phone seen face on, its long edge across. (a) The spin omega is an arrow along the long "
       "edge from the centre, and the highlighted angular momentum L lies along it. (b) The spin is along the "
       "diagonal of the face, 25.9 degrees above the long edge. L points more steeply, 63.9 degrees above the long "
       "edge, 38.0 degrees away from the spin, toward the short edge.")


def body(c):
    phone(c, S * PA, S * PB)
    c.point((0, 0), r=1.2)


@figure("f4-12-spin", size=(FULL, 2.0), panels=2, alt=ALT)
def spins(a, b):
    body(a)
    a.arrow((0, 0), (KW, 0), color="ink", width=style.VECTOR)
    a.label((KW, 0), "\\boldsymbol{\\omega}", pos="right", gap=2)
    a.arrow((0, 0), KL * LA, color="accent", width=style.CURVE)
    a.label(KL * LA, "\\mathbf{L}", pos="above", gap=3)
    a.caption = "spin along the long edge"

    body(b)
    t = math.radians(DIAG)
    w = KW * np.array([math.cos(t), math.sin(t)])
    lv = KL * LB
    b.arrow((0, 0), w, color="ink", width=style.VECTOR)
    b.label(w, "\\boldsymbol{\\omega}", pos="right", gap=2)
    b.arrow((0, 0), lv, color="accent", width=style.CURVE)
    b.label(lv, "\\mathbf{L}", pos="right", gap=3)
    b.path([(0, 0), (0.95, 0)], color="muted", width=style.CONSTR, dash="dashed")
    b.arc((0, 0), 0.62, 0, DIAG, color="ink", width=style.CTRL)
    m = math.radians(DIAG / 2)
    b.label(0.62 * np.array([math.cos(m), math.sin(m)]), f"{DIAG:.1f}^\\circ", pos="right", size="small", gap=2)
    b.arc((0, 0), 0.36, DIAG, ANG, color="ink", width=style.CTRL)
    m = math.radians((DIAG + ANG) / 2)
    b.label(0.36 * np.array([math.cos(m), math.sin(m)]), f"{ANG - DIAG:.1f}^\\circ", pos=math.degrees(m),
            size="small", gap=2)
    b.caption = "spin along the diagonal"
