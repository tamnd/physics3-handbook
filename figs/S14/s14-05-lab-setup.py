"""S14, Chapter 5, fig:tdm-lab-setup. The set-up of lab:tdm-table-launch, seen from the side (not to scale).

A table with a track (a ruler with a groove) that rests on a stack of books at its upper end and on the table at its
lower end. The marble starts at the height h above the table top, rolls down the track and along the table, and
leaves the edge horizontally. A second ruler lies on the table near the edge for the scale of the video, and a phone
beside the table films the last part of the path. A plumb line hangs from the edge to the floor. The marble falls the
height H of the table top (dashed path) and lands on carbon paper over white paper, at the range R from the point
below the edge. The path is drawn as a parabola, but the drawing is not to scale.
"""

from _s14_04a import ball
from _s14_04b import book
from _s14_05b import table

from phb.figlib import figure, style
from phb.figlib import physics as ph

TOP = 1.9             # the table top in the drawing
EDGE = 3.1            # the edge of the table
XR = 1.0              # the range in the drawing
R = 0.05              # the radius of the marble in the drawing
A = (1.0, TOP + 0.58)    # the upper end of the track, on the books
B = (2.0, TOP)           # the lower end of the track, on the table

ALT = ("A side view of a table. On the left of the table top a sloping track rests on a stack of books at its "
       "upper end and on the table at its lower end. A marble sits on the track, and a dimension marked h gives "
       "its height above the table top. A ruler lies on the table near the right edge, and a phone stands to its "
       "left. A dashed line shows the path of the marble down the track, along the table, off the edge and down "
       "in a curve to the floor. A plumb line hangs from the edge to the floor. On the floor to the right lies a "
       "sheet of paper with carbon paper on it, where the path ends. Dimensions mark the height H of the table "
       "top and the range R from the point below the edge. Words name the track, the books, the marble, the "
       "ruler, the phone, the plumb line and the carbon paper.")


def along(p, q, s):
    return (p[0] + s * (q[0] - p[0]), p[1] + s * (q[1] - p[1]))


@figure("s14-05-lab-setup", size=(5.1, 2.9), alt=ALT)
def setup(c):
    ph.ground(c, 0.0, 4.9, y=0.0)
    table(c, EDGE, TOP, 0.2, leg=0.2)
    # the books and the track
    book(c, 0.45, TOP, w=0.55, h=0.3)
    book(c, 0.48, TOP + 0.3, w=0.52, h=0.28)
    c.text((0.45, TOP + 0.3), "books", pos="left", gap=3)
    c.path([A, B], color="ink", width=2.2)
    c.text(along(A, B, 0.7), "track", pos="above right", gap=9)
    m = along(A, B, 0.35)
    ball(c, (m[0], m[1] + R + 0.02), r=R, fill="accent!60")
    c.text((m[0], m[1] + 2 * R + 0.02), "marble", pos="above", gap=3)
    xd = m[0] - 0.2
    ph.dimension(c, (xd, TOP), (xd, m[1]), label="h", offset=0.0, color="ink")
    c.path([(xd - 0.05, m[1]), (m[0], m[1])], color="muted", width=style.CONSTR)
    # the ruler for the scale and the phone that films
    c.rounded_rect(EDGE - 0.7, TOP, EDGE - 0.05, TOP + 0.04, 0.01, color="ink", width=style.CTRL, fill="white")
    c.text((EDGE - 0.375, TOP + 0.04), "ruler", pos="above", gap=3)
    c.rounded_rect(EDGE - 0.95, TOP + 0.02, EDGE - 0.8, TOP + 0.36, 0.02, color="ink", width=style.CTRL,
                   fill="ink!70")
    c.circle((EDGE - 0.875, TOP + 0.3), 0.025, color="white", width=style.CTRL, fill="white")
    c.text((EDGE - 0.875, TOP + 0.36), "phone", pos="above", gap=3)
    # the path: down the track, along the table, off the edge
    pts = [(m[0], m[1] + R), (B[0], B[1] + R), (EDGE, TOP + R)]
    pts += [(EDGE + XR * k / 30, (TOP + R) * (1 - (k / 30) ** 2)) for k in range(1, 31)]
    c.path(pts, color="accent", width=style.CTRL, dash="dashed")
    # the plumb line
    c.path([(EDGE, TOP - 0.06), (EDGE, 0.12)], color="ink", width=style.CONSTR)
    c.polygon([(EDGE - 0.04, 0.12), (EDGE + 0.04, 0.12), (EDGE, 0.04)], fill="ink", color="ink", width=style.CTRL)
    c.text((EDGE, 0.75), "plumb line", pos="right", gap=3)
    # the paper on the floor
    c.rounded_rect(EDGE + 0.4, 0.0, EDGE + 1.45, 0.03, 0.0, color="ink", width=style.CTRL, fill="white")
    c.rounded_rect(EDGE + 0.55, 0.03, EDGE + 1.3, 0.06, 0.0, color="ink", width=style.CTRL, fill="ink!60")
    c.text((EDGE + 1.05, 0.06), "carbon paper", pos="above right", gap=6)
    # the dimensions
    xh = EDGE - 0.45
    ph.dimension(c, (xh, 0.0), (xh, TOP - 0.06), label="H", offset=0.0, color="ink")
    ph.dimension(c, (EDGE + XR, -0.32), (EDGE, -0.32), label="R", offset=0.0, color="ink")
    c.path([(EDGE + XR, 0.0), (EDGE + XR, -0.4)], color="muted", width=style.CONSTR)
    c.path([(EDGE, 0.0), (EDGE, -0.4)], color="muted", width=style.CONSTR)
