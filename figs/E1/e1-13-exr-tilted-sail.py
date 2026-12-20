"""E1, Chapter 13, fig:emw-exr-tilted-sail. Sunlight on a tilted mirror sail (exr:emw-tilted-sail).

The sail is a flat mirror whose normal makes the angle theta = 35 deg with the incoming light; the reflected light
leaves at theta on the other side of the normal. No force is drawn: finding it is the exercise.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style

TH = math.radians(35)
N = np.array([-math.cos(TH), math.sin(TH)])       # the normal on the lit side; the light comes from the left
IN = np.array([1.0, 0.0])                          # direction of the incoming light
OUT = IN - 2 * np.dot(IN, N) * N                   # the law of reflection
assert abs(np.dot(-IN, N) - np.dot(OUT, N)) < 1e-12

ALT = ("A flat sail drawn as a thick line, tilted. Three parallel arrows of sunlight come from the left and hit it. "
       "A dashed normal stands on the lit side. The angle theta is marked between the normal and an incoming ray, "
       "and again between the normal and a reflected ray, which leaves up and to the left.")


@figure("e1-13-exr-tilted-sail", size=(WIDE * 0.8, 2.0), aspect="equal", alt=ALT)
def exr_tilted_sail(c):
    c.view(-2.6, 0.9, -1.25, 1.55)
    t = np.array([N[1], -N[0]])                    # along the sail
    c.segment(-1.0 * t, 1.0 * t, color="ink", width=2.0)
    for s in (-0.7, -0.35, 0.0):
        p = s * t
        c.arrow(p - 2.2 * IN, p - 0.03 * IN, color="ink", width=style.VECTOR)
    c.text(-0.7 * t - 2.2 * IN, "sunlight", pos="below right", size="small")
    c.arrow((0, 0), 1.1 * OUT, color="ink", width=style.VECTOR)
    c.segment((0, 0), 1.3 * N, color="muted", width=style.CTRL, dash="dashed")
    c.angle((0, 0), N, -IN, label="\\theta", r=22)
    c.angle((0, 0), OUT, N, label="\\theta", r=30)
