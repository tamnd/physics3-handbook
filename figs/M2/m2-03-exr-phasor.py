"""M2, Chapter 3, fig:rsn-exr-phasor. A closed triangle of the equation of motion to read (exr:rsn-read-phasor).

The three terms of the equation of motion per unit of the amplitude, as in fig:rsn-phasor, drawn to scale on a grid
of 0.1 omega0^2: the spring term 1, the inertia term -u^2 = -1.44 (u = 1.2), the drag term u/Q = 0.24 (Q = 5), and
the force F0/(m A) closing the triangle, of length sqrt(0.44^2 + 0.24^2) = 0.501. So A = 1.996 F0/k and the lag is
180 - 28.6 = 151.4 degrees. The arrows carry no names of their sizes: the reader measures them on the grid.
"""

import math

from phb.figlib import FULL, figure, style

U, Q = 1.2, 5.0
INERT, DRAG = -U * U, U / Q
F = math.hypot(1 + INERT, DRAG)
assert round(F, 3) == 0.501 and round(180 - math.degrees(math.atan2(DRAG, -(1 + INERT))), 1) == 151.4

ALT = ("Three arrows tip to tail on a square grid of 0.1 units, with a fourth arrow closing the triangle. The first "
       "arrow runs from the origin along the real axis to 1. The second runs back from 1 to minus 0.44. The third "
       "runs up from there to a height of 0.24. The closing arrow runs from the origin to that last tip, up and "
       "to the left. The arrows are named spring, inertia, drag and force.")


@figure("m2-03-exr-phasor", size=(FULL, 2.0), alt=ALT)
def exr_phasor(c):
    x0, x1, y0, y1 = -0.6, 1.1, -0.1, 0.4
    for i in range(-6, 12):
        c.segment((0.1 * i, y0), (0.1 * i, y1), color="light", width=0.3)
    for j in range(-1, 5):
        c.segment((x0, 0.1 * j), (x1, 0.1 * j), color="light", width=0.3)
    c.segment((x0, 0), (x1 + 0.05, 0), color="muted", width=style.AXIS)
    c.segment((0, y0), (0, y1 + 0.03), color="muted", width=style.AXIS)
    c.text((x1 + 0.05, 0), "Re", pos="right", color="mutedtext")
    c.text((0, y1 + 0.03), "Im", pos="above", color="mutedtext")
    c.label((0, 0), "0", pos="below left", color="mutedtext", size="footnotesize")
    c.label((1, 0), "1", pos="below", color="mutedtext", size="footnotesize")
    e = 0.012
    c.arrow((0, 0), (1, 0), color="series1", width=1.2)
    c.text((0.75, 0), "spring", pos="below", color="series1")
    c.arrow((1, e), (1 + INERT, e), color="series2", width=1.2)
    c.text((0.75, e), "inertia", pos="above", color="series2")
    c.arrow((1 + INERT, e), (1 + INERT, e + DRAG), color="series3", width=1.2)
    c.text((1 + INERT, e + DRAG / 2), "drag", pos="left", color="series3")
    c.arrow((0, 0), (1 + INERT, e + DRAG), color="ink", width=1.4)
    c.text((-0.25, 0.25), "force", pos="above", color="ink")
    c.view(x0 - 0.05, x1 + 0.25, y0 - 0.05, y1 + 0.1)
