"""Q1, Chapter 6, fig:rth-marble-board. The board of lab:rth-hidden-shape seen from above, to scale: a board of
W = 50 cm with a disc of radius 5 cm at its middle and marbles of radius 0.8 cm. Three marbles come in from the near
edge: one misses, one hits at b = 4.5 cm and leaves by a side, one hits at b = -1 cm and goes back. The dotted lines
from the middle to the corners split the edges into the classes of the far edge, the sides and the near edge."""

import math
import sys

sys.path.insert(0, "figs/Q1")

from _q1_06b import R_D, R_M, W  # noqa: E402

from phb.figlib import WIDE, figure  # noqa: E402

ALT = ("A view from above of a square drawn with dashed lines and labelled board, with a double arrow W = 50 cm "
       "along its lower edge. A grey disc lies near its middle. Thin dotted lines run from the centre of the disc to "
       "the four corners of the square. The upper edge is labelled far edge, the left and right edges are labelled "
       "sides, and the lower edge is labelled near edge. Three marble paths start at small circles below the lower "
       "edge and go up. The first passes the disc and leaves through the upper edge. The second touches the disc on "
       "its right side and turns to leave through the right edge. The third meets the disc near its lowest point "
       "and goes back down through the lower edge.")

S = 0.1                         # drawing units per cm
CX = CY = W / 2
A = R_D + R_M


def bounce(b: float) -> tuple[tuple, tuple, float]:
    """The centre of a marble on the line x = CX + b at its contact with the disc, its new direction, and the angle
    (degrees) through which it turns."""
    p = (CX + b, CY - math.sqrt(A * A - b * b))
    n = ((p[0] - CX) / A, (p[1] - CY) / A)
    v = (-2 * n[1] * n[0], 1 - 2 * n[1] * n[1])
    return p, v, math.degrees(math.acos(v[1]))


def leave(p, v) -> tuple:
    """Where the line from p in the direction v leaves the board."""
    ts = [t for t in ((0 - p[0]) / v[0] if v[0] else math.inf, (W - p[0]) / v[0] if v[0] else math.inf,
                      (0 - p[1]) / v[1] if v[1] else math.inf, (W - p[1]) / v[1] if v[1] else math.inf) if t > 0]
    t = min(ts)
    return p[0] + t * v[0], p[1] + t * v[1]


P2, V2, T2 = bounce(4.5)
P3, V3, T3 = bounce(-1.0)
E2, E3 = leave(P2, V2), leave(P3, V3)
assert f"{T2:.1f}" == "78.2" and f"{T3:.1f}" == "160.1"
assert f"{E2[0]:.0f}" == "50" and 0 < E2[1] < W and f"{E3[1]:.0f}" == "0"


def q(x, y):
    return (x * S, y * S)


@figure("q1-06-marble-board", size=(WIDE, 3.3), alt=ALT)
def marble_board(c):
    c.path([q(0, 0), q(W, 0), q(W, W), q(0, W)], closed=True, dash="dashed", color="ink", width=0.6)
    c.circle(q(CX, CY), R_D * S, fill="muted!40", color="ink", width=0.6)
    for x, y in ((0, 0), (W, 0), (W, W), (0, W)):
        c.segment(q(CX, CY), q(x, y), color="muted", dash="dotted", width=0.5)
    c.text(q(CX, W), "far edge", pos="above", gap=3)
    c.text(q(0, 40), "side", pos="left", gap=3)
    c.text(q(W, 40), "side", pos="right", gap=3)
    c.text(q(38, 0), "near edge", pos="below", gap=3)
    c.text(q(W, W), "board", pos="above right", gap=2)
    c.arrow(q(0, -9), q(W, -9), both=True, color="ink", width=0.5)
    c.label(q(15, -9), r"W = 50\ \mathrm{cm}", pos="below", gap=3)
    for x in (10.0, CX + 4.5, CX - 1.0):
        c.circle(q(x, -4), R_M * S, color="ink", width=0.5)
    c.arrow(q(10, -4 + R_M), q(10, W + 3), color="accent", width=0.8)
    c.path([q(CX + 4.5, -4 + R_M), q(*P2)], color="accent", width=0.8)
    c.arrow(q(*P2), q(E2[0] + 3 * V2[0], E2[1] + 3 * V2[1]), color="accent", width=0.8)
    c.path([q(CX - 1.0, -4 + R_M), q(*P3)], color="accent", width=0.8)
    c.arrow(q(*P3), q(E3[0] + 3 * V3[0], E3[1] + 3 * V3[1]), color="accent", width=0.8)
