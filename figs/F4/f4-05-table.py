"""F4, Chapter 5, fig:lpl-table. Four entries of the table as pairs of plots.

Each panel draws f(t) for 0 <= t <= 6 on the left (ink) and its transform F(s) for 0 < s <= 4 on the right (accent),
cut at F = 2: (a) 1 and 1/s; (b) e^(-t) and 1/(s + 1); (c) sin t and 1/(s^2 + 1); (d) t and 1/s^2. Each transform is
checked against the trapezoid rule at s = 1.5 with t up to 40 (asserted to 1e-4).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T = np.linspace(0, 6, 241)
S = np.linspace(0.05, 4, 396)
PAIRS = [
    (lambda t: np.ones_like(t), lambda s: 1 / s, "1", "1/s"),
    (lambda t: np.exp(-t), lambda s: 1 / (s + 1), "e^{-t}", "1/(s + 1)"),
    (np.sin, lambda s: 1 / (s * s + 1), "\\sin t", "1/(s^2 + 1)"),
    (lambda t: t, lambda s: 1 / (s * s), "t", "1/s^2"),
]
TT = np.linspace(0, 40, 40001)
for f, F, _, _ in PAIRS:
    g = f(TT) * np.exp(-1.5 * TT)
    assert abs(float(np.sum((g[1:] + g[:-1]) / 2 * np.diff(TT))) - F(1.5)) < 1e-4

ALT = ("Four panels, each with two small graphs side by side, a function of time on the left and its transform, a "
       "function of s, on the right. (a) A flat line at 1, and a curve 1 over s that falls steeply from the top. "
       "(b) A curve that decays from 1, and a curve that falls from 1 slowly. (c) A sine wave, and a curve that falls "
       "from 1 like a bell. (d) A rising straight line, and a curve 1 over s squared that falls more steeply than in "
       "(a).")


def pair(c, k):
    f, F, ft, Ft = PAIRS[k]
    p = ph.Frame(c, (0, 6), (-1.1, 2.2), box=(0, 0, 1.0, 1.0))
    p.axes("t", "", xticks=[0, 3, 6], yticks=[-1, 0, 1, 2], grid=False, xat=-1.1)
    c.path([p(0, 0), p(6, 0)], color="light", width=style.GRID)
    y = f(T)
    keep = y <= 2.2                                # the ramp leaves the box at t = 2.2
    p.curve((T[keep], y[keep]), color="ink", width=style.CURVE)
    c.label(p(3, 2.2), ft, pos="above", size="small")
    q = ph.Frame(c, (0, 4), (-1.1, 2.2), box=(1.7, 0, 2.7, 1.0))
    q.axes("s", "", xticks=[0, 2, 4], yticks=[0, 1, 2], grid=False, xat=-1.1)
    c.path([q(0, 0), q(4, 0)], color="light", width=style.GRID)
    Fs = F(S)
    keep = Fs <= 2.2
    q.curve((S[keep], Fs[keep]), color="accent", width=style.CURVE)
    c.label(q(2.6, 2.2), Ft, pos="above", size="small", color="accent")


@figure("f4-05-table", size=(FULL, 3.0), panels=4, cols=2, share=False, alt=ALT)
def table(a, b, c, d):
    for k, cv in enumerate((a, b, c, d)):
        pair(cv, k)
    a.caption = "a step"
    b.caption = "a decay"
    c.caption = "a sine"
    d.caption = "a ramp"
