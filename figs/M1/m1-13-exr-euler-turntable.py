"""M1, Chapter 13, problem figure fig:exr-euler-turntable. A turntable starts from rest and speeds up at the steady
angular acceleration dOmega/dt. A coin lies at the distance r from the axis. In the frame of the turntable, which forces
act on the coin, and when does it start to slide?"""

import math

from phb.figlib import HALF, figure, style, tint

from _m1_13 import rot

ALT = ("A turntable seen from above with a coin on it at the distance r from the centre. A curved arrow shows the "
       "turn, anticlockwise, with the labels Omega of t and its rate of change.")


@figure("m1-13-exr-euler-turntable", size=(HALF, 2.3), alt=ALT)
def turntable(c):
    c.circle((0, 0), 2.0, color="ink", width=style.VECTOR, fill=tint("muted", 0.88))
    for rr in (1.4, 0.8):
        c.circle((0, 0), rr, color="muted", width=style.CONSTR)
    c.circle((0, 0), 0.12, color="ink", width=style.CTRL, fill="white")
    p = rot((1.3, 0.0), math.radians(30))
    c.circle(p, 0.16, color="accent", width=style.VECTOR, fill=tint("accent", 0.55))
    c.segment((0, 0), p, color="ink", width=style.CTRL)
    c.label(rot((0.45, 0.0), math.radians(30)), "r", pos="above left")
    c.arc((0, 0), 2.3, 100, 160, color="ink", width=style.CTRL, arrow="->")
    c.label(rot((2.3, 0.0), math.radians(130)), "\\Omega(t),\\ \\dot\\Omega", pos="above left")
