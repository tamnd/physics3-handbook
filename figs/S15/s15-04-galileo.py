"""S15, Chapter 4, fig:cen-galileo (sec:cen-pendulum). Galileo's pegged pendulum, redrawn from Fig. 46 of the Third
Day of Two New Sciences (galileo1638, Crew and de Salvio, p. 171) with his letters. A thread of 2 units (GA_L of
_s15_04a.py) hangs from the nail A to the ball at its lowest point B; the level line CD is 0.8 units above B
(GA_CD). The ball is drawn at C, let go there, on the thread AC; the arc CBD about A is drawn dashed. The nails E
(0.6 below A) and F (1.0 below A) stand on AB, and the arcs BG about E and BI about F end on CD.
"""

import math

import numpy as np

from _s15_04a import GA_CD, GA_E, GA_F, GA_L

from phb.figlib import figure, style
from phb.figlib import physics as ph

A = np.array([0.0, 0.0])
B = np.array([0.0, -GA_L])
YCD = -GA_L + GA_CD
XC = math.sqrt(GA_L ** 2 - YCD ** 2)


def arc_end(nail_y):
    """The angle (degrees) at which the arc about a nail at (0, nail_y) through B meets the line CD."""
    r = nail_y + GA_L
    return math.degrees(math.asin((YCD - nail_y) / r)), r


ALT = ("A point A at the top with a vertical line, the thread, down to a point B. A level line runs across from C on "
       "the left to D on the right, below A and above B. A ball hangs at C on a straight thread from A. A dashed arc "
       "about A runs from C down through B and up to D. Two points E and F lie on the thread between A and B, F "
       "below E. A smaller arc runs from B up to G on the level line, and a still smaller arc runs from B up to I on "
       "the level line, with I nearer the thread than G.")


@figure("s15-04-galileo", size=(3.0, 2.6), alt=ALT)
def galileo(c):
    C, D = np.array([-XC, YCD]), np.array([XC, YCD])
    c.path([tuple(C - (0.15, 0.0)), tuple(D + (0.15, 0.0))], color="ink", width=style.CTRL)
    c.path([tuple(A), tuple(B)], color="ink", width=style.CTRL)
    c.path([tuple(A), tuple(C)], color="ink", width=style.CTRL)
    a0 = math.degrees(math.atan2(C[1], C[0]))
    a1 = math.degrees(math.atan2(D[1], D[0]))
    c.arc(tuple(A), GA_L, a0, a1, color="muted", width=style.CTRL, dash="dashed")
    ends = {}
    for name, end, depth in (("E", "G", GA_E), ("F", "I", GA_F)):
        ang, r = arc_end(-depth)
        n = np.array([0.0, -depth])
        c.arc(tuple(n), r, -90.0, ang, color="ink", width=style.VECTOR)
        ends[end] = n + r * np.array([math.cos(math.radians(ang)), math.sin(math.radians(ang))])
        c.point(tuple(n), r=1.8)
        c.label(tuple(n), rf"\mathrm{{{name}}}", pos="left", gap=4)
    ph.ball(c, tuple(C), r=0.09, fill="muted", k=0.7)
    c.point(tuple(A), r=1.8)
    c.label(tuple(A), r"\mathrm{A}", pos="above", gap=4)
    c.label(tuple(B), r"\mathrm{B}", pos="below", gap=4)
    c.label(tuple(C), r"\mathrm{C}", pos="above left", gap=7)
    c.label(tuple(D + (0.15, 0.0)), r"\mathrm{D}", pos="right", gap=3)
    for name, p in ends.items():
        c.label(tuple(p), rf"\mathrm{{{name}}}", pos="above", gap=4)
