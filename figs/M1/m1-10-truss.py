"""M1, Chapter 10, fig:truss and ex:roof-truss. Two rafters at 30 degrees and a level tie, a load of 2.0 kN at the top,
the walls under the lower corners. (a) The truss and its outside forces. (b) The forces on the top joint, head to tail:
the load (2.0 kN) and the pushes F_C = 2.0 kN of the two rafters close the triangle. (c) The forces on the left lower
corner: the push F_C of the rafter, the force of the wall (1.0 kN) and the pull F_T = 1.73 kN of the tie."""

import math

from _m1_10 import NORMAL, PUSH, TENSION, WEIGHT, add, force, hinge, mul, pin, polar

from phb.figlib import FULL, figure, style

TH, LOAD = 30.0, 2.0          # degrees, kN
FC = LOAD / 2 / math.sin(math.radians(TH))
FT = FC * math.cos(math.radians(TH))
WALL = LOAD / 2
assert abs(FC - 2.0) < 1e-12 and abs(FT - 1.732) < 0.001
TOP = [(0, -LOAD), polar(FC, TH), polar(FC, 180 - TH)]           # the forces on the top joint
CORNER = [polar(FC, 180 + TH), (0, WALL), (FT, 0)]                # the forces on the left lower corner
for fs in (TOP, CORNER):
    assert abs(sum(f[0] for f in fs)) < 1e-12 and abs(sum(f[1] for f in fs)) < 1e-12
K = 0.45      # units of the drawing for each kN in (b) and (c)

ALT = ("(a) A roof truss: two rafters meet at the top at 30 degrees to the level, and a level tie joins their lower "
       "ends, which rest on two walls. A load of 2.0 kilonewtons points down at the top, and an arrow of 1.0 "
       "kilonewton points up under each lower corner. (b) Three arrows head to tail form a closed triangle: the load "
       "down, then the push of the left rafter up and to the right, then the push of the right rafter up and to the "
       "left. (c) Three arrows head to tail form a closed triangle: the push of the rafter down and to the left, the "
       "force of the wall up, and the pull of the tie to the right.")


def chain(c, start, forces, labels, colors, sides):
    p = start
    for f, lab, col, side in zip(forces, labels, colors, sides):
        q = add(p, mul(K, f))
        c.arrow(p, q, color=col, width=style.CURVE, label=lab, pos=side, at=0.5)
        p = q
    c.point(start, r=1.6)


@figure("m1-10-truss", size=(FULL, 2.0), alt=ALT)
def truss(c):
    span = 2.6
    h = span / 2 * math.tan(math.radians(TH))
    a, b, t = (0.0, 0.0), (span, 0.0), (span / 2, h)
    for p, q in ((a, t), (t, b)):
        c.segment(p, q, color="ink", width=3 * style.CURVE)
    c.segment(a, b, color="ink", width=style.CURVE)
    for p in (a, b, t):
        hinge(c, p, r=0.045)
    pin(c, (0.0, -0.045), size=0.13, hatch=True)
    pin(c, (span, -0.045), size=0.13, hatch=True)
    force(c, add(t, (0, 0.6)), (0, -0.55), "2.0\\,\\mathrm{kN}", color=WEIGHT, pos="right", at=0.0)
    force(c, (0.0, -0.72), (0, 0.4), "1.0\\,\\mathrm{kN}", color=NORMAL, pos="left", at=0.0)   # under the wall
    force(c, (span, -0.72), (0, 0.4), "1.0\\,\\mathrm{kN}", color=NORMAL, pos="right", at=0.0)
    c.angle(a, b, t, label="30^\\circ", r=18)
    c.text((span / 2, -0.85), "(a)", pos="center")
    # (b) the top joint
    x = span + 1.3
    chain(c, (x, 0.8), TOP, ["2.0\\,\\mathrm{kN}", "F_C", "F_C"], [WEIGHT, PUSH, PUSH], ["left", "below right", "above right"])
    c.text((x + 0.4, -0.85), "(b)", pos="center")
    # (c) the left lower corner
    x = x + 1.9
    chain(c, (x + K * FC * math.cos(math.radians(TH)), 0.1), CORNER, ["F_C", "1.0\\,\\mathrm{kN}", "F_T"],
          [PUSH, NORMAL, TENSION], ["below right", "left", "above"])
    c.text((x + 0.4, -0.85), "(c)", pos="center")
