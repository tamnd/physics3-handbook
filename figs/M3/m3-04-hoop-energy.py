"""M3, Chapter 4, fig:noe-hoop-energy. The bead of @ex:noe-hoop-energy: 5.0 g on a hoop of radius 0.12 m turned at
12 rad/s, let go at rest on the hoop at 20 degrees, computed for 1.6 s. (a) Its angle, which swings between 20 and
78.7 degrees about the dashed line of theta_b = 55.4 degrees. (b) The energy function h, level at -6.14 mJ, and the
energy E, between -4.92 mJ and 3.83 mJ."""

import math

import numpy as np

import _m3_04 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TS, TH, THD = k.hoop_path(1.6, 16000)
H = np.array([k.hoop_h(t, w) for t, w in zip(TH, THD)]) * 1e3
E = np.array([k.hoop_energy(t, w) for t, w in zip(TH, THD)]) * 1e3
assert abs(H.mean() + 6.14) < 0.01 and np.ptp(H) < 1e-4
assert abs(E.min() + 4.92) < 0.01 and abs(E.max() - 3.83) < 0.01
assert abs(math.degrees(TH.max()) - 78.7) < 0.05
S = slice(None, None, 20)
ALT = ("Two graphs against the time from 0 to 1.6 seconds. (a) The angle of the bead swings smoothly between 20 and "
       "about 79 degrees, about two full swings, around a dashed line at 55 degrees. (b) The energy function h is a "
       "level line at minus 6.1 millijoules. The energy E swings between minus 4.9 and plus 3.8 millijoules, high "
       "when the angle is large.")


@figure("m3-04-hoop-energy", size=(FULL, 2.4), panels=2, alt=ALT)
def hoop_energy(a, b):
    f = ph.Frame(a, (0, 1.6), (0, 90), box=(0, 0, 3.0, 2.0))
    f.axes("t", r"\theta", xunit="s", yunit="deg", xticks=[0, 0.4, 0.8, 1.2, 1.6], yticks=[0, 30, 60, 90])
    f.curve((np.array([0, 1.6]), np.full(2, math.degrees(k.TH_B))), color="muted", width=style.CTRL, dash="dashed")
    f.curve((TS[S], np.degrees(TH[S])), color="series1", width=style.VECTOR)
    a.label(f(1.6, math.degrees(k.TH_B)), r"\theta_\mathrm{b}", pos="right", gap=3, color="mutedtext")
    a.caption = "the angle"
    g = ph.Frame(b, (0, 1.6), (-8, 6), box=(0, 0, 3.0, 2.0))
    g.axes("t", "", xunit="s", xticks=[0, 0.4, 0.8, 1.2, 1.6], yticks=[-8, -4, 0, 4], xat=-8)
    g.curve((TS[S], E[S]), color="series1", width=style.VECTOR)
    g.curve((TS[S], H[S]), color="series2", width=style.VECTOR, dash="dashed")
    b.label(g(0.39, E.max()), r"E\ (\mathrm{mJ})", pos="above", gap=2, color="series1")
    b.label(g(1.2, H[0]), r"h\ (\mathrm{mJ})", pos="below", gap=3, color="series2")
    b.caption = "energy and energy function"
