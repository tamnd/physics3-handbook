"""E1, Chapter 1, fig:chg-ring. A ring of N charges and a charge Q on its axis.

(a) A ring of radius R with eight positive charges, seen at a slant (the ring is an ellipse with a vertical half axis
0.3 R), and Q on the axis at z = 1.1 R. The forces from the two charges at the ends of the ring are drawn to scale
along the lines from them to Q, each split into an axial part (up) and a sideways part (horizontal); the sideways
parts are equal and opposite. (b) F_z in units of k N q Q / R^2 against u = z/R: u / (1 + u^2)^(3/2), largest at
u = 1/sqrt(2) with 2 / (3 sqrt 3) = 0.385, and the dashed point-charge law 1/u^2, which it meets at large u.
"""

import math

from _e1_01 import Frame, charge

from phb.figlib import FULL, figure, style

FORCE = "series3"   # forces in teal: the accent cannot sit beside the series colours of the charges

R, Z, FLAT = 2.0, 2.2, 0.3


def ring_force(u):
    return u / (1 + u * u) ** 1.5


UMAX = 1 / math.sqrt(2)
assert abs(ring_force(UMAX) - 2 / (3 * math.sqrt(3))) < 1e-12 and round(ring_force(UMAX), 3) == 0.385
assert all(ring_force(UMAX) >= ring_force(i / 100) for i in range(401))
assert abs(ring_force(4) / (1 / 16) - 1) < 0.1     # near the point-charge law at z = 4R

ALT = ("Left: a ring of eight positive charges seen at a slant, with a charge Q on the axis above the centre. The "
       "forces from two opposite ring charges are drawn, each split into an axial part and a sideways part; the "
       "sideways parts cancel. Right: the axial force on Q against z over R, from 0 to 4. It rises from zero, peaks "
       "at z equal R over the square root of 2, and falls; a dashed curve shows the point charge law, which it meets "
       "at large z.")


@figure("e1-01-ring", size=(FULL, 2.6), panels=2, ratios=(1, 1.35), share=False, alt=ALT)
def ring(a, b):
    # (a) the ring at a slant
    pts = [(R * math.cos(t), FLAT * R * math.sin(t)) for t in [2 * math.pi * i / 120 for i in range(121)]]
    a.path(pts[60:], color="muted", width=style.VECTOR)                # the near half
    a.path(pts[:61], color="muted", width=style.VECTOR, dash="dashed")  # the far half
    a.segment((0, -0.2), (0, Z + 1.9), color="muted", width=style.CONSTR, dash="dashed")
    a.label((0, Z + 1.9), "z", pos="above", color="muted")
    a.point((0, 0), r=1.4, color="muted")
    a.segment((0, 0), (R, 0), color="muted", width=style.CONSTR)
    a.label((R / 2, 0), "R", pos="below", size="small", color="muted")
    a.brace((-0.3, 0), (-0.3, Z), "z", size="small")
    Q = (0, Z)
    L = 1.6                        # the drawn length of each force
    r = math.hypot(R, Z)
    for sx in (-1, 1):
        u = (-sx * R / r, Z / r)   # from the ring charge at (sx R, 0) to Q
        tip = (Q[0] + L * u[0], Q[1] + L * u[1])
        a.segment((sx * R, 0), Q, color="muted", width=style.CONSTR, dash="dotted")
        a.arrow(Q, (tip[0], Q[1]), color=FORCE, width=style.CTRL)
        a.arrow(Q, (Q[0], tip[1]), color=FORCE, width=style.CTRL)
        a.segment((tip[0], Q[1]), tip, color="muted", width=style.CTRL, dash="dashed")
        a.arrow(Q, tip, color=FORCE, width=style.VECTOR)
    for i in range(8):
        t = 2 * math.pi * i / 8
        charge(a, (R * math.cos(t), FLAT * R * math.sin(t)), 0.17, +1, size="tiny")
    charge(a, Q, 0.2, +1, size="tiny")
    a.label((Q[0] + 0.19, Q[1] - 0.07), "Q", pos=-20, gap=4)
    a.caption = "a ring of charges"
    # (b) the axial force
    f = Frame(b, (0, 4.3), (0, 0.5), (0, 0, 5.0, 3.0))
    f.axes(xlabel="z/R", ylabel="F_z", xticks=[1, 2, 3, 4], yticks=[0.1, 0.2, 0.3, 0.4])
    b.curve(f.fn(lambda u: min(1 / u ** 2, 0.5), 1 / math.sqrt(0.5), 4.3), color="muted", width=style.VECTOR,
            dash="dashed")
    b.curve(f.fn(ring_force, 0, 4.3), color=FORCE)
    b.segment(f(UMAX, 0), f(UMAX, ring_force(UMAX)), color="muted", width=style.CONSTR, dash="dotted")
    b.point(f(UMAX, ring_force(UMAX)), r=2.0)
    b.label(f(UMAX, 0), "1/\\sqrt{2}", pos="below", size="footnotesize", gap=12)
    b.text(f(1.85, 0.33), "point charge $Nq$", pos="right", size="footnotesize", color="muted")
    b.text(f(1.5, 0.23), "ring", pos="below left", size="footnotesize")
    b.caption = "the force on $Q$"
