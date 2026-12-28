"""M3, Chapter 5, fig:orb-fall. A body let go at rest 1 au from the Sun falls straight in: its distance against the
time, from the quadrature of @ex:orb-fall. It reaches 0.5 au after 52.8 days and the centre after 64.6 days."""

import numpy as np

import _m3_05 as k
from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

XS = np.linspace(0.0, 1.0, 401)
TS = np.array([k.fall_time(x) for x in XS]) / k.DAY
T_HALF, T_FALL = k.T_HALF / k.DAY, k.T_FALL / k.DAY
ALT = ("A graph of the distance from the Sun, from 1 astronomical unit down to 0, against the time from 0 to 70 days. "
       "The curve starts level at 1, bends down slowly, and falls steeply at the end, reaching 0 at 64.6 days. A "
       "dot marks half the distance at 52.8 days.")


@figure("m3-05-fall", size=(3.4, 2.2), aspect="auto", alt=ALT)
def fall(a):
    f = ph.Frame(a, (0, 70), (0, 1.1), box=(0, 0, 3.0, 2.0))
    f.axes("t", "r", xunit="d", yunit="au", xticks=[0, 20, 40, 60], yticks=[0, 0.5, 1.0])
    f.curve((TS, XS), color="series1", width=style.CURVE)
    f.point(T_HALF, 0.5, color="ink")
    f.point(T_FALL, 0.0, color="ink")
    a.path([f(0, 0.5), f(T_HALF, 0.5)], color="muted", width=style.CONSTR, dash="dashed")
    a.label(f(T_HALF, 0.5), r"52.8\,\mathrm{d}", pos="above right", color="ink", gap=2)
    a.label(f(T_FALL, 0.0), r"64.6\,\mathrm{d}", pos="above right", color="ink", gap=2)
