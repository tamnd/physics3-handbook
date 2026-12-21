"""F3, Chapter 4, fig:mul-misc-axis. One uniform disc and three axes: the moment of inertia depends on the axis.

Top: a uniform disc of radius R in a light oblique view (a flat ellipse with its edge), with three axes: (1) through
the centre at a right angle to the disc, (2) along a diameter and (3) parallel to (1) through a point of the rim
(accent). Each factor I/(MR^2) is the mean of the squared distance from the axis over the disc, computed by
Gauss-Legendre quadrature in polar coordinates: 1/2, 1/4 and 3/2 (asserted to 1e-12), and they obey the rules of the
text, 1.5 = 0.5 + 1 (parallel axes) and 0.25 = 0.5/2 (perpendicular axes; asserted). Bottom: the three factors as
horizontal bars on one scale from 0 to 1.6, centre 0.5, diameter 0.25 and rim 1.5 (accent).
"""

import math

import numpy as np

from phb.figlib import figure, style, tint

XG, WG = np.polynomial.legendre.leggauss(40)
RS, WR = (XG + 1) / 2, WG / 2                         # r on [0, 1]
PS, WP = math.pi * (XG + 1), math.pi * WG             # phi on [0, 2 pi]
RR, PP = np.meshgrid(RS, PS, indexing="ij")
DM = np.outer(WR, WP) * RR / math.pi                  # dm/M = r dr dphi / pi, for R = 1
X, Y = RR * np.cos(PP), RR * np.sin(PP)
assert abs(DM.sum() - 1) < 1e-12
CENTRE = float((DM * (X ** 2 + Y ** 2)).sum())
DIAMETER = float((DM * Y ** 2).sum())                 # the axis along the x diameter
RIM = float((DM * ((X - 1) ** 2 + Y ** 2)).sum())     # the axis at a right angle to the disc through (1, 0)
assert abs(CENTRE - 0.5) < 1e-12 and abs(DIAMETER - 0.25) < 1e-12 and abs(RIM - 1.5) < 1e-12
assert abs(RIM - (CENTRE + 1)) < 1e-12 and abs(DIAMETER - CENTRE / 2) < 1e-12

FLAT = 0.33                                           # the ratio of the axes of the disc seen from above
TH = 0.09                                             # the thickness of the disc in the drawing
O = np.array([0.0, 0.0])
DX = 0.75                                             # the disc is drawn moved to the right by DX
TOP, BOTTOM = 1.05, -0.8                              # the ends of the vertical axes
DIAM = 110.0                                          # the direction of the diameter axis in the plane of the disc
BAR0, BARY, SCALE = -0.55, -1.25, 2.3                 # the start, the top row and the length of 1 MR^2 of the bars

ALT = ("Top: a uniform disc of radius R lying flat, seen slightly from above, with three axes. Axis 1, dashed, "
       "stands vertically through the centre, at a right angle to the disc, labelled one half M R squared. Axis 2, "
       "dashed, lies in the disc along a diameter and sticks out of the rim at both sides, labelled one quarter M R "
       "squared. Axis 3, in the accent colour, stands vertically through a point of the rim, parallel to axis 1, "
       "labelled three halves M R squared. Bottom: three horizontal bars on one scale from 0 to 1.6 in units of M R "
       "squared: centre 0.5, diameter 0.25 and rim 1.5, the last in the accent colour and six times as long as the "
       "diameter bar.")


def ell(t0, t1, dy=0.0, n=91):
    t = np.radians(np.linspace(t0, t1, n))
    return np.stack([DX + np.cos(t), FLAT * np.sin(t) + dy], axis=1)


@figure("f3-04-misc-axis", size=(4.3, 2.9), alt=ALT)
def misc_axis(c):
    o = O + (DX, 0)
    # the disc: its edge (the front half of the side), then the top face
    c.polygon(np.vstack([ell(180, 360), ell(360, 180, -TH)]), fill=tint("ink", 0.62), width=style.CONSTR)
    c.polygon(ell(0, 360, n=145), fill=tint("ink", 0.85), width=style.CONSTR)
    # (1) through the centre at a right angle: visible above the face and below the edge
    c.segment(o, o + (0, TOP), color="ink", width=style.VECTOR, dash="dashed")
    c.segment(o + (0, -FLAT - TH), o + (0, BOTTOM), color="ink", width=style.VECTOR, dash="dashed")
    c.point(o, r=1.2)
    c.label(o + (0, TOP), "\\tfrac12 MR^2", pos="above", gap=2)
    # (2) along a diameter, in the plane of the disc
    u = np.array([math.cos(math.radians(DIAM)), FLAT * math.sin(math.radians(DIAM))])
    c.segment(o - 1.55 * u, o + 1.55 * u, color="ink", width=style.VECTOR, dash="dashed")
    c.label(o + 1.55 * u, "\\tfrac14 MR^2", pos="left", gap=3)
    # (3) parallel to (1) through the rim point (1, 0)
    rim = o + (1, 0)
    c.segment(rim + (0, BOTTOM), rim + (0, TOP), color="accent", width=style.VECTOR)
    c.point(rim, color="accent", r=1.6)
    c.label(rim + (0, TOP), "\\tfrac32 MR^2", pos="above", gap=2, color="accent")
    c.segment(o, o - (1, 0), color="ink", width=style.CTRL)
    c.label(o - (0.5, 0), "R", pos="below", gap=1.5)

    # the bars, on one scale
    rows = (("centre", CENTRE, "ink"), ("diameter", DIAMETER, "ink"), ("rim", RIM, "accent"))
    h, step = 0.2, 0.32
    for k, (name, v, col) in enumerate(rows):
        y = BARY - k * step
        c.polygon([(BAR0, y - h / 2), (BAR0 + SCALE * v, y - h / 2), (BAR0 + SCALE * v, y + h / 2),
                   (BAR0, y + h / 2)], fill=tint(col, 0.72) if col == "ink" else tint(col, 0.6),
                  color=col, width=style.CONSTR)
        c.text((BAR0, y), name, pos="left", gap=4)
        c.label((BAR0 + SCALE * v, y), f"{v:g}", pos="right", gap=3)
    ya = BARY - 2 * step - h / 2 - 0.12
    c.arrow((BAR0, ya), (BAR0 + 1.6 * SCALE + 0.15, ya), color="ink", width=style.AXIS)
    for v in (0, 0.5, 1.0, 1.5):
        c.tick((BAR0 + SCALE * v, ya), (0, 1))
        c.label((BAR0 + SCALE * v, ya), f"{v:g}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label((BAR0 + 1.6 * SCALE + 0.15, ya), "I/(MR^2)", pos="right", gap=2)
