"""F3, Chapter 7, fig:lsi-lab-setup. The plan of @lab:lsi-two-routes: a hill in a park, the steps and the path.

(a) A model hill seen from above: a cone of height 24 m with a flat top of radius 8 m and a foot of radius 56.4 m, so
that the steps, straight up the south side and over the top to its centre B, are 62.0 m long along the ground
(asserted). Contour lines every 4 m. The path starts at the same foot A and winds anticlockwise round the hill; its
height follows the simulated profile of the table of the lab (0, 5.0, 9.5, 8.3, 16.0 and 24.0 m at 0, 72, 144, 216,
288 and 360 m along the ground), smoothly between the marks, and its turn per metre comes from the length along the
ground (asserted: 360 m). The marks S1 to S3 lie every 15.5 m on the steps, and P1 to P4 every 72 m on the path.
(b) The plan in time: the true height of each stop against the time of the stop, from the table, with the climbs as
lines (steps in ink, path in accent) and the walks down as dashed lines.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

H, RT, R0 = 24.0, 8.0, 56.4                 # m: the height, the radius of the flat top, the radius of the foot
SLOPE = H / (R0 - RT)


def height(r):
    return np.clip((R0 - r) * SLOPE, 0.0, H)


def radius(h):
    return R0 - h / SLOPE


L_STEPS = math.hypot(R0 - RT, H) + RT
assert round(L_STEPS, 1) == 62.0

# the path: the height against the length along the ground, smooth through the marks (a monotone cubic)
SM = np.array([0, 72, 144, 216, 288, 360.0])
HM = np.array([0, 5.0, 9.5, 8.3, 16.0, 24.0])


def pchip(x, xs, ys):
    d = np.diff(ys) / np.diff(xs)
    m = np.zeros_like(ys)
    for k in range(1, len(ys) - 1):
        m[k] = 0.0 if d[k - 1] * d[k] <= 0 else 2 / (1 / d[k - 1] + 1 / d[k])
    m[0], m[-1] = d[0], d[-1]
    i = np.clip(np.searchsorted(xs, x) - 1, 0, len(xs) - 2)
    hk = xs[i + 1] - xs[i]
    t = (x - xs[i]) / hk
    return ((2 * t**3 - 3 * t**2 + 1) * ys[i] + (t**3 - 2 * t**2 + t) * hk * m[i]
            + (-2 * t**3 + 3 * t**2) * ys[i + 1] + (t**3 - t**2) * hk * m[i + 1])


S_END = 352.0                                # m: the path reaches the rim of the top here, then goes straight to B
s = np.linspace(0, S_END, 3521)
h = pchip(s * 360 / S_END, SM, HM)
h[-1] = H
r = radius(h)
ds = np.diff(s)
dr, dh = np.diff(r), np.diff(h)
side = ds**2 - dr**2 - dh**2
assert side.min() > 0
theta = -math.pi / 2 + np.r_[0, np.cumsum(np.sqrt(side) / (0.5 * (r[1:] + r[:-1])))]
PATH = np.stack([r * np.cos(theta), r * np.sin(theta)], axis=1)
PATH = np.vstack([PATH, [[0.0, 0.0]]])
LEN = S_END + RT
assert round(LEN) == 360
A = np.array([0.0, -R0])
STEPS = np.array([A, [0.0, -RT], [0.0, 0.0]])


def on_steps(sk):
    u = sk / math.hypot(R0 - RT, H)
    return A + u * np.array([0.0, R0 - RT])


MARKS_S = [on_steps(sk) for sk in (15.5, 31.0, 46.5)]
MARKS_P = [PATH[int(round(sk * S_END / 360 * 10))] for sk in (72, 144, 216, 288)]

# the plan in time, from the table of the lab (true heights)
TS = [0, 1, 2, 3, 4]
HS = [0, 6, 12, 18, 24]
TP = [6, 8, 10, 12, 14, 16]
HP = [0, 5.0, 9.5, 8.3, 16.0, 24.0]

ALT = ("(a) A map of a round hill in a park, seen from above, with contour lines every 4 metres and a small flat top. "
       "The foot A is at the bottom of the map and the top B at the centre. The steps, in ink, go straight up from A "
       "to B, with the marks S1, S2 and S3 on them. The path, in the accent colour, starts at A, goes round the hill "
       "anticlockwise about two times, and reaches B; the marks P1 to P4 lie on it. A scale bar shows 20 metres. "
       "(b) A graph of the height of each stop in metres, from 0 to 24, against the time in minutes, from 0 to 22. "
       "The steps rise in a straight line from A at 0 minutes to B at 4 minutes. A dashed line goes down to A at 6 "
       "minutes. The path rises more slowly to B at 16 minutes, with one small dip, and a last dashed line goes "
       "down to A at 22 minutes.")


@figure("f3-07-lab-setup", size=(FULL, 2.6), panels=2, ratios=(1.0, 1.25), share=False, alt=ALT)
def setup(a, b):
    k = 1 / 30.0
    for hc in (4, 8, 12, 16, 20):
        a.circle((0, 0), radius(hc) * k, color="muted", width=style.CONSTR)
    a.circle((0, 0), R0 * k, color="ink", width=style.CONSTR)
    a.circle((0, 0), RT * k, color="muted", width=style.CONSTR, dash="dashed")
    a.path(PATH * k, color="accent", width=style.CURVE)
    a.path(STEPS * k, color="ink", width=style.CURVE)
    for p in MARKS_S:
        a.point(p * k, color="ink")
    for i, p in enumerate(MARKS_S):
        a.label(p * k, rf"\mathrm{{S{i + 1}}}", pos="left", size="footnotesize", gap=2.5)
    for i, p in enumerate(MARKS_P):
        a.point(p * k, color="accent")
        a.label(p * k, rf"\mathrm{{P{i + 1}}}", pos="below right" if i == 3 else "above right", size="footnotesize",
                gap=1.5, color="accent")
    a.point(A * k, color="ink")
    a.label(A * k, "A", pos="below", math=False, size="footnotesize", gap=3)
    a.point((0, 0), color="ink")
    a.label((0, 0), "B", pos="above right", math=False, size="footnotesize", gap=2)
    ph.dimension(a, (1.15, -1.95), (1.15 + 20 * k, -1.95), r"20\,\mathrm{m}", offset=0.0)
    a.caption = "the hill, top view"

    f = ph.Frame(b, (0, 23), (0, 26), box=(0, 0, 3.4, 2.3))
    f.axes("t", "h", "min", "m", xticks=[0, 4, 8, 12, 16, 20], yticks=[0, 8, 16, 24], over=0.25)
    f.curve((TS, HS), color="ink", width=style.CURVE)
    f.curve((TP, HP), color="accent", width=style.CURVE)
    f.curve(([4, 6], [24, 0]), color="muted", width=style.CONSTR, dash="dashed")
    f.curve(([16, 22], [24, 0]), color="muted", width=style.CONSTR, dash="dashed")
    for t_, h_ in zip(TS, HS):
        f.point(t_, h_, color="ink")
    for t_, h_ in zip(TP[1:], HP[1:]):
        f.point(t_, h_, color="accent")
    for t_ in (0, 6, 22):
        f.point(t_, 0, hollow=True, r=2.2)
    b.label(f(4, 24), "B", pos="above", math=False, size="footnotesize", gap=3)
    b.label(f(16, 24), "B", pos="above", math=False, size="footnotesize", gap=3)
    b.label(f(0, 0), "A", pos="above left", math=False, size="footnotesize", gap=2)
    b.label(f(22, 0), "A", pos="above", math=False, size="footnotesize", gap=3)
    b.text(f(2.4, 20), "steps", pos="left", size="footnotesize", halo=True)
    b.text(f(10.5, 14), "path", pos="center", size="footnotesize", color="accent", halo=True)
    b.caption = "the stops in time"
