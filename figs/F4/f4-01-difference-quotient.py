"""F4, Chapter 1, fig:anf-difference-quotient. The difference quotient from three directions.

(a) Steps h of length 0.2 from the point z0 = 1 + 0.5i in the directions alpha = 0, pi/4 and pi/2 (arrows), on the
circle |h| = 0.2 (dashed). (b) The quotients (f(z0 + h) - f(z0))/h in the plane of their values. For f = conj(z) the
quotient is conj(h)/h = e^{-2i alpha}: 1, -i and -1 for the three steps (dots), and the whole unit circle as alpha
goes round, for every length of h. For f = z^2 it is 2 z0 + h: the three dots on the circle of radius 0.2 round
2 + i (dashed), which shrinks to the point 2 + i as h -> 0 (asserted).
"""

import numpy as np
from _f4_01 import zaxes

from phb.figlib import WIDE, figure, style

Z0, R = 1 + 0.5j, 0.2
ALPHAS = [0.0, np.pi / 4, np.pi / 2]
HS = [R * np.exp(1j * al) for al in ALPHAS]
QBAR = [np.conj(h) / h for h in HS]
QSQ = [((Z0 + h) ** 2 - Z0 ** 2) / h for h in HS]
assert np.allclose(QBAR, [1, -1j, -1]) and np.allclose(QSQ, [2 * Z0 + h for h in HS])

ALT = ("(a) Near the point z0, three arrows of the same short length point to the right, up and to the right, and "
       "up, ending on a small dashed circle round z0. (b) The plane of the values of the quotient. A unit circle "
       "round the origin carries three dots, at 1, at minus i and at minus 1: the quotients of z bar for the three "
       "steps. Far to the upper right a small dashed circle round the point 2 + i carries three coloured dots: the "
       "quotients of z squared, close together round 2 + i.")


@figure("f4-01-difference-quotient", size=(WIDE, 2.0), panels=2, ratios=(0.75, 1.25), share=False, alt=ALT)
def difference_quotient(a, b):
    a.view(0.55, 1.45, 0.15, 0.95)
    a.circle((Z0.real, Z0.imag), R, color="muted", width=style.CTRL, dash="dashed")
    for h in HS:
        a.arrow((Z0.real, Z0.imag), (Z0.real + h.real, Z0.imag + h.imag), color="ink", width=style.VECTOR)
    a.label((Z0.real + 0.21, Z0.imag), "h", pos="right")
    a.label((Z0.real + 0.15, Z0.imag + 0.15), "h", pos="above right")
    a.label((Z0.real, Z0.imag + 0.21), "h", pos="above")
    a.point((Z0.real, Z0.imag), "z_0", pos="below left", r=2.0)
    a.caption = "steps from one point"

    b.view(-1.6, 2.65, -1.5, 1.85)
    zaxes(b, -1.4, 2.4, -1.3, 1.6, zero="")
    b.circle((0.0, 0.0), 1.0, color="ink", width=style.VECTOR)
    for q, name, pos in zip(QBAR, ["1", "-i", "-1"], ["below right", "below right", "below left"]):
        b.point((q.real, q.imag), name, pos=pos, r=2.0)
    b.circle((2.0, 1.0), R, color="muted", width=style.CTRL, dash="dashed")
    for q in QSQ:
        b.point((q.real, q.imag), r=2.0, color="accent")
    b.point((2.0, 1.0), r=1.2, color="accent", hollow=True)
    b.label((2.0, 1.25), "f = z^2", pos="above", color="accent")
    b.label((-0.8, 0.8), "f = \\bar{z}", pos="above left")
    b.caption = "the quotients"
