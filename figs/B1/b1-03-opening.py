"""B1, Chapter 3, fig:bnc-opening (the opening figure). A squash ball hits a hard floor at 5 m/s, in five frames 0.5 ms
apart, drawn from the spring and damper model of Section 2 (eq:bnc-damper-e), not from a photograph. The ball is the
cold squash ball of the rules, e = 0.346, so gamma / w_d = -2 ln(e) / pi = 0.676. The model fixes only this ratio; we
chose w_d = pi / (2.0 ms) = 1571 rad/s, a contact time t_c = 2.0 ms, so that the five frames at 0, 0.5, 1.0, 1.5 and
2.0 ms run from the touch to the moment the ball leaves. The squash is x(t) = (v / w_d) exp(-gamma t / 2) sin(w_d t);
it is largest, 1.98 mm, at 0.79 ms. The ball is 40 mm across (R = 20 mm) and drawn to scale in mm. The width of the
contact is a = 2 sqrt(R x), the contact of a ball pressed on a flat (Hertz); the outline is the circle of radius R
cut by the floor along that width, and the bar under each frame has the same width. At the touch and at the moment
it leaves the width is zero, and the bar is a dot. The arrows are the velocity of the ball, 4 mm for each m/s: 5 m/s
down at the touch and e v = 1.73 m/s up as it leaves. The asserts check the model and the numbers drawn."""

import math

import numpy as np

from phb.figlib import FULL, figure, tint
from phb.figlib import physics as ph

V, E, R = 5.0, 0.346, 20.0             # m/s, -, mm
RATIO = -2 * math.log(E) / math.pi
TC = 2.0e-3
WD = math.pi / TC
GAMMA = RATIO * WD
TIMES = [0.0, 0.5e-3, 1.0e-3, 1.5e-3, 2.0e-3]
DX, SCALE = 62.0, 4.0                  # mm between frames; mm of arrow for each m/s


def squash(t):
    """The squash x in mm and the velocity dx/dt in m/s (positive down) at the time t in s."""
    x = V / WD * math.exp(-GAMMA * t / 2) * math.sin(WD * t)
    xd = V * math.exp(-GAMMA * t / 2) * (math.cos(WD * t) - GAMMA / (2 * WD) * math.sin(WD * t))
    return 1000 * x, xd


TS = np.linspace(0, TC, 20001)
XS = np.array([squash(t)[0] for t in TS])
assert round(RATIO, 3) == 0.676 and round(WD) == 1571
assert abs(XS.max() - 1.98) < 0.005 and abs(1000 * TS[XS.argmax()] - 0.79) < 0.005
assert abs(squash(TC)[0]) < 1e-9 and abs(squash(TC)[1] + E * V) < 1e-12 and round(E * V, 2) == 1.73
FRAMES = [squash(t) for t in TIMES]
WIDTHS = [2 * math.sqrt(R * max(x, 0.0)) for x, _ in FRAMES]
assert WIDTHS[0] == 0 and WIDTHS[4] < 1e-6 and min(WIDTHS[1:4]) > 9 and abs(max(WIDTHS[1:4]) - 12.24) < 0.01
assert FRAMES[1][1] > 0 > FRAMES[2][1] and WIDTHS[2] > WIDTHS[1] > WIDTHS[3]

ALT = ("Five drawings of a ball on a hatched floor side by side, labelled 0, 0.5, 1, 1.5 and 2 ms above them. Beside "
       "each ball an arrow shows its velocity. In the first the round ball touches the floor at one point, and a long "
       "arrow, labelled 5 m/s, points down. In the next three the bottom of the ball is a little flat on the floor; "
       "the arrow is short, and it points down in the second and up in the third and fourth. In the last the ball "
       "touches the floor at one point again, and an arrow, labelled 1.73 m/s, points up. Under the floor below each "
       "ball a bar has the width of the flat contact: a dot under the first and the last, longer bars under the second "
       "and the third, and a shorter bar under the fourth.")


def outline(x0, a):
    """The ball at x0 cut by the floor along the width a: the circle of radius R through the ends of the cut."""
    yc = math.sqrt(R * R - (a / 2) ** 2)
    th0 = math.asin(-yc / R) if a > 0 else -math.pi / 2
    th = np.linspace(th0, math.pi - th0, 181)
    return [(x0 + R * math.cos(t), yc + R * math.sin(t)) for t in th]


@figure("b1-03-opening", size=(FULL, 1.9), alt=ALT)
def opening(c):
    ph.ground(c, -28, 4 * DX + 40, 0.0, depth=3.0, gap=4.0)
    for k, ((x, xd), a, t) in enumerate(zip(FRAMES, WIDTHS, TIMES)):
        x0 = k * DX
        c.polygon(outline(x0, a), fill=tint("muted", 0.85), color="ink", width=0.9)
        c.label((x0, 2 * R + 3), f"{1000 * t:g}\\ \\mathrm{{ms}}", pos="above")
        if a > 0:
            c.segment((x0 - a / 2, -8), (x0 + a / 2, -8), color="accent", width=2.4)
        else:
            c.point((x0, -8), color="accent", r=1.6)
        ax = x0 + R + 10
        c.arrow((ax, R + 2), (ax, R + 2 - SCALE * xd), color="accent", width=1.0)
        if k == 0:
            c.label((ax, R + 2), r"5\ \mathrm{m/s}", pos="above")
        if k == 4:
            c.label((ax, R + 2 - SCALE * xd), r"1.73\ \mathrm{m/s}", pos="above")
