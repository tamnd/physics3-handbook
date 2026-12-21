"""F3, Chapter 4, fig:mul-rolling-race. The race of a ball, a disc, a thin shell and a ring (ex:mul-rolling-race).

On the slope alpha = 10 degrees with g = 9.81 m/s^2, g sin(alpha) = 1.703 m/s^2 and a_cm = g sin(alpha)/(1 + beta):
1.217 (ball, beta = 2/5), 1.136 (disc, 1/2), 1.022 (shell, 2/3) and 0.852 m/s^2 (ring, 1). They roll d = 2.00 m in
sqrt(2d/a_cm) = 1.81, 1.88, 1.98 and 2.17 s (asserted). (a) The four bodies on four lanes of the slope, drawn to
scale along it, at the arrival of the disc, t = 1.8767 s: the ball has stopped at the finish (2.00 m), the disc is at
2.00 m (accent), the shell at 1.80 m and the ring at 1.50 m (asserted). (b) The distance rolled, d = a_cm t^2/2,
against t from 0 to 2.3 s, each parabola ending at 2.00 m; the arrival times are the accent dots on the line d = 2.00 m.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

G = 9.81                                        # m/s^2, \const{g} of the book
ALPHA = 10.0
D = 2.00
GS = G * math.sin(math.radians(ALPHA))
BETA = {"ball": 2 / 5, "disc": 1 / 2, "shell": 2 / 3, "ring": 1.0}
ACC = {k: GS / (1 + b) for k, b in BETA.items()}
T = {k: math.sqrt(2 * D / a) for k, a in ACC.items()}
assert round(GS, 3) == 1.703
assert [round(ACC[k], 3) for k in BETA] == [1.217, 1.136, 1.022, 0.852]
assert [round(T[k], 2) for k in BETA] == [1.81, 1.88, 1.98, 2.17]
TD = T["disc"]
assert round(TD, 4) == 1.8767
POS = {k: min(D, ACC[k] * TD ** 2 / 2) for k in BETA}
assert [round(POS[k], 2) for k in BETA] == [2.00, 2.00, 1.80, 1.50]
assert round(T["ring"] / T["disc"], 3) == 1.155

RB = 0.1                                        # the radius of a body in the drawing (m)
LANE = 0.62                                     # the vertical distance between the lanes (m)
U = np.array([math.cos(math.radians(ALPHA)), -math.sin(math.radians(ALPHA))])     # down the slope
N = np.array([math.sin(math.radians(ALPHA)), math.cos(math.radians(ALPHA))])      # out of the slope
GREY = tint("ink", 0.7)
LIGHT = tint("ink", 0.86)

ALT = ("(a) Four parallel lanes of a slope at 10 degrees, one above the other, each 2.00 m long from a start mark to a "
       "dashed finishing line. At t = 1.88 s the ball, a grey disc, has reached the finish on the top lane; the "
       "disc, in the accent colour, is just at the finish on the second lane; the thin shell, a thin circle, has "
       "rolled 1.80 m; and the ring, a thick circle, 1.50 m. (b) The distance rolled in metres against the time "
       "from 0 to 2.3 s: four parabolas from the origin, each ending on the line at 2.00 m. The ball arrives first, "
       "at 1.81 s, then the disc at 1.88 s, the shell at 1.98 s and the ring at 2.17 s, each arrival marked with an "
       "accent dot.")


def body(c, name, p):
    """The sketch of a body of radius RB with its centre at p."""
    if name == "ball":
        c.circle(p, RB, color="ink", width=style.CONSTR, fill=GREY)
    elif name == "disc":
        c.circle(p, RB, color="accent", width=style.VECTOR, fill=tint("accent", 0.7))
        c.point(p, color="accent", r=0.9)
    elif name == "shell":
        c.circle(p, RB, color="ink", width=style.CONSTR, fill="white")
    else:
        c.circle(p, RB, color="ink", width=1.8, fill="white")


@figure("f3-04-rolling-race", size=(FULL, 2.5), panels=2, ratios=(1, 1.15), share=False, alt=ALT)
def race(a, b):
    finish = []
    for k, name in enumerate(BETA):
        o = np.array([0.0, -k * LANE])
        a.segment(o - 0.12 * U, o + (D + 0.15) * U, color="ink", width=style.VECTOR)
        a.tick(o, U, length=4.0)
        a.text(o - 0.12 * U, name, pos="left", size="footnotesize", gap=3)
        finish.append(o + D * U)
        s = POS[name]
        body(a, name, o + s * U + RB * N)
        if name in ("shell", "ring"):
            a.label(o + s * U + 2 * RB * N, f"{s:.2f}\\,\\mathrm{{m}}", pos="above", gap=2)
    top, bottom = finish[0] + 0.3 * N, finish[-1] - 0.1 * N
    a.segment(top, bottom, color="muted", width=style.CTRL, dash="dashed")
    a.label(top, f"{D:.2f}\\,\\mathrm{{m}}", pos="above", gap=2)
    o = np.array([0.0, -3 * LANE])
    a.segment(o, o + (1.0, 0), color="muted", width=style.CONSTR, dash="dashed")
    a.angle(o, o + U, o + (1.0, 0), label="\\alpha", r=40)
    a.label(0.9 * U + 0.3 * N, f"t = {TD:.2f}\\,\\mathrm{{s}}", pos="above", gap=0)
    a.caption = "at the arrival of the disc"

    f = ph.Frame(b, (0, 2.3), (0, 2.9), box=(0, 0, 3.9, 3.0))
    f.axes("t", "d", "s", "m", xticks=[0, 0.5, 1.0, 1.5, 2.0], yticks=[0, 0.5, 1.0, 1.5, 2.0], over=0.25)
    b.segment(f(0, D), f(2.3, D), color="muted", width=style.CTRL, dash="dashed")
    rows = {"ball": (2.25, "left"), "disc": (2.62, "left"), "shell": (2.62, "right"), "ring": (2.25, "right")}
    for name in BETA:
        tt, acc = T[name], ACC[name]
        f.curve(lambda t, acc=acc: acc * t * t / 2, 0, tt, color="ink", width=style.CURVE)
        y, pos = rows[name]
        b.segment(f(tt, D), f(tt, y), color="muted", width=style.CONSTR)
        b.text(f(tt, y), f"{name}, {tt:.2f} s", pos=pos, size="footnotesize", gap=2)
        f.point(tt, D, color="accent", r=2.2)
    b.caption = "distance rolled"
