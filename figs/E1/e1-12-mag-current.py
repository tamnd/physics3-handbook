"""E1, Chapter 12, fig:mxw-mag-current. The bound current of a magnetized material (the current density curl M of
Chapter 9, in the equation of der:mxw-matter). (a) A cross-section of a uniformly magnetized rod, M out of the page,
cut into small cells; the atomic currents of each cell go round it anticlockwise. On each inner side two neighbouring
cells carry equal currents in opposite directions, which cancel; on the outer sides nothing cancels, and a current
goes round the edge (accent). (b) The same rod cut along its axis, M along the rod: the bound current flows round
the surface like the current of a solenoid, out of the page on top and into it below. Inside a uniform M the curl
is zero; the bound current is where M stops."""

from _e1_12 import odot, otimes

from phb.figlib import FULL, figure, style

ALT = ("Two panels. (a) A rectangle, the cross-section of a magnetized rod, is divided into twelve small square "
       "cells in four columns and three rows. Each cell has a small square current loop going anticlockwise. "
       "Where two cells touch, their currents run side by side in opposite directions. A larger loop round the "
       "whole rectangle, drawn in the accent colour, also goes anticlockwise: the current that is left on the "
       "edge. A dot in a circle marks M out of the page. (b) The rod seen from the side, cut along its axis, with "
       "an arrow M along it. Dots in circles along the top edge and crosses in circles along the bottom edge show "
       "a current round the surface, as in a solenoid.")

S = 0.42
NX, NY = 4, 3
INSET = 0.06


def cell(c, x0, y0):
    x1, y1 = x0 + S, y0 + S
    a, b, cc, d = (x0 + INSET, y0 + INSET), (x1 - INSET, y0 + INSET), (x1 - INSET, y1 - INSET), (x0 + INSET, y1 - INSET)
    c.path([a, b, cc, d], color="ink", width=style.CTRL, closed=True)
    for p, q in ((a, b), (b, cc), (cc, d), (d, a)):
        m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        u = ((q[0] - p[0]) * 0.05, (q[1] - p[1]) * 0.05)
        c.arrow((m[0] - u[0], m[1] - u[1]), (m[0] + u[0], m[1] + u[1]), color="ink", width=style.CTRL)


@figure("e1-12-mag-current", size=(FULL, 2.2), panels=2, cols=2, alt=ALT)
def mag_current(a, b):
    a.view(-1.5, 1.5, -1.05, 1.05)
    x0, y0 = -NX * S / 2, -NY * S / 2
    for i in range(NX):
        for j in range(NY):
            cell(a, x0 + i * S, y0 + j * S)
    e = 0.1
    xa, xb, ya, yb = x0 - e, -x0 + e, y0 - e, -y0 + e
    a.rounded_rect(xa, ya, xb, yb, 0.08, color="accent", width=style.CURVE)
    for p, q in (((-0.05, ya), (0.05, ya)), ((xb, -0.05), (xb, 0.05)), ((0.05, yb), (-0.05, yb)),
                 ((xa, 0.05), (xa, -0.05))):
        a.arrow(p, q, color="accent", width=style.CURVE)
    odot(a, (1.25, 0.85), r=0.08)
    a.label((1.25, 0.85), r"\mathbf{M}", pos="left")
    a.caption = "inner currents cancel"

    b.view(-1.5, 1.5, -1.05, 1.05)
    b.rounded_rect(-1.2, -0.4, 1.2, 0.4, 0.05, color="ink", width=style.VECTOR)
    b.arrow((-0.6, 0), (0.6, 0), color="ink", width=style.CURVE)
    b.label((0.6, 0), r"\mathbf{M}", pos="right")
    for x in (-0.9, -0.45, 0.0, 0.45, 0.9):
        odot(b, (x, 0.53), r=0.08, color="accent")
        otimes(b, (x, -0.53), r=0.08, color="accent")
    b.text((0, 0.75), "bound current", color="accent", size="footnotesize")
    b.caption = "a current on the surface"
