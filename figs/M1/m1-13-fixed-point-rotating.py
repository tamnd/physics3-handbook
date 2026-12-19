"""M1, Chapter 13, fig:fixed-point-rotating. A lamp post stands still on the ground, 5.0 m from the axis of a
merry-go-round that turns anticlockwise at 0.50 rad/s. In the frame of the merry-go-round the post moves clockwise on
a circle at v' = 2.5 m/s. The centrifugal force per kilogram, Omega^2 r = 1.25 m/s^2, points out; the Coriolis force
per kilogram, 2 Omega v' = 2.5 m/s^2, points in; their sum, 1.25 m/s^2 inward, is the centripetal acceleration
v'^2/r of the circle. Arrows at 0.5 drawing units per m/s^2 and per m/s."""

import math

from phb.figlib import HALF, figure, style, tint

from _m1_13 import POST_CF, POST_COR, POST_R, POST_V, rot

ALT = ("Seen from the merry-go-round, drawn as a small disc at the centre, a lamp post on the right of a dashed "
       "circle of radius 5 metres moves clockwise, down the page, at 2.5 metres per second. Two arrows on it: the "
       "centrifugal force per kilogram, Omega squared r, pointing out, away from the centre, and the Coriolis force "
       "per kilogram, 2 Omega v prime, twice as long, pointing in. A dashed arrow above them shows their sum, v "
       "prime squared over r, pointing in.")

K = 0.5
S = 0.4    # drawing units per metre


@figure("m1-13-fixed-point-rotating", size=(HALF, 2.6), alt=ALT)
def post(c):
    r = POST_R * S
    c.circle((0, 0), 0.5, color="ink", width=style.VECTOR, fill=tint("muted", 0.88))
    c.arc((0, 0), 0.72, 100, 170, color="ink", width=style.CTRL, arrow="->")
    c.label(rot((0.72, 0), math.radians(135)), "\\boldsymbol{\\Omega}", pos="above left")
    c.text((0.0, -0.8), "merry-go-round")
    c.arc((0, 0), r, 0, 360, color="muted", width=style.CTRL, dash="dashed")
    p = (r, 0.0)
    c.arrow(p, (r, -POST_V * K), color="ink", label="\\mathbf{v}'", pos="right")
    c.arrow(p, (r + POST_CF * K, 0.0), color="accent", width=1.2, label="\\Omega^2 r", pos="above")
    c.arrow(p, (r - POST_COR * K, 0.0), color="accent", width=1.2, label="2\\Omega v'", pos="below", at=0.7)
    c.arrow((r, 0.35), (r - (POST_COR - POST_CF) * K, 0.35), color="ink", width=1.0, dash="dashed",
            label="v'^2/r", pos="above")
    c.point(p, r=2.6)
    c.label(p, "\\text{post}", pos="below right", gap=4)
    assert abs((POST_COR - POST_CF) - POST_V ** 2 / POST_R) < 1e-12
