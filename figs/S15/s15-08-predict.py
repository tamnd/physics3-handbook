"""S15, Chapter 8, fig:cmo-predict (the Predict of the opening). A diver at take-off, with her centre of mass and
her velocity (an open arrow, not to scale), and the dashed parabola of a ball thrown from her centre of mass with
the same velocity (no air drag). Near the top she is drawn in a tuck with a question mark and no sign of the centre
of mass: where does it go? (The answer is in sec:cmo-motion: it stays on the parabola.)
"""

from _s15_03a import open_arrow
from _s15_08a import TAKEOFF, TUCK, board, body, path_y, pose, water

import numpy as np

from phb.figlib import figure
from phb.figlib import style

H = 1.25
TIP = 0.95
TOP_Y = 0.7
XT, YT = 2.15, 2.1

ALT = ("A diver stands on the end of a diving board with her arms up, ready to leave it. The sign of her centre of "
       "mass, a circle in four quarters, has an open arrow from it that points up and to the right, marked v. A "
       "dashed curve starts at the sign, rises to a top and falls to the water. Near the top of the curve the "
       "diver is drawn folded into a tuck, with a question mark beside her and no sign of her centre of mass.")


@figure("s15-08-predict", size=(3.6, 2.2), alt=ALT)
def predict(c):
    j, g = pose(H, *TAKEOFF)
    x0 = TIP - 0.18
    y0 = TOP_Y + (g - j["foot"])[1]
    k = (YT - y0) / (XT - x0) ** 2
    board(c, -0.15, TIP, TOP_Y)
    xs = np.linspace(x0, XT + np.sqrt(YT / k), 120)
    water(c, 0.05, xs[-1] + 0.25)
    c.curve([(x, path_y(x, x0, y0, XT, YT)) for x in xs], color="muted", width=style.VECTOR, dash="dashed")
    body(c, (x0, y0), H, *TAKEOFF)
    u = np.array([1.0, 2 * k * (XT - x0)])
    u = u / np.hypot(*u)
    p = np.array([x0, y0]) + 0.1 * u
    q = p + 0.6 * u
    open_arrow(c, tuple(p), tuple(q))
    c.label(tuple((p + q) / 2 + 0.1 * np.array([u[1], -u[0]])), "v", pos="right", gap=3)
    body(c, (XT + 0.05, YT + 0.02), H, *TUCK, mark=False)
    c.label((XT + 0.4, YT + 0.1), "?", pos="right")
