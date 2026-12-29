"""M3, Chapter 7, fig:rgd-wobbles. The phone spun at 10 rad/s about each principal axis in turn, with 0.10 rad/s
about each of the other two, from Euler's equations (_m3_07.spins). The two small parts against time. (a) About
axis 1 they swing with the period 2 pi / (Omega sqrt((I3 - I1)(I2 - I1)/(I2 I3))) = 0.80 s; (b) about axis 2 they
grow, and the dashed lines are the solutions of the linear equations, with the growing part G = 0.0102 rad/s and
the shrinking part D = 0.0898 rad/s of ex:rgd-opening-growth (lambda = 7.77 per second); (c) about axis 3 they swing
with the period 0.64 s. All the numbers are asserted."""

import math

import numpy as np

import _m3_07 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

OM = 10.0
TT, WS = k.spins([(OM, 0.1, 0.1), (0.1, OM, 0.1), (0.1, 0.1, OM)], 1.6)
I = (k.I1, k.I2, k.I3)


def period(kk):
    i, j = [n for n in range(3) if n != kk]
    return 2 * math.pi / (OM * math.sqrt((I[kk] - I[i]) * (I[kk] - I[j]) / (I[i] * I[j])))


P1, P3 = period(0), period(2)
assert round(P1, 2) == 0.80 and round(P3, 2) == 0.64
for n, p in ((0, P1), (2, P3)):
    small = np.delete(WS[:, n, :], n, axis=1)
    assert np.max(np.abs(small)) < 0.17
    assert abs(2 * np.mean(np.diff(k.zeros(TT, small[:, 0]))) - p) < 0.01
LAM = k.LAM10
R = (k.I2 - k.I3) * OM / (k.I1 * LAM)
G = 0.5 * (0.1 + 0.1 / R)
D = 0.1 - G
assert round(R, 3) == -1.256 and round(abs(G), 4) == 0.0102 and round(abs(D), 4) == 0.0898
ETA3 = lambda t: G * np.exp(LAM * t) + D * np.exp(-LAM * t)
ETA1 = lambda t: R * (G * np.exp(LAM * t) - D * np.exp(-LAM * t))
assert abs(ETA1(0.0) - 0.1) < 1e-12 and abs(ETA3(0.0) - 0.1) < 1e-12
assert round(ETA1(0.5), 4) == -0.6222 and round(float(np.interp(0.5, TT, WS[:, 1, 0])), 4) == -0.6217
assert round(math.log(1 / abs(R * G)) / LAM, 3) == 0.561 and round(k.zeros(TT, np.abs(WS[:, 1, 0]) - 1)[0], 3) == 0.561
YB = 1.2
ALT = ("Three graphs of the two small parts of the angular velocity, in radians per second, against time from 0 to "
       "1.6 seconds, for a phone spun at 10 radians per second about axis 1, axis 2 and axis 3. (a) About axis 1 "
       "the two parts swing up and down by about 0.1 with a period of 0.80 seconds. (b) About axis 2 they start at "
       "0.1, one falls and one rises, and after half a second they shoot off the graph past 1, close to two dashed "
       "curves that grow as e to the lambda t. (c) About axis 3 they swing by about 0.1 with a period of 0.64 "
       "seconds.")


def panel(c, n, yb, title, tick=None):
    tick = tick or yb
    f = ph.Frame(c, (0, 1.65), (-yb, yb), box=(0, 0, 1.95, 1.7))
    f.axes("t", r"\omega_i", "s", "rad/s", xticks=[0, 0.5, 1, 1.5], yticks=[-tick, 0, tick],
           yticklabels=[f"{-tick:g}", "0", f"{tick:g}"], xat=-yb)
    c.path([f(0, 0), f(1.65, 0)], color="light", width=style.GRID)
    cols = {0: "series1", 1: "series2", 2: "series3"}
    for i in range(3):
        if i == n:
            continue
        y = WS[:, n, i]
        keep = np.cumsum(np.abs(y) > yb) == 0
        f.curve((TT[keep], y[keep]), color=cols[i], width=style.CURVE)
    c.caption = title
    return f


def names(c, f, n):
    """Name each small part above its first peak clear of the vertical axis; when the two first peaks lie closer than
    0.3 s, the second name moves on to the next peak of its curve, so that the names stand apart."""
    at = {}
    for i in range(3):
        if i != n:
            y = WS[:, n, i]
            top = [j for j in range(1, len(TT) - 1) if TT[j] > 0.15 and y[j] > y[j - 1] and y[j] >= y[j + 1]]
            at[i] = top
    i, m = sorted(at)
    jm = at[m][0] if abs(TT[at[m][0]] - TT[at[i][0]]) >= 0.3 else at[m][1]
    for q, j in ((i, at[i][0]), (m, jm)):
        assert 0.15 < TT[j] < 1.55     # the name stays inside the panel, which ends at 1.65 s
        c.label(f(TT[j], WS[j, n, q]), rf"\omega_{q + 1}", pos="above", color=("series1", "series2", "series3")[q],
                size="small", gap=1)


@figure("m3-07-wobbles", size=(FULL, 2.1), panels=3, share=False, alt=ALT)
def wobbles(a, b, c):
    fa = panel(a, 0, 0.5, "about axis 1: it swings", 0.2)
    names(a, fa, 0)
    a.arrow(fa(0.2, -0.25), fa(0.2 + P1, -0.25), color="ink", width=style.CTRL, both=True)
    a.label(fa(0.2 + P1 / 2, -0.25), rf"{P1:.2f}\,\mathrm{{s}}", pos="below", size="small", gap=1)
    fb = panel(b, 1, YB, "about axis 2: it grows")
    t = np.linspace(0, 1.65, 400)
    for fn in (ETA1, ETA3):
        y = fn(t)
        keep = np.abs(y) <= YB
        fb.curve((t[keep], y[keep]), color="ink", width=style.CTRL, dash="dashed")
    b.label(fb(0.7, 0.6), rf"\lambda = {LAM:.2f}\,\mathrm{{s^{{-1}}}}", pos="right", size="small")
    b.label(fb(0.05, 0.25), r"\omega_3", pos="above right", color="series3", size="small", gap=1)
    b.label(fb(0.05, -0.05), r"\omega_1", pos="below right", color="series1", size="small", gap=1)
    fc = panel(c, 2, 0.5, "about axis 3: it swings", 0.2)
    names(c, fc, 2)
    c.arrow(fc(0.2, -0.25), fc(0.2 + P3, -0.25), color="ink", width=style.CTRL, both=True)
    c.label(fc(0.2 + P3 / 2, -0.25), rf"{P3:.2f}\,\mathrm{{s}}", pos="below", size="small", gap=1)
