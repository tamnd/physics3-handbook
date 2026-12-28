"""M3, Chapter 4, fig:noe-fork. The lab of @sec:noe-hoop-lab: a bead on a hoop of radius 0.12 m turned at the rate
Omega. (a) The angle of rest against Omega: the bottom up to Omega_c = 9.04 rad/s, then cos(theta_b) = g/(R Omega^2).
The band is where friction with mu = 0.1 can hold the bead. (b) cos(theta_b) against 1/Omega^2: a straight line of
slope g/R up to cos = 1 at 1/Omega^2 = 0.01223 s^2."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

G, R, MU = 9.81, 0.12, 0.1
WC = math.sqrt(G / R)
assert abs(WC - 9.04) < 0.005


def rest(w):
    return 0.0 if w <= WC else math.degrees(math.acos(G / (R * w * w)))


assert [round(rest(w)) for w in (10, 12, 15, 20)] == [35, 55, 69, 78]
# For each angle the friction holds the bead for Omega between w_lo and w_hi (see @exr:noe-friction-band).
TH = np.radians(np.linspace(0.05, 84.0, 900))
S, C = np.sin(TH), np.cos(TH)
W_LO = np.sqrt(np.clip(G * (S - MU * C) / (R * S * (C + MU * S)), 0, None))
W_HI = np.sqrt(G * (S + MU * C) / (R * S * (C - MU * S)))
assert abs(math.degrees(TH[W_LO <= 10].max()) - 48) < 0.5
W = np.linspace(0, 20, 401)
REST = np.array([rest(w) for w in W])
ALT = ("Two graphs. (a) The angle of rest of the bead against the rate of the hoop from 0 to 20 radians per second. "
       "It is zero up to 9.04, then rises steeply and bends over towards 90 degrees, passing 35, 55, 69 and 78 degrees "
       "at 10, 12, 15 and 20. A shaded band around the curve, widest near the fork, shows where friction can hold the "
       "bead. (b) The cosine of the angle against one over the rate squared: a straight line from the origin up to "
       "the value 1 at 0.0122 seconds squared, then level at 1.")


@figure("m3-04-fork", size=(FULL, 2.4), panels=2, alt=ALT)
def fork(a, b):
    f = ph.Frame(a, (0, 20), (0, 90), box=(0, 0, 3.0, 2.0))
    f.axes(r"\Omega", r"\theta_\mathrm{b}", xunit="rad/s", yunit=r"^\circ", xticks=[0, 5, 10, 15, 20],
           yticks=[0, 30, 60, 90])
    band = [f(min(w, 20.0), math.degrees(t)) for w, t in zip(W_LO, TH)]
    band += [f(min(w, 20.0), math.degrees(t)) for w, t in zip(W_HI[::-1], TH[::-1])]
    band = [f(0, 0)] + band + [f(20, 0)]
    a.region(band, color="series2")
    f.curve((W[W >= WC], np.zeros(np.sum(W >= WC))), color="series1", width=style.CTRL, dash="dashed")
    f.curve((W, REST), color="series1", width=style.CURVE)
    for w in (10, 12, 15, 20):
        f.point(w, rest(w), color="series1", r=1.6)
    a.label(f(WC, 0), r"\Omega_\mathrm{c}", pos="above left", gap=3)
    a.caption = "the fork"
    g = ph.Frame(b, (0, 0.016), (0, 1.2), box=(0, 0, 3.0, 2.0))
    g.axes(r"1/\Omega^2", r"\cos\theta_\mathrm{b}", xunit=r"s^2", xticks=[0, 0.005, 0.010, 0.015],
           yticks=[0, 0.5, 1.0])
    x1 = R / G
    g.curve((np.array([0, x1, 0.016]), np.array([0, 1, 1])), color="series1", width=style.CURVE)
    for w in (10, 12, 15, 20):
        g.point(1 / w ** 2, G / (R * w * w), color="series1", r=1.6)
    b.label(g(0.0045, 0.37), r"\text{slope } g/R", pos="below right", gap=3, math=True)
    b.caption = "a straight line"
