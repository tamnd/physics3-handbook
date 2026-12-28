"""S15, Chapter 7, fig:mom-pool (ex:mom-pool), seen from above, x to the right and y up. Ball 1 at 2.0 m/s along +x
hits an equal ball 2 at rest off centre. At the hit the line through the centres points at -60 degrees, so ball 2
leaves along it, at 1.0 m/s; ball 1 leaves at 30 degrees above +x, at 1.7 m/s. (a) Before: ball 1, its path, the
place of the hit (dashed circle) and ball 2. (b) After: the two balls a short time later, at distances in the ratio
of their speeds, with open arrows of velocity at 0.4 units for each m/s, and the angles 30 and 60 degrees.
"""

import numpy as np

from _s15_03a import open_arrow
from _s15_07d import PTH1, PTH2, PV1, PV1P, PV2P, cosd, pool_ball, sind

from phb.figlib import figure
from phb.figlib import physics as ph

R = 0.12
KV = 0.4                                   # units for each m/s
T = 0.5                                    # units of path for each m/s in (b)
OB = np.array([-0.5, -0.08])              # (b) is drawn shifted by OB, so that its arrows stay on the table
AX = (-1.4, -1.25)                         # the corner of the small axes
HIT = np.array([0.0, 0.0])                 # the centre of ball 1 at the hit
B2 = HIT + 2 * R * np.array([cosd(PTH2), sind(PTH2)])
E1 = np.array([cosd(PTH1), sind(PTH1)])
E2 = np.array([cosd(PTH2), sind(PTH2)])
assert (PV1, PTH1, PTH2) == (2.0, 30.0, -60.0) and abs(PV1P - 3 ** 0.5) < 1e-12 and abs(PV2P - 1.0) < 1e-12

ALT = ("Two panels, a pool table seen from above, with small axes x to the right and y up. (a) Ball 1 moves to the "
       "right along a dashed line with an open arrow v 1 = 2.0 m/s. A dashed circle shows where it touches ball 2, "
       "which is at rest a little below the line; a dashed line joins the two centres. (b) After the hit, ball 1 "
       "moves up and to the right with an open arrow v 1 prime = 1.7 m/s, at 30 degrees above the dashed x line, "
       "and ball 2 moves down and to the right with a shorter open arrow v 2 prime = 1.0 m/s, at 60 degrees below "
       "it. Dashed lines show the two paths from the place of the hit.")


def table(c):
    c.rounded_rect(-1.55, -1.4, 1.35, 1.1, 0.08, color="muted", width=0.6)


def before(a):
    table(a)
    s = HIT - np.array([1.05, 0.0])
    a.segment(s + (R, 0.0), HIT - (R, 0.0), color="muted", width=0.5, dash="dashed")
    pool_ball(a, s, r=R, label="1")
    open_arrow(a, s + (R + 0.04, 0.0), s + (R + 0.04 + KV * PV1, 0.0))
    a.label(s + (R + 0.04 + KV * PV1 / 2, 0.08), r"v_1 = 2.0\,\mathrm{m/s}", pos="above", gap=3)
    a.circle(HIT, R, color="ink", width=0.5, dash="dashed")
    a.segment(HIT, B2, color="muted", width=0.5, dash="dashed")
    pool_ball(a, B2, r=R, label="2")
    a.label(B2 + (0.0, -R - 0.02), "v_2 = 0", pos="below", gap=2)
    ph.coord_axes(a, AX, 0.32)


def after(b):
    table(b)
    o = OB
    b.circle(o + HIT, R, color="muted", width=0.5, dash="dashed")
    b.circle(o + B2, R, color="muted", width=0.5, dash="dashed")
    b.segment(o + HIT - (0.7, 0.0), o + HIT + (1.1, 0.0), color="muted", width=0.5, dash="dashed")
    b.segment(o + B2, o + B2 + (0.75, 0.0), color="muted", width=0.5, dash="dashed")
    p1 = o + HIT + T * PV1P * E1
    p2 = o + B2 + T * PV2P * E2
    b.segment(o + HIT + R * E1, p1 - R * E1, color="muted", width=0.5, dash="dashed")
    b.segment(o + B2 + R * E2, p2 - R * E2, color="muted", width=0.5, dash="dashed")
    pool_ball(b, p1, r=R, label="1")
    pool_ball(b, p2, r=R, label="2")
    open_arrow(b, p1 + (R + 0.03) * E1, p1 + (R + 0.03 + KV * PV1P) * E1)
    b.label(p1 + (R + 0.03 + KV * PV1P) * E1, r"v_1' = 1.7\,\mathrm{m/s}", pos="above left", gap=3)
    open_arrow(b, p2 + (R + 0.03) * E2, p2 + (R + 0.03 + KV * PV2P) * E2)
    b.label(p2 + (R + 0.03 + KV * PV2P) * E2, r"v_2' = 1.0\,\mathrm{m/s}", pos="right", gap=3)
    b.angle(o + HIT, o + HIT + (1.0, 0.0), p1, label=r"30^\circ", r=20)
    b.angle(o + B2, p2, o + B2 + (1.0, 0.0), label=r"60^\circ", r=16)
    ph.coord_axes(b, AX, 0.32)


@figure("s15-07-pool", size=(5.2, 2.35), panels=2, alt=ALT)
def fig(a, b):
    a.caption = "before"
    b.caption = "after"
    before(a)
    after(b)
