"""E4, Chapter 1, fig:bnd-exr-ring. A charge at the centre of a charged ring (exr:bnd-ring-balance).

Units with the radius R = 1 and Q/(4 pi eps0) = 1. The potential of the ring in a plane through its axis, at the
distance s from the axis and z along it, is V = (2/pi) K(m) / sqrt((s + 1)^2 + z^2) with m = 4s/((s + 1)^2 + z^2),
and K(m) from the arithmetic-geometric mean. Asserted: V = 1 at the centre, V = 1/sqrt(1 + z^2) on the axis, and
the second derivatives at the centre are -1 along z and +1/2 across, so that their sum with the second direction
across is zero (Laplace). (a) Equipotentials 0.8 to 1.6 in the plane y = 0, the ring cut at (+-1, 0), and the
force on a positive charge at four points near the centre: in along x, out along z. (b) V along the axis (ink) and
along a diameter in the plane of the ring (dashed), from -0.7 to 0.7.
"""

import math

from phb.figlib import figure, style, FULL
from phb.figlib import physics as ph


def ellk(m):
    a, b = 1.0, math.sqrt(1.0 - m)
    while abs(a - b) > 1e-15 * a:
        a, b = (a + b) / 2, math.sqrt(a * b)
    return math.pi / (2 * a)


def ring(s, z):
    s = abs(s)
    d2 = (s + 1) ** 2 + z * z
    m = 4 * s / d2
    if m >= 1.0 - 1e-14:
        return math.inf
    return 2 / math.pi * ellk(m) / math.sqrt(d2)


H = 1e-4
assert abs(ring(0, 0) - 1) < 1e-12
for z in (0.3, 0.8, 1.5):
    assert abs(ring(0, z) - 1 / math.sqrt(1 + z * z)) < 1e-12
VZZ = (ring(0, H) - 2 * ring(0, 0) + ring(0, -H)) / H ** 2
VSS = (ring(H, 0) - 2 * ring(0, 0) + ring(-H, 0)) / H ** 2
assert abs(VZZ + 1) < 1e-4 and abs(VSS - 0.5) < 1e-4

BOX = (-1.5, 1.5, -1.1, 1.1)

ALT = ("(a) A ring seen edge on, as a horizontal line with a dot at each end. Near its centre the equipotentials "
       "form a saddle: the curve through the centre is a cross, other curves open to the left and right, and "
       "closed curves ring the two dots. A dashed vertical axis, marked z, runs through the centre. Arrows on the "
       "horizontal line point in toward the centre; arrows on the axis point out from it. (b) Two curves of the "
       "potential against the distance from the centre: along the axis an arch with its top at the centre, along a "
       "diameter a bowl with its bottom at the centre.")


@figure("e4-01-exr-ring", size=(FULL * 0.9, 2.0), panels=2, share=False, alt=ALT)
def ringfig(a, b):
    a.view(*BOX)
    for lev in (0.8, 0.9, 0.97, 1.0, 1.03, 1.1, 1.25, 1.6):
        for p in ph.contour(ring, BOX, lev, n=220):
            a.path(p, color="muted" if lev != 1.0 else "ink", width=style.GRID if lev != 1.0 else style.VECTOR)
    a.segment((-1, 0), (1, 0), color="accent", width=style.GRID, dash="dashed")
    for x in (-1, 1):
        a.point((x, 0), color="accent", r=0.06)
    a.segment((1.05, 0.07), (1.3, 0.78), color="accent", width=style.GRID)
    a.label((1.3, 0.78), "Q", pos="above", color="accent")
    for p, q in (((0.55, 0), (0.3, 0)), ((-0.55, 0), (-0.3, 0)), ((0, 0.3), (0, 0.6)), ((0, -0.3), (0, -0.6))):
        a.arrow(p, q, color="accent", width=style.CURVE)
    a.segment((0, -1.0), (0, 0.98), color="muted", width=style.GRID, dash="dashed")
    a.label((0, 0.98), "z", pos="right", color="ink")
    a.caption = "the saddle at the centre"

    f = ph.Frame(b, (-0.7, 0.7), (0.6, 1.6), box=(0, 0, 2.4, 1.7))
    f.axes("s/R", "V/V_0", "", "", xticks=[-0.5, 0, 0.5], yticks=[0.6, 1, 1.5], grid=False,
           xat=0.6, yat=-0.7)
    f.curve(lambda z: ring(0, z), color="ink", width=style.CURVE)
    f.curve(lambda s: ring(s, 0), color="ink", dash="dashed")
    f.point(0, 1, color="accent")
    b.caption = "along the axis and across"
