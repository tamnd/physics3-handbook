"""B1, Chapter 5, fig:bik-benchmark, Section 4 (self-stability). The benchmark bicycle of Meijaard and others (2007)
from the side and to scale, the front to the right: wheelbase 1.02 m, trail 0.08 m, head angle 72 degrees (the
steering axis is 18 degrees from the vertical), back wheel radius 0.30 m, front wheel radius 0.35 m. The centres of
mass are those of the table of the paper: the frame with the rider, 85 kg, at 0.3 m ahead of the back contact and
0.9 m high; the front frame, 4 kg, at 0.9 m ahead and 0.7 m high. The rider is drawn as a stick figure. The asserts
check that the steering axis meets the ground at w + c and passes a little behind the front axle."""

import math
import sys
from pathlib import Path

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph

sys.path.insert(0, str(Path(__file__).parent))
from _b1_05b import side  # noqa: E402

W, C, HEAD, RR, RF = 1.02, 0.08, 72.0, 0.30, 0.35
CM_B, CM_H = (0.3, 0.9), (0.9, 0.7)
TH = math.radians(HEAD)
OFFSET = ((W + C) - RF / math.tan(TH) - W) * math.sin(TH)   # the axle ahead of the axis, at right angles to it
assert abs(OFFSET + 0.0326) < 0.001                         # the axle is 33 mm ahead of the axis

ALT = ("A bicycle from the side, drawn to scale, with the front to the right, on a hatched ground, and a rider drawn "
       "as a thin stick figure. The back wheel is a little smaller than the front wheel. A dashed straight line, the "
       "steering axis, runs up and back through the head of the frame and meets the ground a little ahead of the "
       "front contact, at the angle 72 degrees. Below the ground, the distance w equals 1.02 metres runs from the "
       "back contact to the front contact, and the short distance c runs on from the front contact to the axis. Two "
       "centres of mass are marked by quartered circles: one near the hip of the rider, joined by a thin line to the label 85 "
       "kilograms on the left, and one on the front frame below the handlebars, joined to the label 4 kilograms on the "
       "right.")


@figure("b1-05-benchmark", size=(4.0, 2.9), alt=ALT)
def benchmark(c):
    ph.ground(c, -0.4, 1.45, 0.0)
    p = side(c, w=W, rr=RR, rf=RF, head=HEAD, trail=C)
    gp, u = p["gp"], p["u"]
    c.segment(gp - 0.05 * u, gp + 1.12 * u, color="muted", width=0.8, dash="dashed")
    c.angle(gp, gp + u, gp + (-1, 0), label=r"72^\circ", r=18)
    ph.cm_mark(c, CM_B, r=0.04)
    c.segment(np.array(CM_B) + (-0.03, 0.02), (0.02, 1.08), color="muted", width=0.5)
    c.label((0.02, 1.08), r"85\ \mathrm{kg}", pos="left")
    ph.cm_mark(c, CM_H, r=0.035)
    c.segment(np.array(CM_H) + (0.03, 0.02), (1.16, 0.9), color="muted", width=0.5)
    c.label((1.16, 0.9), r"4\ \mathrm{kg}", pos="right")
    ph.dimension(c, (0, 0), (W, 0), r"w = 1.02\ \mathrm{m}", offset=-0.17)
    ph.dimension(c, (W, 0), (W + C, 0), None, offset=-0.17)
    c.segment((W + C / 2, -0.17), (1.3, -0.17), color="muted", width=0.5)
    c.label((1.3, -0.17), "c", pos="right")
    c.view(-0.4, 1.45, -0.3, 1.75)
