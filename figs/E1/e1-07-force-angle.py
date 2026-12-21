"""E1, Chapter 7, fig:mag-force-angle. The size of the magnetic force for one speed and seven directions.

(a) A uniform field B = B x toward the right, and a positive charge with velocities of one size v at the angles
theta = 0, 30, ..., 180 degrees from B, in the page: v = v (cos theta, sin theta, 0). The force is
F = q v x B = -q v B sin(theta) z, into the page for each of them (a cross in a circle at the tip of each velocity).
The radius of the circle is in proportion to F = |q| v B sin(theta) (@eq:mag-force-size): zero along B and against
it, largest at a right angle. (b) F/(|q| v B) = sin(theta) against theta, with the seven directions of (a) as dots.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph
from _e1_07 import charge, into

ANG = list(range(0, 181, 30))
BX = np.array([1.0, 0.0, 0.0])
SIZE = []
for a in ANG:
    t = math.radians(a)
    f = np.cross([math.cos(t), math.sin(t), 0.0], BX)          # q v x B with q v B = 1
    assert abs(f[0]) < 1e-12 and abs(f[1]) < 1e-12 and f[2] <= 1e-12   # at a right angle to the page, into it
    assert abs(np.linalg.norm(f) - abs(math.sin(t))) < 1e-12           # its size is |q| v B sin(theta)
    SIZE.append(np.linalg.norm(f))
assert SIZE[0] < 1e-12 and SIZE[-1] < 1e-12 and abs(max(SIZE) - 1) < 1e-12 and SIZE.index(max(SIZE)) == 3

LV = 1.0          # the length of each velocity arrow
RMAX = 0.13       # the radius of the circle of the largest force

ALT = ("Two panels. The first shows a positive charge with seven velocity arrows of the same length, fanned out "
       "from the direction of the field B, toward the right, through the top half of the page to the opposite "
       "direction, in steps of 30 degrees. The angle theta is marked between B and one of them. At the tip of each "
       "velocity a cross in a circle shows the force, into the page. The circle is largest for the velocity at a "
       "right angle to B and smaller for the others, and there is none, a force of zero, for the velocities along "
       "B and against it. The second panel is a graph of F divided by q v B against theta from 0 to 180 degrees: "
       "the curve sin theta, zero at both ends and 1 at 90 degrees, with seven dots for the seven velocities.")


@figure("e1-07-force-angle", size=(FULL * 0.9, 2.0), panels=2, share=False, ratios=(1.05, 1.0), alt=ALT)
def force_angle(a, b):
    # (a) the fan of velocities in a uniform field toward the right
    for y in (-0.42,):
        a.arrow((-1.5, y), (1.5, y), color="accent", width=style.VECTOR)
    a.label((1.5, -0.42), r"\mathbf{B}", pos="right", color="accent")
    for ang, s in zip(ANG, SIZE, strict=True):
        t = math.radians(ang)
        u = np.array([math.cos(t), math.sin(t)])
        a.arrow(0.16 * u, LV * u, color="ink", width=style.VECTOR)
        if s > 1e-9:
            into(a, (LV + 0.22) * u, r=RMAX * s, color="accent", width=style.CTRL)
    for ang in (0, 180):
        t = math.radians(ang)
        a.label((LV + 0.08) * np.array([math.cos(t), math.sin(t)]), r"F = 0", pos="below", size="small")
    t60 = math.radians(60)
    a.label(LV * np.array([math.cos(t60), math.sin(t60)]), r"\mathbf{v}", pos="above left")
    a.angle((0, 0), (1, 0), (math.cos(t60), math.sin(t60)), label=r"\theta", r=20)
    charge(a, (0, 0), 1, r=0.13)
    a.caption = "seven velocities"

    # (b) F/(|q| v B) = sin(theta)
    f = ph.Frame(b, (0, 180), (0, 1.0), box=(0, 0, 2.6, 1.55))
    f.axes(r"\theta\;(^\circ)", r"F/(|q|vB)", xticks=[0, 45, 90, 135, 180], yticks=[0, 0.5, 1],
           grid=True)
    f.curve(lambda x: math.sin(math.radians(x)), 0, 180, color="accent")
    for ang, s in zip(ANG, SIZE, strict=True):
        f.point(ang, s, color="ink", r=1.8)
    b.text(f(0, 0), "along B", pos="below", size="small", gap=13)
    b.text(f(180, 0), "against B", pos="below", size="small", gap=13)
    b.text(f(97, 1.07), "at a right angle", pos="right", size="small")
    b.caption = "the size of the force"
