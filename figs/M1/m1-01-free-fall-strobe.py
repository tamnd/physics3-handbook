"""M1, Chapter 1, fig:free-fall-strobe. A ball dropped from rest, drawn every 0.1 s, with its velocity and acceleration.

The model d = g t^2 / 2 with g = 9.81 m/s^2, drawn in cm: 0, 4.9, 19.6, 44.1, 78.5 and 122.6 cm. The velocity arrows
(left column) have the length 5 cm of the drawing for each 1 m/s, so that they grow by 4.9 cm in each step; the
acceleration arrows (right, in two columns so that the first two do not overlap) all have the same length.
"""

from _m1_01 import G_MODEL, ball

from phb.figlib import figure, style

DT = 0.1
TIMES = [k * DT for k in range(6)]
D = [100 * G_MODEL * t * t / 2 for t in TIMES]   # cm
V = [G_MODEL * t for t in TIMES]                 # m/s
assert [round(d, 1) for d in D[1:]] == [4.9, 19.6, 44.1, 78.5, 122.6]
assert abs(V[1] - 0.98) < 0.01
KV = 5.0     # cm of drawing per m/s
LA = 12.0    # cm of drawing for the acceleration arrow

ALT = ("Six images of a falling ball, one above the other, with growing gaps between them. Beside a vertical scale "
       "in centimetres from 0 to 120. To the left of each ball a downward arrow for the velocity, longer at each "
       "step, and none at the start. To the right of each ball a downward arrow for the acceleration, the same at "
       "each step.")


@figure("m1-01-free-fall-strobe", size=(2.6, 3.6), alt=ALT)
def strobe(c):
    x0 = -22
    c.segment((x0, 0), (x0, -130), color="ink", width=style.AXIS)
    for k in range(0, 131, 10):
        big = k % 50 == 0
        c.segment((x0, -k), (x0 + (3.5 if big else 2), -k), color="ink", width=style.AXIS)
        if big:
            c.label((x0, -k), str(k), pos="left", size="scriptsize", gap=1.5)
    c.label((x0, 6), r"\mathrm{cm}", pos="center", size="scriptsize")
    for k, (d, v) in enumerate(zip(D, V)):
        ball(c, (0, -d), 1.8, color="muted")
        if v > 0:
            c.arrow((-8, -d), (-8, -d - KV * v), color="series1", width=style.VECTOR)
        xa = 8 if k % 2 == 0 else 12   # two columns, so that the arrows of the first two balls do not overlap
        c.arrow((xa, -d), (xa, -d - LA), color="series2", width=style.VECTOR)
    c.label((-8, 6), r"\vec v", pos="center", color="series1")
    c.label((10, 6), r"\vec a", pos="center", color="series2")
