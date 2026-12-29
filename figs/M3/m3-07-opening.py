"""M3, Chapter 7, fig:rgd-opening. (a) The phone of F4 drawn in space, in units of 10 cm, with its three axes through
the centre: 1 along the long edge, 2 along the short edge, 3 across the screen. (b) The three parts of its angular
velocity in body axes after a toss about axis 2 at 10 rad/s with 0.1 rad/s about axes 1 and 3, from Euler's
equations for a free body solved by RK4 (_m3_07.toss). omega_2 changes sign every 1.61 s (asserted in _m3_07);
omega_1 swings to about +-9.9 rad/s at each flip and omega_3 rises to about 7.9 rad/s."""

import numpy as np

import _m3_07 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

SIZE = 10 * np.array([k.PA, k.PB, k.PC])
W1MAX, W3MAX = float(np.max(np.abs(k.WW[:, 0]))), float(np.max(k.WW[:, 2]))
assert round(W1MAX, 1) == 9.9 and round(W3MAX, 1) == 7.9 and float(np.min(k.WW[:, 2])) > 0
ALT = ("(a) A phone drawn in space with three arrows from its centre: 1 along the long edge, 2 along the short "
       "edge, and 3 out of the screen. (b) A graph of the three parts of the angular velocity, in radians per second, "
       "against time from 0 to 6 seconds. Omega 2 starts at 10 and stays near plus or minus 10 for long stretches, "
       "dropping from one to the other about every 1.6 seconds, as marked by a double arrow. At each drop omega 1 "
       "swings to near plus or minus 10, its sign changing from one drop to the next, and omega 3 rises in a short "
       "bump to near 8; between the drops both stay near zero.")


@figure("m3-07-opening", size=(FULL, 2.4), panels=2, share=False, ratios=(0.85, 1.25), view=(-58, 24), alt=ALT)
def opening(a, b):
    k.solid(a, SIZE)
    h = SIZE / 2
    a.polygon3([(-h[0] + 0.05, -h[1] + 0.05, h[2] + 1e-3), (h[0] - 0.05, -h[1] + 0.05, h[2] + 1e-3),
                (h[0] - 0.05, h[1] - 0.05, h[2] + 1e-3), (-h[0] + 0.05, h[1] - 0.05, h[2] + 1e-3)],
               fill="ink", k=0.95, opacity=1.0, edge=None)
    for e, ln, name, pos in (((1, 0, 0), 1.15, "1", "right"), ((0, 1, 0), 0.75, "2", "above right"),
                             ((0, 0, 1), 0.55, "3", "above")):
        e = np.array(e, float)
        a.segment3((0, 0, 0), ln * e, color="ink", width=style.VECTOR, arrow=True)
        a.label(ln * e, name, pos=pos, color="ink", gap=2)
    a.caption = "the axes of the phone"

    f = ph.Frame(b, (0, 6.2), (-11, 11), box=(0, 0, 3.3, 2.0))
    f.axes("t", r"\omega_i", "s", "rad/s", xticks=[0, 2, 4, 6], yticks=[-10, 0, 10], xat=-11)
    b.path([f(0, 0), f(6.2, 0)], color="light", width=style.GRID)
    for i, col in ((1, "series2"), (0, "series1"), (2, "series3")):
        f.curve((k.TT, k.WW[:, i]), color=col, width=style.CURVE if i == 1 else style.VECTOR)
    b.label(f(0.35, 10), r"\omega_2", pos="above", color="series2", gap=2)
    # the labels go at the first flip, where the other curves are out of the way
    first = k.TT < 0.5 * (k.CROSS[0] + k.CROSS[1])
    j = int(np.argmin(np.where(first, k.WW[:, 0], np.inf)))
    b.label(f(k.TT[j], k.WW[j, 0]), r"\omega_1", pos="left", color="series1", gap=3)
    j = int(np.argmax(np.where(first, k.WW[:, 2], -np.inf)))
    b.label(f(k.TT[j], k.WW[j, 2]), r"\omega_3", pos="right", color="series3", gap=3)
    t0, t1 = k.CROSS[1], k.CROSS[2]
    b.arrow(f(t0, -6.0), f(t1, -6.0), color="ink", width=style.CTRL, both=True)
    b.label(f(0.5 * (t0 + t1), -6.0), rf"{k.FLIP:.2f}\,\mathrm{{s}}", pos="below", gap=2)
    for t in (t0, t1):
        b.path([f(t, 0), f(t, -6.6)], color="muted", width=style.CONSTR, dash="dashed")
    b.caption = "the spin after a toss about axis 2"
