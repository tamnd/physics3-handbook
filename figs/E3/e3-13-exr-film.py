"""E3, Chapter 13, fig:lim-exr-film. A thin film of silver on a plate of glass: most light is reflected.

A sketch, not to scale, in the units of the drawing. The glass fills -1.6 < x < 1.6, -0.9 < y < -0.1 (tinted), and
the silver film, drawn far thicker than it is, the band -0.1 < y < 0 (dark). A ray comes down from the upper left at
35 degrees from the normal to O = (0, 0). A thick reflected ray leaves to the upper right at the same angle (asserted
by symmetry of the directions); a thin dotted ray goes on through the film and the glass, bent towards the normal with
sin(theta_g) = sin(35 degrees)/1.5 in the glass, to show the little light that comes through.
"""

import math

import numpy as np

from _e3_02 import glass, unit
from _e3_13 import W
from phb.figlib import figure, style

TH = 35.0
TG = math.degrees(math.asin(math.sin(math.radians(TH)) / 1.5))
assert 22 < TG < 23
O = np.array([0.0, 0.0])
T = 0.1
L = 1.1
A = O + L * unit(90 + TH)
R = O + L * unit(90 - TH)
assert abs(A[1] - R[1]) < 1e-12 and abs(A[0] + R[0]) < 1e-12
Q = np.array([0.0, -T])
G = Q + 0.8 / math.cos(math.radians(TG)) * unit(-90 + TG)

ALT = ("A sketch, not to scale. A plate of glass carries a thin dark film of silver on its top face. A ray comes down "
       "from the upper left onto the film. A strong reflected ray leaves to the upper right. A faint dotted ray goes on "
       "through the film and the glass, standing for the little light that the film lets through.")


@figure("e3-13-exr-film", size=(W(0.7), 1.4), alt=ALT)
def exr_film(c):
    glass(c, [(-1.6, -T), (1.6, -T), (1.6, -0.9), (-1.6, -0.9)])
    c.polygon([(-1.6, -T), (1.6, -T), (1.6, 0.0), (-1.6, 0.0)], fill="ink!55", color="ink", width=style.CONSTR)
    c.segment((0.0, 0.0), (0.0, 0.85), color="muted", width=style.CONSTR, dash="dashed")
    c.arrow(A, A + 0.6 * (O - A), color="accent", width=style.VECTOR)
    c.segment(A + 0.6 * (O - A), O, color="accent", width=style.VECTOR)
    c.arrow(O, R, color="accent", width=style.VECTOR)
    c.segment(O, Q, color="accent", width=style.CONSTR, dash="dotted")
    c.arrow(Q, G, color="accent", width=style.CONSTR, dash="dotted")
    c.text(R, "reflected", pos="right", gap=3)
    c.text(G, "passed", pos="right", gap=3)
    c.text((-1.1, 0.0), "silver", pos="above", gap=2)
    c.text((-1.1, -0.55), "glass", pos="center")
