"""F4, Chapter 6, fig:pde-energy. The energy of the difference of two solutions falls.

The difference w of two solutions of the diffusion equation on 0 <= x <= L with the same end values obeys the same
equation with w = 0 at both ends. Here w starts as 1 on 0.3 < x/L < 0.7 and 0 elsewhere, so E0 = (1/2) int w^2 dx
= 0.2 L. Its sine series has b_n = (2/(n pi)) (cos 0.3 n pi - cos 0.7 n pi) and each mode decays as
exp(-n^2 pi^2 s) with s = D t/L^2 (4000 terms). (a) w at s = 0, 0.01, 0.03 and 0.1 in ink with the dashes of
style.SERIES_DASH; the middle value is 0.843, 0.585 and 0.279 (asserted). (b) E/E0 against s (accent): 0.609 at
0.01, 0.388 at 0.03 and 0.0973 at 0.1 (asserted, dot at 0.1). It only falls.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

N = np.arange(1, 4001)
B = 2 / (N * math.pi) * (np.cos(0.3 * N * math.pi) - np.cos(0.7 * N * math.pi))
X = np.linspace(0.0, 1.0, 201)
SIN = np.sin(np.outer(N, X) * math.pi)


def w(s):
    return (B * np.exp(-N ** 2 * math.pi ** 2 * s)) @ SIN


def ratio(s):
    return float(np.sum(B ** 2 * np.exp(-2 * N ** 2 * math.pi ** 2 * s)) / 2 / 0.4)


S = [0.01, 0.03, 0.1]
W = [np.where((X > 0.3) & (X < 0.7), 1.0, 0.0)] + [w(s) for s in S]
assert [round(float(v[100]), 3) for v in W[1:]] == [0.843, 0.585, 0.279]
assert [round(ratio(s), 4) for s in S] == [0.6092, 0.3882, 0.0973]
SS = np.linspace(0.0, 0.1, 201)
ER = np.array([1.0] + [ratio(s) for s in SS[1:]])
assert np.all(np.diff(ER) < 0)
NAMES = ["s = 0", "0.01", "0.03", "0.1"]
AT = [(0.5, 1.0), (0.5, 0.843), (0.5, 0.585), (0.5, 0.279)]

ALT = ("(a) Four profiles of a difference w across a bar from end to end. The first is a flat-topped block of "
       "height 1 in the middle, solid. Later ones, dashed, dotted and dash-dotted, are rounded humps that sink and "
       "spread, to a low hump of height about 0.28, always zero at the two ends. (b) A coloured curve of the "
       "energy of the difference, as a share of its start, against the time: it drops steeply at first, then more "
       "slowly, to about 0.1 at the end, and never rises.")


@figure("f4-06-energy", size=(FULL, 1.8), panels=2, share=False, alt=ALT)
def energy(a, b):
    f = ph.Frame(a, (0, 1), (0, 1.1), box=(0, 0, 2.2, 1.5))
    f.axes("x/L", "w", xticks=[0, 0.5, 1], yticks=[0, 0.5, 1], grid=False)
    for k in range(4):
        f.curve((X, W[k]), color="ink", width=style.CURVE if k == 0 else style.VECTOR, dash=style.SERIES_DASH[k])
    for k in range(4):
        a.label(f(*AT[k]), NAMES[k], pos="above" if k == 0 else "below", size="small",
                gap=1.5 if k == 0 else 4)
    a.caption = "the difference at four times"

    g = ph.Frame(b, (0, 0.1), (0, 1.1), box=(0, 0, 2.2, 1.5))
    g.axes("s", "E/E_0", xticks=[0, 0.05, 0.1], yticks=[0, 0.5, 1], grid=False)
    g.curve((SS, ER), color="accent", width=style.CURVE)
    g.point(0.1, ratio(0.1), r=1.8)
    b.label(g(0.1, ratio(0.1)), "0.097", pos="above", size="small", gap=3)
    b.caption = "its energy"
