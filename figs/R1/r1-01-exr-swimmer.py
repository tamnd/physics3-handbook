"""R1, Chapter 1, fig:gal-exr-swimmer, for exr:gal-swimmer. A river 60 m wide flows to the right at 0.75 m/s. A
swimmer at A swims at 1.25 m/s relative to the water. Path 1 goes straight across to B and back, path 2 goes 60 m
upstream along the bank to C and back. The answers (solutions.md): 120 s across, 150 s along; 0.75/1.25 = 3/5 makes
a 3-4-5 triangle.
"""

import math

from _r1_01 import boat_across, boat_along

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

D, U, W = 60.0, 1.25, 0.75
assert abs(math.sqrt(U ** 2 - W ** 2) - 1.0) < 1e-12
assert abs(boat_across(D, U, W) - 120.0) < 1e-9 and abs(boat_along(D, U, W) - 150.0) < 1e-9
S = 0.03                          # drawing units per metre

ALT = ("A river 60 metres wide between two banks, flowing to the right at 0.75 metres per second. The point A is on "
       "the near bank, B straight across on the far bank, and C 60 metres upstream of A, to the left, on the near "
       "bank. Path 1 runs from A across to B and back; path 2 runs from A along the bank to C and back.")


@figure("r1-01-exr-swimmer", size=(0.8 * WIDE, 1.8), alt=ALT)
def swimmer(c):
    h = D * S
    c.polygon([(-0.4, 0), (3.25, 0), (3.25, h), (-0.4, h)], color=None, fill=tint("series1", 0.85))
    for y in (0.0, h):
        c.segment((-0.4, y), (3.25, y), color="ink", width=ph.PART)
    c.arrow((0.0, h - 0.3), (0.6, h - 0.3), color="series1", width=style.VECTOR)
    c.label((0.3, h - 0.3), r"0.75\ \mathrm{m/s}", pos="below", color="series1")
    A, B, C = (3.0, 0.0), (3.0, h), (3.0 - D * S, 0.0)
    c.point(A, "A", pos="below", r=2.2)
    c.point(B, "B", pos="above", r=2.2)
    c.point(C, "C", pos="below", r=2.2)
    c.path([(A[0] - 0.1, 0.05), (B[0] - 0.1, h - 0.05)], color="series2", width=1.1, arrow="<->")
    c.label((A[0] - 0.1, h / 2), "1", pos="left", color="series2")
    c.path([(A[0] - 0.05, 0.18), (C[0] + 0.05, 0.18)], color="series2", width=1.1, arrow="<->", dash="dashed")
    c.label(((A[0] + C[0]) / 2, 0.18), "2", pos="above", color="series2")
    ph.dimension(c, (A[0], -0.35), (C[0], -0.35), r"60\ \mathrm{m}", offset=0.0)
    ph.dimension(c, (3.5, h), (3.5, 0.0), r"60\ \mathrm{m}", offset=0.0)
