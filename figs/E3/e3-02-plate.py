"""E3, Chapter 2, fig:rfr-plate (eq:rfr-plate). A ray meets a glass plate (n = 1.52) of thickness t at 45 degrees and
goes on inside at 27.7 degrees (asserted). It leaves parallel to the incident ray, shifted sideways by s; the dotted
line continues the incident ray.
"""

import math

import numpy as np

from _e3_02 import N_GLASS, W, glass, mark, ray, snell
from phb.figlib import figure, style
from phb.figlib import physics as ph

T = 1.6
TH1 = 45.0
TH2 = snell(TH1, 1.0, N_GLASS)
assert abs(TH2 - 27.7) < 0.05


def down(deg):
    return np.array([math.sin(math.radians(deg)), -math.cos(math.radians(deg))])


A = np.array([0.0, T])
B = A + T / math.cos(math.radians(TH2)) * down(TH2)
START = A - 1.5 * down(TH1)
END = B + 1.6 * down(TH1)
GHOST = A + 2.9 * down(TH1)
FOOT = A + np.dot(B - A, down(TH1)) * down(TH1)
S = float(np.linalg.norm(B - FOOT))
assert abs(S - T * math.sin(math.radians(TH1 - TH2)) / math.cos(math.radians(TH2))) < 1e-9

ALT = ("A horizontal glass plate of thickness t, shaded. A ray comes down from the upper left and meets the top face at "
       "the angle theta 1 from the normal. Inside the glass it goes on at the smaller angle theta 2. At the bottom face "
       "it bends back and leaves at theta 1 again, parallel to the ray that arrived. A dotted line continues the "
       "incident ray straight through the plate. The perpendicular distance between the dotted line and the ray that "
       "leaves is marked s.")


@figure("e3-02-plate", size=(W(0.8), 2.5), alt=ALT)
def plate(c):
    c.view(-1.9, 3.4, -1.7, 2.9)
    glass(c, [(-1.6, 0.0), (3.2, 0.0), (3.2, T), (-1.6, T)])
    c.segment((-1.6, T), (3.2, T), color="ink", width=style.VECTOR)
    c.segment((-1.6, 0.0), (3.2, 0.0), color="ink", width=style.VECTOR)
    for p in (A, B):
        c.segment(p + (0, 0.9), p - (0, 0.9), color="muted", width=style.CTRL, dash="dashed")
    c.segment(A, GHOST, color="muted", width=style.CTRL, dash="dotted")
    ray(c, START, A, width=style.VECTOR)
    ray(c, A, B, width=style.VECTOR)
    ray(c, B, END, width=style.VECTOR)
    mark(c, A, A + (0, 1), START, r"\theta_1", r=22)
    mark(c, A, A - (0, 1), B, r"\theta_2", r=26)
    mark(c, B, B - (0, 1), END, r"\theta_1", r=22)
    ph.dimension(c, FOOT, B, None, offset=0.0)
    c.label((FOOT + B) / 2, "s", pos="above left")
    c.right_angle(FOOT, A, B)
    ph.dimension(c, (-1.6, 0.0), (-1.6, T), "t", offset=0.25)
