"""E3, Chapter 2, fig:rfr-fibre (eq:rfr-na). A step-index fibre cut along its axis: the core of index n1 between two
bands of cladding of index n2 < n1, the flat end on the left in air.

The numbers of the text (asserted): n1 = 1.480 and n2 = 1.460 give sin(theta_c) = 0.9865, theta_c = 80.6 degrees, so
the rays within 90 - 80.6 = 9.4 degrees of the axis are kept; n1^2 - n2^2 = 0.0588, NA = sqrt(0.0588) = 0.24249 (the
text gives 0.242) and theta_a = 14.0 degrees.

The drawing: at the real 9.4 degrees the zig-zag would be too flat to read, so the angles in the core are drawn larger
(the caption says so). The drawing keeps n1 = 1.48 and takes a cladding of n2 = 1.48 cos 35 = 1.212, so that the
steepest kept ray runs at 35 degrees in the core, theta_c = 55 degrees and theta_a = 58.1 degrees (asserted). The kept
ray enters at 27.2 degrees from the axis, runs at 18 degrees in the core and meets the boundary at 72 degrees > 55
degrees, so it is reflected at each meeting (two reflections shown). The steeper ray (dashed) enters at 75 degrees,
runs at 40.7 degrees and meets the boundary at 49.3 degrees < 55 degrees: a thin part is reflected and the rest
leaves into the cladding at 67.7 degrees from the normal. Thin dashed lines in the air show the acceptance cone; at the
second reflection a thin line at theta_c from the normal shows the critical angle.
"""

import math

import numpy as np

from _e3_02 import W, mark, ray
from phb.figlib import figure, style

# ---------------------------------------------------------------------------------------------- the numbers of the text
N1, N2 = 1.480, 1.460
TC_REAL = math.degrees(math.asin(N2 / N1))
NA_REAL = math.sqrt(N1 ** 2 - N2 ** 2)
TA_REAL = math.degrees(math.asin(NA_REAL))
assert round(N2 / N1, 4) == 0.9865 and round(TC_REAL, 1) == 80.6 and round(90 - TC_REAL, 1) == 9.4
assert round(N1 ** 2 - N2 ** 2, 4) == 0.0588 and round(NA_REAL, 3) == 0.242 and round(TA_REAL, 1) == 14.0
assert abs(math.degrees(math.asin(N1 * math.sin(math.radians(90 - TC_REAL)))) - TA_REAL) < 1e-9

# ---------------------------------------------------------------------------------------------- the drawing
TMAX = 35.0                                     # the steepest kept ray in the core, as drawn
N2D = N1 * math.cos(math.radians(TMAX))
TCD = math.degrees(math.asin(N2D / N1))
TAD = math.degrees(math.asin(N1 * math.sin(math.radians(TMAX))))
assert round(N2D, 3) == 1.212 and round(TCD, 1) == 55.0 and round(TAD, 1) == 58.1

TK_CORE = 18.0                                  # the kept ray in the core
TK_AIR = math.degrees(math.asin(N1 * math.sin(math.radians(TK_CORE))))
TS_AIR = 75.0                                   # the steeper ray in the air
TS_CORE = math.degrees(math.asin(math.sin(math.radians(TS_AIR)) / N1))
TS_OUT = math.degrees(math.asin(N1 * math.cos(math.radians(TS_CORE)) / N2D))
assert round(TK_AIR, 1) == 27.2 and 90 - TK_CORE > TCD and TK_AIR < TAD
assert round(TS_CORE, 1) == 40.7 and 90 - TS_CORE < TCD and round(TS_OUT, 1) == 67.7

A_CORE, B_CLAD, XL = 0.6, 1.05, 6.4             # the half-width of the core, of the cladding; the length shown
O = np.array([0.0, 0.0])


def d(deg):
    return np.array([math.cos(math.radians(deg)), math.sin(math.radians(deg))])


def zigzag(t, x_end):
    """The kept ray from O at t degrees up from the axis, reflected at y = +-A_CORE, to x = x_end."""
    pts, p, s = [O], O.copy(), 1.0
    k = math.tan(math.radians(t))
    while True:
        x = p[0] + (s * A_CORE - p[1]) / (s * k)
        if x >= x_end:
            pts.append(np.array([x_end, p[1] + s * k * (x_end - p[0])]))
            return pts
        p = np.array([x, s * A_CORE])
        pts.append(p)
        s = -s


KEPT = zigzag(TK_CORE, XL)
assert len(KEPT) == 4                           # O, two reflections, the end
R = KEPT[2]                                     # the reflection where theta_c is marked (on the lower boundary)
H1 = np.array([A_CORE / math.tan(math.radians(TS_CORE)), A_CORE])
H2 = np.array([H1[0] + 2 * A_CORE / math.tan(math.radians(TS_CORE)), -A_CORE])
OUT1 = H1 + (B_CLAD - A_CORE) / math.cos(math.radians(TS_OUT)) * d(90 - TS_OUT)
OUT2 = H2 + (B_CLAD - A_CORE) / math.cos(math.radians(TS_OUT)) * d(TS_OUT - 90)

ALT = ("A long strip seen in section: the core of index n 1 in the middle, shaded darker, between two bands of "
       "cladding of index n 2, shaded lighter; the flat end of the fibre is on the left, in air. Two thin dashed "
       "lines in the air meet at the centre of the end and show the acceptance cone, of half-angle theta a. A ray "
       "inside the cone enters the end, bends towards the axis, and zig-zags along the core, reflected twice at the "
       "boundary with the cladding; at the second reflection a dashed normal and a thin line mark the critical "
       "angle theta c, and the ray meets the boundary further from the normal than this line. A steeper dashed ray "
       "enters outside the cone; at the boundary most of it leaves into the cladding and a thin part is reflected.")


@figure("e3-02-fibre", size=(W(1.0), 2.0), alt=ALT)
def fibre(c):
    c.view(-2.15, 6.55, -1.3, 1.4)
    c.region([(0, -B_CLAD), (XL, -B_CLAD), (XL, B_CLAD), (0, B_CLAD)], color="muted", k=0.92)
    c.region([(0, -A_CORE), (XL, -A_CORE), (XL, A_CORE), (0, A_CORE)], color="muted", k=0.74)
    for y in (A_CORE, -A_CORE):
        c.segment((0, y), (XL, y), color="ink", width=style.CTRL)
    for y in (B_CLAD, -B_CLAD):
        c.segment((0, y), (XL, y), color="ink", width=style.VECTOR)
    c.segment((0, -B_CLAD), (0, B_CLAD), color="ink", width=style.VECTOR)
    c.segment((-1.9, 0), (3.0, 0), color="muted", width=style.CONSTR, dash="dash dot")

    # the acceptance cone in the air
    for s in (1, -1):
        c.segment(O, O + 1.35 * d(180 - s * TAD), color="muted", width=style.CTRL, dash="dashed")
    mark(c, O, O + d(180), O + d(180 - TAD), r"\theta_\mathrm{a}", r=24)

    # the kept ray
    ray(c, O - 2.0 * d(TK_AIR), O, width=style.VECTOR)
    for p, q in zip(KEPT[:-1], KEPT[1:], strict=True):
        ray(c, p, q, width=style.VECTOR, at=0.5)

    # the critical angle at the second reflection
    c.segment(R + (0, -0.42), R + (0, 0.95), color="muted", width=style.CTRL, dash="dashed")
    c.segment(R, R + 0.95 * d(90 + TCD), color="muted", width=style.CTRL)
    mark(c, R, R + (0, 1), R + d(90 + TCD), r"\theta_\mathrm{c}", r=26)

    # the steeper ray: partly reflected (thin), mostly lost into the cladding
    ray(c, O - 1.25 * d(TS_AIR), O, width=style.VECTOR, dash="dashed", at=0.6)
    ray(c, O, H1, width=style.VECTOR, dash="dashed", arrow=False)
    ray(c, H1, OUT1, width=style.VECTOR, dash="dashed", arrow=False)
    ray(c, H1, H2, width=style.CONSTR, dash="dashed", arrow=False)
    ray(c, H2, OUT2, width=style.CONSTR, dash="dashed", arrow=False)

    c.text((3.2, (A_CORE + B_CLAD) / 2), "cladding", pos="left")
    c.label((3.2, (A_CORE + B_CLAD) / 2), "n_2", pos="right")
    c.text((4.2, 0.3), "core", pos="left")
    c.label((4.2, 0.3), "n_1", pos="right")
    c.text((-1.85, 0.75), "air", pos="right")
