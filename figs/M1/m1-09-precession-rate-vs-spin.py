"""M1, Chapter 9, fig:precession-rate-vs-spin. Omega = M g d / (I omega) for the wheel of ex:bicycle-wheel-precession
(M = 2.0 kg, k = 0.30 m, d = 0.20 m, g = 9.81 m/s^2, I = I3 = M k^2 = 0.18 kg m^2). The fast-spin region
Omega < omega / 10 begins at omega = 14.8 rad/s. The example, at f = 10 Hz, has omega = 62.8 rad/s and
Omega = 0.347 rad/s. The hollow dots are the mean precession rate of the full motion from sims/M1/top (the column
"mean" of rate.csv, the axle let go level and at rest): 0.686 of Omega at 5 rad/s, 0.934 at 10 rad/s, 0.98 at 14.8
rad/s, and within 1 per cent of Omega from 17.5 rad/s up. The figure reads sims/M1/top/out and checks it."""

import json
import math
import os

from phb.figlib import figure
from phb.figlib import physics as ph

from _m1_09 import Frame

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "sims", "M1", "top", "out")

M, K, D, G = 2.0, 0.30, 0.20, 9.81
I = M * K * K
TAU = M * G * D
W_EX = 2 * math.pi * 10
W_FAST = math.sqrt(10 * TAU / I)
assert (round(TAU / (I * W_EX), 3), round(W_FAST, 1)) == (0.347, 14.8)

ALT = ("A graph of the precession rate Omega, 0 to 3 radians per second, against the spin omega, 0 to 80 radians per "
       "second. A hyperbola falls from the top near omega = 7 and flattens toward the omega axis. The region to the "
       "right of omega = 14.8 is tinted and labelled fast spin, Omega less than omega over 10; the curve is solid "
       "there and dashed to its left. Hollow dots every 2.5 radians per second from omega = 5 show the mean rate of "
       "a simulation of the full motion: below the curve at small omega, 0.69 of it at omega = 5, and on the curve "
       "from about omega = 15. A dot at omega = 62.8 and Omega = 0.347 marks the wheel at 10 turns each second.")


def ratio(rate, w):
    """mean/slow in the row of the spin w."""
    j = [abs(x - w) < 1e-9 for x in rate["omega3"]].index(True)
    return rate["mean_over_slow"][j]


@figure("m1-09-precession-rate-vs-spin", size=(4.77, 2.4), alt=ALT)
def rate(c):
    with open(os.path.join(OUT, "summary.json"), encoding="utf-8") as fh:
        run = json.load(fh)
    assert (run["m"], run["k"], run["d"], run["g"], run["i1"], run["i3"]) == (M, K, D, G, 0.17, 0.18)
    assert run["theta0"] == 90 and run["within_1pc"] == 17.5
    tab = ph.read_table(os.path.join(OUT, "rate.csv"))
    ws, mean = list(tab["omega3"]), list(tab["mean"])
    assert ws[0] == 5 and ws[-1] == 80 and len(ws) == 31
    assert all(abs(s - TAU / (I * w)) < 1e-6 for w, s in zip(ws, tab["slow"], strict=True))
    assert (round(ratio(tab, 5), 3), round(ratio(tab, 10), 3), round(ratio(tab, 15), 2)) == (0.686, 0.934, 0.98)
    assert all(abs(r - 1) < 0.01 for w, r in zip(ws, tab["mean_over_slow"], strict=True) if w >= 17.5)
    assert abs(ratio(tab, 15) - 1) > 0.01 and max(mean) < 3

    f = Frame(c, (0, 80), (0, 3), (0, 0, 4.6, 2.4))
    c.region([f(W_FAST, 0), f(80, 0), f(80, 3), f(W_FAST, 3)], color="accent", k=0.9)
    f.axes(xlabel=r"\omega\ (\mathrm{rad/s})", ylabel=r"\Omega\ (\mathrm{rad/s})", xticks=[0, 20, 40, 60, 80],
           yticks=[0, 1, 2, 3])
    c.curve(f.fn(lambda w: TAU / (I * w), TAU / (I * 3), W_FAST), color="accent", dash="dashed")
    c.curve(f.fn(lambda w: TAU / (I * w), W_FAST, 80), color="accent")
    for w, m in zip(ws, mean, strict=True):
        c.point(f(w, m), color="ink", hollow=True, r=1.5)
    c.text(f(48, 2.55), "fast spin", pos="center", color="mutedtext")
    c.label(f(48, 2.15), r"\Omega < \omega/10", pos="center", color="mutedtext")
    c.point(f(54, 1.5), color="ink", hollow=True, r=1.5)
    c.text(f(55.5, 1.5), "simulation", pos="right", color="mutedtext")
    c.point(f(W_EX, TAU / (I * W_EX)), r=2.4)
    c.label(f(W_EX, TAU / (I * W_EX)), r"f = 10\ \mathrm{Hz}", pos="above right", size="footnotesize")
    c.label(f(30, TAU / (I * 30)), r"\Omega = \frac{Mgd}{I\omega}", pos="above right")
