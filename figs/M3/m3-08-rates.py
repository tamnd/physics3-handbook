"""M3, Chapter 8, fig:gyr-rates. The two rates of steady precession (eq:gyr-two-rates) of the model top of _m3_08 at
the tilt 30 degrees, against its spin omega_3, on logarithmic scales. Below omega_min = 75.2 rad/s there is no
steady precession; there the two rates meet at 17.4 rad/s. The dotted lines are the limits of a fast top: the slow
rate m g l/(I3 omega_3) and the fast rate I3 omega_3/(I1 cos theta). The dots mark the top of ex:gyr-top-precession
at 100 turns a second: 1.044 rad/s and 289 rad/s."""

import math

import numpy as np

import _m3_08 as k
from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

C = math.cos(k.TH0)
WS = np.geomspace(k.WMIN, 3000, 400)
WS[0] = k.WMIN * (1 + 1e-12)
SL = np.array([k.two_rates(w, k.TH0)[0] for w in WS])
FA = np.array([k.two_rates(w, k.TH0)[1] for w in WS])
RMIN = k.I3 * k.WMIN / (2 * k.I1 * C)
assert round(RMIN, 1) == 17.4 and abs(SL[0] - FA[0]) < 0.01
ALT = ("A graph on logarithmic scales of the precession rate in radians per second, from 0.3 to 3000, against the spin "
       "omega 3 in radians per second, from 50 to 3000. Two curves start together at a dot at a spin of 75 and a rate "
       "of 17. The upper one, dashed, rises along a dotted straight line, the fast rate, and the lower one falls "
       "along a dotted straight line, the slow rate: a spin ten times larger gives a slow rate ten times smaller. "
       "Two dots at a spin of 628 mark the rates 1.04 and 289.")


@figure("m3-08-rates", size=(WIDE, 2.6), alt=ALT)
def rates(c):
    lg = np.log10
    f = ph.Frame(c, (lg(50), lg(3000)), (lg(0.3), lg(3000)), box=(0, 0, 3.0, 2.2))
    f.axes(r"\omega_3", r"\dot\phi", "rad/s", "rad/s", xticks=[2, 3], yticks=[0, 1, 2, 3],
           xticklabels=["100", "1000"], yticklabels=["1", "10", "100", "1000"])
    for lo in range(1, 4):
        for m in range(2, 10):
            for x in ([lg(m * 10**lo)] if 50 <= m * 10**lo <= 3000 else []):
                c.tick(f(x, lg(0.3)), (0, 1), length=2.0)
    for lo in range(-1, 4):
        for m in range(2, 10):
            if 0.3 <= m * 10**lo <= 3000:
                c.tick(f(lg(50), lg(m * 10**lo)), (1, 0), length=2.0)
    wd = np.geomspace(50, 3000, 100)
    f.curve((lg(wd), lg(k.MGL / (k.I3 * wd))), color="muted", width=style.CTRL, dash="dotted")
    wf = np.geomspace(50, 3000 * 0.8, 100)
    f.curve((lg(wf), lg(k.I3 * wf / (k.I1 * C))), color="muted", width=style.CTRL, dash="dotted")
    f.curve((lg(WS), lg(SL)), color="series1")
    f.curve((lg(WS), lg(FA)), color="series2", dash="dashed")
    c.label(f(lg(1500), lg(k.two_rates(1500, k.TH0)[0])), "slow", pos="above right", color="series1", gap=2,
            math=False)
    c.label(f(lg(1200), lg(k.two_rates(1200, k.TH0)[1])), "fast", pos="above left", color="series2", gap=3,
            math=False)
    c.point(f(lg(k.WMIN), lg(RMIN)), r=1.8)
    c.label(f(lg(k.WMIN), lg(RMIN)), r"\omega_\mathrm{min}", pos="right", gap=4)
    for r in (k.SLOW, k.FAST):
        c.point(f(lg(k.W100), lg(r)), r=1.8)
    c.path([f(lg(k.W100), lg(0.3)), f(lg(k.W100), lg(k.FAST))], color="muted", width=style.CONSTR, dash="dotted")
