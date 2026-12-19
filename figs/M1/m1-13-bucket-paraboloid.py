"""M1, Chapter 13, fig:bucket-paraboloid. A bucket of radius 15 cm turns once a second (the numbers of ex:bucket). The
water, 8 cm deep at rest, takes the shape z = Omega^2 rho^2 / 2g: 4.53 cm higher at the wall than on the axis, the
centre 2.26 cm below the level at rest and the wall 2.26 cm above it. At a piece of the surface at rho = 10 cm, the
weight m g and the centrifugal force m Omega^2 rho add to a force at right angles to the surface (slope 0.40)."""

import math

from phb.figlib import figure, style, tint

from _m1_13 import BUCKET_R, BUCKET_RISE, BUCKET_W, G

ALT = ("A bucket of water cut through its axis, turning about the axis. The surface of the water is a bowl: low on "
       "the axis and high at the wall, and a dotted line shows the flat level of the water at rest, halfway between. "
       "At a point on the surface a downward arrow m g and an outward arrow, the centrifugal force, add to a dashed "
       "arrow at right angles to the surface. The height z of the surface above its lowest point and the distance "
       "rho from the axis are marked.")

RB = 100 * BUCKET_R          # cm
H0 = 8.0                     # cm, the depth at rest
RISE = 100 * BUCKET_RISE
Z0 = H0 - RISE / 2           # the lowest point of the surface
TOP = 14.0
RHO = 10.0                   # the piece of water, cm from the axis
LW = 5.0                     # the drawn length of m g


def surf(r):
    return Z0 + 100 * BUCKET_W ** 2 * (r / 100) ** 2 / (2 * G)


assert abs(RISE - 4.53) < 0.005 and abs(RISE / 2 - 2.26) < 0.005
SLOPE = BUCKET_W ** 2 * (RHO / 100) / G
assert abs(SLOPE - 0.402) < 0.001


@figure("m1-13-bucket-paraboloid", size=(3.2, 2.7), alt=ALT)
def bucket(c):
    n = 120
    top = [(-RB + 2 * RB * i / n, surf(-RB + 2 * RB * i / n)) for i in range(n + 1)]
    c.region([(-RB, 0)] + top + [(RB, 0)], color="muted", k=0.82)
    c.curve(top)
    c.path([(-RB - 0.6, TOP), (-RB, 0), (RB, 0), (RB + 0.6, TOP)], color="ink", width=style.CURVE)
    c.segment((-RB, H0), (RB, H0), color="ink", width=style.CTRL, dash="dotted")
    c.segment((0, -1.0), (0, TOP + 1.0), color="muted", width=style.CTRL, dash="dashed")
    c.arc((0, TOP + 1.0), 1.6, 200, 340, color="ink", width=style.CTRL, arrow="->")
    c.label((1.6, TOP + 0.6), "\\boldsymbol{\\Omega}", pos="right")
    # z: from the lowest point to the surface at the wall
    c.segment((0, Z0), (RB, Z0), color="muted", width=style.CONSTR, dash="dashed")
    c.arrow((RB + 1.6, Z0), (RB + 1.6, surf(RB)), color="ink", width=style.CTRL, both=True)
    c.label((RB + 1.6, (Z0 + surf(RB)) / 2), "z", pos="right")
    c.arrow((0, -2.0), (RHO, -2.0), color="ink", width=style.CTRL, both=True)
    c.label((RHO / 2, -2.0), "\\rho", pos="below")
    c.segment((RHO, -2.4), (RHO, surf(RHO)), color="muted", width=style.CONSTR, dash="dotted")
    p = (RHO, surf(RHO))
    c.point(p, r=2.2)
    w = (0.0, -LW)
    cf = (LW * SLOPE, 0.0)
    s = (w[0] + cf[0], w[1] + cf[1])
    assert abs(s[0] * 1 + s[1] * SLOPE) < 1e-9          # the sum is at right angles to the tangent (1, slope)
    c.arrow(p, (p[0] + w[0], p[1] + w[1]), color="ink", width=style.VECTOR)
    c.label((p[0], p[1] + w[1]), "m g", pos="left")
    c.arrow(p, (p[0] + cf[0], p[1] + cf[1]), color="ink", width=style.VECTOR)
    c.label((p[0] + cf[0] + 0.9, p[1] + 0.1), "m\\Omega^2\\rho", pos="below")   # in the water, clear of the wall
    c.arrow(p, (p[0] + s[0], p[1] + s[1]), color="accent", width=style.VECTOR, dash="dashed")
    tan = (p[0] - 3.0, p[1] - 3.0 * SLOPE)
    c.right_angle(p, tan, (p[0] + s[0], p[1] + s[1]))
