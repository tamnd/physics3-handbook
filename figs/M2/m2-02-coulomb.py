"""M2, Chapter 2, fig:dmp-coulomb. The block of ex:dmp-coulomb-block under dry friction (_m2_02_friction).

m = 0.50 kg, k = 20 N/m, mu_k = 0.020, released from rest at 10 cm: x_f = mu_k m g/k = 0.4905 cm, omega0 =
sqrt(k/m) = 6.32 rad/s, T = 0.993 s. (a) x against t: each half swing takes 2 x_f = 0.981 cm off the turning point,
so the turning points lie on the lines +-(10 cm - 4 x_f t/T). The tenth turning point, at t = 5T = 4.97 s, is
0.19 cm from equilibrium, inside the dead zone |x| <= x_f (shaded), and the block stays there. (b) The same motion
in the plane of x and v/omega0: half circles about +x_f (below the axis, moving left) and -x_f (above, moving right).
"""

import math

import numpy as np
from _m2_02 import G
from _m2_02_friction import coulomb_motion, coulomb_turns

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

M, K, MU, X0 = 0.50, 20.0, 0.020, 10.0      # kg, N/m, -, cm
XF = MU * M * G / K * 100                   # cm
W0 = math.sqrt(K / M)
T = 2 * math.pi / W0
TURNS = coulomb_turns(X0, XF)
assert round(XF, 2) == 0.49 and round(2 * XF, 2) == 0.98 and round(T, 2) == 0.99
assert len(TURNS) == 11 and round(abs(TURNS[9]), 2) == 1.17 and round(TURNS[10], 2) == 0.19
assert round(5 * T, 1) == 5.0

ALT = ("(a) A graph of position in centimetres, from minus 10 to 10, against time in seconds, from 0 to 6. The curve "
       "starts at 10 centimetres and oscillates with a period of about 1 second. Its turning points, marked by dots, "
       "lie on two dashed straight lines that close in on the time axis. After ten half swings, at about 5 seconds, "
       "the curve stops a little above zero and stays flat, inside a thin shaded band about the axis. (b) The same "
       "motion as a path in the plane of position and velocity over omega 0, both from minus 10 to 10 centimetres. "
       "The path is a spiral made of half circles, each a little smaller than the one before, that ends on the "
       "position axis near the origin.")


@figure("m2-02-coulomb", size=(FULL, 2.6), panels=2, ratios=(1.45, 1.0), share=False, alt=ALT)
def coulomb(a, b):
    f = ph.Frame(a, (0, 6), (-11, 11), box=(0, -1.15, 4.2, 1.15))
    f.axes("t", "x", "s", "cm", xticks=[0, 1, 2, 3, 4, 5, 6], yticks=[-10, -5, 0, 5, 10], xat=0, over=0.15)
    a.region([f(0, -XF), f(6, -XF), f(6, XF), f(0, XF)], "series2", k=0.75)
    t = np.linspace(0, 6, 2400)
    x, _ = coulomb_motion(t, X0, XF, W0)
    t_end = 10 * T / 2
    for s in (1, -1):
        f.curve(lambda u, s=s: s * (X0 - 4 * XF * u / T), 0, t_end, color="muted", width=style.CONSTR, dash="dashed")
    f.curve((t, x), color="series1", width=style.VECTOR)
    for j, xj in enumerate(TURNS):
        f.point(j * T / 2, xj, color="ink", r=1.6)
    a.label(f(t_end, TURNS[-1]), r"\text{stops}", pos="above right", gap=4)
    a.text(f(4.4, -8.0), "dead zone", pos="right", size="small", gap=2)
    a.segment(f(4.75, -6.8), f(4.75, -XF), color="muted", width=style.CONSTR)
    a.caption = "position against time"

    g = ph.Frame(b, (-11, 11), (-11, 11), box=(-1.15, -1.15, 1.15, 1.15))
    g.axes("x", r"v/\omega_0", "cm", "cm", xticks=[-10, -5, 0, 5, 10], yticks=[-10, -5, 5, 10], xat=0, yat=0,
           over=0.12)
    tt = np.linspace(0, t_end, 3000)
    xx, vv = coulomb_motion(tt, X0, XF, W0)
    g.curve((xx, vv / W0 * 1.0), color="series1", width=style.VECTOR)
    b.segment(g(-XF, 0), g(XF, 0), color="series2", width=3.0)
    for xc in (XF, -XF):
        g.point(xc, 0, color="ink", r=1.3)
    g.point(TURNS[-1], 0, color="ink", r=1.8)
    b.label(g(X0, 0), "x_0", pos="above right", gap=3)
    b.caption = "the phase plane"
