"""F3, Chapter 2, fig:ser-log-radius. The series of ln(1 + x) converges only for -1 < x <= 1.

(a) ln(1 + x) (solid) for x from -0.95 to 2, and its Taylor polynomials of @eq:ser-log of order 1, 2, 5 and 10 (thin,
in four dash patterns), cut at y = -3 and 3. The band -1 < x < 1 is shaded grey and x = 1 is dotted. At x = 0.5 the
polynomial of order 10 is within 1e-4 of the curve; at x = 1.8 it is off by more than 1 (asserted). (b) The partial
sums S_N for N = 1 to 12 at x = 0.5, 1 and 1.5, as dots joined by thin lines, and the limits ln 1.5 = 0.4055,
ln 2 = 0.6931 and ln 2.5 = 0.9163 (accent). The text prints S_10 = 0.6456 and S_1000 = 0.6926 at x = 1, and an error
below 1e-6 for 15 terms at x = 0.5 (asserted). At x = 1.5 the sums swing wider at each step from N = 3 on (asserted); they leave the
frame after N = 7, where the line stops. Their dots are larger and grey, those at x = 1 hollow.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

YL = 3.0


def term(x, k: int):
    return (-1) ** (k + 1) * np.asarray(x, float) ** k / k


def taylor_log(x, n: int):
    """The Taylor polynomial of ln(1 + x) about 0 of order n."""
    return sum(term(x, k) for k in range(1, n + 1))


def sums(x: float, n: int) -> np.ndarray:
    """The partial sums S_1 to S_n of the series at x."""
    return np.cumsum([float(term(x, k)) for k in range(1, n + 1)])


def pieces(xs, ys, lo: float, hi: float) -> list[np.ndarray]:
    """The parts of the polyline (xs, ys) inside lo <= y <= hi, cut where it crosses lo or hi."""
    out, cur = [], []
    for i in range(len(xs)):
        if lo <= ys[i] <= hi:
            if not cur and i > 0:
                b = hi if ys[i - 1] > hi else lo
                s = (b - ys[i - 1]) / (ys[i] - ys[i - 1])
                cur.append((xs[i - 1] + s * (xs[i] - xs[i - 1]), b))
            cur.append((xs[i], ys[i]))
        elif cur:
            b = hi if ys[i] > hi else lo
            s = (b - ys[i - 1]) / (ys[i] - ys[i - 1])
            cur.append((xs[i - 1] + s * (xs[i] - xs[i - 1]), b))
            out.append(np.array(cur))
            cur = []
    if len(cur) > 1:
        out.append(np.array(cur))
    return out


assert abs(float(taylor_log(0.5, 10)) - math.log(1.5)) < 1e-4 and abs(float(taylor_log(1.8, 10)) - math.log(2.8)) > 1
assert round(math.log(1.5), 4) == 0.4055 and round(math.log(2), 4) == 0.6931 and round(math.log(2.5), 4) == 0.9163
assert round(sums(1.0, 10)[-1], 4) == 0.6456 and round(sums(1.0, 1000)[-1], 4) == 0.6926
assert abs(sums(0.5, 15)[-1] - math.log(1.5)) < 1e-6
SW = np.abs(np.diff(sums(1.5, 12)))        # the steps 1.5^N/N, N = 2 to 12
assert np.all(np.diff(SW[1:]) > 0)
YB = (-0.6, 2.6)                            # the frame of (b)
assert all(YB[0] < s < YB[1] for s in sums(1.5, 7)) and not YB[0] < sums(1.5, 8)[-1] < YB[1]

ORDERS = ((1, "dotted"), (2, "dash dot"), (5, "densely dashed"), (10, "dashed"))
POINTS = ((1.5, "dotted", "muted", 2.6), (0.5, "solid", "ink", 1.7), (1.0, "dashed", "ink", 2.0))  # x, line, dot, r

ALT = ("(a) A graph of ln of 1 plus x for x from minus 1 to 2, a solid curve that plunges at the left and rises "
       "ever more slowly at the right. The band from minus 1 to 1 is shaded, and a dotted vertical line stands at "
       "x = 1. Four dashed polynomials, of order 1, 2, 5 and 10, follow the curve near 0; inside the band the higher "
       "orders follow it farther, but beyond x = 1 the polynomials of order 5 and 10 swing away, out of the top and "
       "the bottom of the graph. (b) The partial sums against the number of terms N from 1 to 12, for x = 0.5, 1 and "
       "1.5, as dots joined by thin lines, with a horizontal line at each limit: ln 1.5 = 0.4055, ln 2 = 0.6931 and "
       "ln 2.5 = 0.9163. At x = 0.5 the sums settle on their line after a few terms. At x = 1 they zigzag about "
       "their line and close in slowly. At x = 1.5 they zigzag ever wider and leave the graph after 7 terms.")


@figure("f3-02-log-radius", size=(FULL, 2.7), panels=2, ratios=(1.1, 1.0), share=False, alt=ALT)
def log_radius(a, b):
    f = ph.Frame(a, (-1, 2), (-YL, YL), box=(0, 0, 4.9, 4.6))
    a.region([f(-1, -YL), f(1, -YL), f(1, YL), f(-1, YL)], color="ink", k=0.9)
    f.axes("x", "y", xticks=[-1, 0, 1, 2], yticks=[-3, -2, -1, 0, 1, 2, 3], grid=False)
    a.segment(f(1, -YL), f(1, YL), color="ink", width=style.CTRL, dash="dotted")
    xs = np.linspace(-0.95, 2, 1181)
    f.curve((xs, np.log1p(xs)), color="ink")
    for n, dash in ORDERS:
        for piece in pieces(xs, taylor_log(xs, n), -YL, YL):
            f.curve((piece[:, 0], piece[:, 1]), color="ink", width=style.VECTOR, dash=dash)
    for n, x, pos in ((1, 2.0, "right"), (2, 2.0, "right"), (5, None, "above"), (10, None, "below")):
        if x is None:
            ys = taylor_log(xs, n)
            k = int(np.argmax((xs > 1) & (np.abs(ys) > YL)))
            x, y = float(xs[k]), math.copysign(YL, float(ys[k]))
        else:
            y = float(taylor_log(x, n))
        a.label(f(x, y), f"n = {n}", pos=pos, gap=2)
    a.label(f(-0.6, math.log1p(-0.6)), "\\ln(1 + x)", pos="right", gap=4)
    a.caption = "the polynomials"

    g = ph.Frame(b, (0, 12.5), YB, box=(0, 0, 4.4, 4.6))
    g.axes("N", "S_N", xticks=[1, 4, 8, 12], yticks=[0, 1, 2], grid=False)
    ns = np.arange(1, 13)
    for x in (0.5, 1.0, 1.5):
        b.segment(g(0, math.log1p(x)), g(12.5, math.log1p(x)), color="accent", width=style.CTRL)
    for x, dash, col, r in POINTS:
        s = sums(x, 12)
        piece = pieces(ns, s, *YB)[0]
        g.curve((piece[:, 0], piece[:, 1]), color="ink", width=style.CONSTR, dash=dash)
        for n, v in zip(ns, s, strict=True):
            if n <= piece[-1, 0]:
                g.point(n, v, r=r, color=col, hollow=x == 1.0)
    b.label(g(12.5, math.log(1.5)), "\\ln 1.5", pos="below right", color="accent", gap=1)
    b.label(g(12.5, math.log(2.0)), "\\ln 2", pos="right", color="accent", gap=2)
    b.label(g(12.5, math.log(2.5)), "\\ln 2.5", pos="above right", color="accent", gap=1)
    b.label(g(10.5, math.log(1.5)), "x = 0.5", pos="below", gap=4)
    b.label(g(11, sums(1.0, 11)[-1]), "x = 1", pos="above", gap=10)
    b.label(g(7, sums(1.5, 7)[-1]), "x = 1.5", pos="left", gap=4)
    b.caption = "the partial sums"
