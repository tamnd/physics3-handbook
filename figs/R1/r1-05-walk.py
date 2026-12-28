"""R1, Chapter 5, fig:std-walk, lab:std-walk and ex:std-walk-lean. Simulated readings of the walk, not a measurement.

The walker stands for 30 s, walks 280 m out at 1.40 m/s (200 s), stands for 60 s at the far mark, walks back at
1.60 m/s (175 s) and stands for 30 s: 495 s in all, one fix each second. Each fix has a position error of about 2 m
(a random walk that the satellites correct, here a sum of a slow and a fast Gaussian part) and a speed error of
0.08 m/s. A straight line fitted to the fixes of each leg gives the speeds of the text, 1.40 and 1.60 m/s.
(a) x across in metres and t up in seconds, one dot for each fifth fix, and the two fitted lines.
(b) The lean theta = v/c of each fifth fix, in nanoradians: 4.67 nrad out and -5.34 nrad back.
"""

import math
import random

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

C = 299792458.0
D, V_OUT, V_BACK = 280.0, 1.40, 1.60
T_A = 30.0
T_B = T_A + D / V_OUT
T_C = T_B + 60.0
T_D = T_C + D / V_BACK
T_END = T_D + 30.0
assert (T_B, T_C, T_D, T_END) == (230.0, 290.0, 465.0, 495.0)


def truth(t: float) -> tuple[float, float]:
    """The true place (m) and velocity (m/s) at the time t."""
    if t < T_A:
        return 0.0, 0.0
    if t < T_B:
        return V_OUT * (t - T_A), V_OUT
    if t < T_C:
        return D, 0.0
    if t < T_D:
        return D - V_BACK * (t - T_C), -V_BACK
    return 0.0, 0.0


def simulate(seed: int):
    rng = random.Random(seed)
    slow = 0.0
    fixes = []
    for k in range(int(T_END) + 1):
        t = float(k)
        x, v = truth(t)
        slow = 0.97 * slow + rng.gauss(0.0, 0.35)
        fixes.append((t, x + slow + rng.gauss(0.0, 1.0), v + rng.gauss(0.0, 0.08)))
    return fixes


def fit(pts):
    n = len(pts)
    mt = sum(p[0] for p in pts) / n
    mx = sum(p[1] for p in pts) / n
    b = sum((p[0] - mt) * (p[1] - mx) for p in pts) / sum((p[0] - mt) ** 2 for p in pts)
    return b, mx - b * mt


FIXES = simulate(5)
OUT = [f for f in FIXES if T_A + 5 <= f[0] <= T_B - 5]
BACK = [f for f in FIXES if T_C + 5 <= f[0] <= T_D - 5]
S_OUT, I_OUT = fit(OUT)
S_BACK, I_BACK = fit(BACK)
assert round(S_OUT, 2) == 1.40 and round(S_BACK, 2) == -1.60
assert max(abs(f[1] - truth(f[0])[0]) for f in FIXES) < 8.0
TH_OUT, TH_BACK = V_OUT / C * 1e9, -V_BACK / C * 1e9
assert round(TH_OUT, 1) == 4.7 and round(TH_BACK, 1) == -5.3
EVERY = 5

ALT = ("Simulated readings, two graphs side by side. The first shows the time in seconds, from 0 to 500, up "
       "against the place in metres, from 0 to 300, across. Open dots, one for each fifth fix, rise upright at 0 "
       "metres for 30 seconds, lean to the right up to 280 metres, rise upright there for 60 seconds, lean back to "
       "the left to 0, and rise upright again. Two straight lines fit the two leaning legs, labelled 1.40 metres "
       "per second and 1.60 metres per second. The second shows the angle of lean in nanoradians, from minus 6 to "
       "6, against the time in seconds. The dots lie near 0 while the walker stands, near 4.7 on the way out and "
       "near minus 5.3 on the way back, with dashed lines at those values.")


@figure("r1-05-walk", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def walk(a, b):
    f = ph.Frame(a, (-20, 300), (0, 500), box=(0, 0, 1.9, 1.9))
    f.axes("x", "t", "m", "s", xticks=[0, 100, 200, 300], yticks=[0, 100, 200, 300, 400, 500])
    for t, x, _ in FIXES[::EVERY]:
        f.point(x, t, color="ink", r=1.3, hollow=True)
    for s, i, t0, t1 in ((S_OUT, I_OUT, T_A, T_B), (S_BACK, I_BACK, T_C, T_D)):
        a.path([f(s * t0 + i, t0), f(s * t1 + i, t1)], color="accent", width=style.VECTOR)
    a.label(f(120.0, T_A + 120.0 / V_OUT), r"1.40\ \mathrm{m/s}", pos="above left", color="accent", gap=5)
    a.label(f(140.0, T_C + (D - 140.0) / V_BACK), r"1.60\ \mathrm{m/s}", pos="above right", color="accent", gap=5)
    a.caption = "the world line in metres and seconds"
    g = ph.Frame(b, (0, 500), (-7, 7), box=(0, 0, 2.0, 1.9))
    g.axes("t", r"\theta", "s", "nrad", xticks=[0, 100, 200, 300, 400, 500], yticks=[-6, -4, -2, 0, 2, 4, 6])
    for th, t0, t1 in ((TH_OUT, T_A, T_B), (TH_BACK, T_C, T_D)):
        b.path([g(t0, th), g(t1, th)], color="accent", width=style.CONSTR, dash="dashed")
    for t, _, v in FIXES[::EVERY]:
        g.point(t, v / C * 1e9, color="ink", r=1.3, hollow=True)
    b.label(g(T_B, TH_OUT), "4.7", pos="right", color="accent", gap=4)
    b.label(g(T_C, TH_BACK), "-5.3", pos="left", color="accent", gap=4)
    b.caption = "the lean on a diagram in metres"
