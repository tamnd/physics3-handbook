"""M1, Chapter 8, fig:door-push. A door of width 0.80 m seen from above, hinged at O. (a) A push of 10 N at right
angles to the door at 0.75 m from the hinge, and the same push at 0.20 m. (b) The torque tau = r F sin phi of a 10 N
push against the distance r from the hinge, for phi = 90, 60 and 30 degrees. Close to the hinge no push turns the
door much."""

import math

from _m1_08 import Frame

from phb.figlib import WIDE, figure, style, tint

ALT = ("(a) A door seen from above, a long thin rectangle hinged at O on a wall. Two arrows of the same length push "
       "on it at right angles: one near the free edge at 0.75 m, one near the hinge at 0.20 m. (b) A graph of torque "
       "against the distance from the hinge, from 0 to 0.8 m, for a push of 10 N. Three straight lines start at "
       "zero: for a push at 90 degrees the line reaches 8 N m at the edge, for 60 degrees about 6.9 N m, and for 30 "
       "degrees 4 N m.")

W, F = 0.80, 10.0
TAU_EDGE = {phi: W * F * math.sin(math.radians(phi)) for phi in (90, 60, 30)}
assert [round(TAU_EDGE[p], 2) for p in (90, 60, 30)] == [8.0, 6.93, 4.0]
assert abs(0.75 * F - 7.5) < 1e-12 and abs(0.20 * F - 2.0) < 1e-12


@figure("m1-08-door-push", size=(WIDE, 2.2), alt=ALT)
def door(c):
    s = 3.0      # drawing units per metre
    c.segment((0, -0.6), (0, 0.9), color="ink", width=style.VECTOR)
    for k in range(7):
        y = -0.55 + 0.22 * k
        c.segment((0, y), (-0.16, y - 0.16), color="muted", width=style.CONSTR)
    c.polygon([(0, 0), (s * W, 0), (s * W, 0.1), (0, 0.1)], fill=tint("muted", 0.75), color="ink", width=style.VECTOR)
    c.circle((0, 0.05), 0.06, color="ink", width=style.VECTOR, fill="white")
    c.label((0, 0.05), "O", pos="above left")
    for r, lab in ((0.75, r"0.75\ \mathrm{m}"), (0.20, r"0.20\ \mathrm{m}")):
        x = s * r
        c.arrow((x, -0.85), (x, -0.02), color="accent", width=style.CURVE)
        c.label((x, -0.85), lab, pos="below", size="footnotesize")
    c.label((s * 0.475, -0.45), r"10\ \mathrm{N}", pos="center", color="accent", size="footnotesize")
    c.text((-0.3, 1.25), "(a)", pos="right")
    f = Frame(c, (0, 0.9), (0, 9.0), (3.4, -1.0, 6.2, 1.2))
    f.axes(xlabel=r"r\ (\mathrm{m})", ylabel=r"\tau\ (\mathrm{N\,m})", xticks=(0.2, 0.4, 0.6, 0.8),
           yticks=(2, 4, 6, 8))
    for phi, col in ((90, "accent"), (60, "ink"), (30, "muted")):
        c.curve([f(0, 0), f(W, TAU_EDGE[phi])], color=col)
        c.label(f(W, TAU_EDGE[phi]), f"{phi}^\\circ", pos="right", color=col, size="footnotesize")
    c.text((3.0, 1.25), "(b)", pos="right")
