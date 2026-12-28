"""M3, Chapter 3, fig:act-exr-free-end. True throws z = v_0 t - g t^2/2 that leave the hand at t = 0, followed up to
T = 0.80 s, for v_0 = 4.0, 5.5, 9.5 and 10.0 m/s (grey), and the throw with v_0 = g T = 7.85 m/s (ink), which reaches
its top, 3.14 m, at T: with the end height free, its action is stationary (exr:act-free-end)."""

import _m3_03 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TT = 0.80
V_TRUE = k.G * TT
assert abs(V_TRUE - 7.85) < 0.01 and abs(0.5 * k.G * TT ** 2 - 3.14) < 0.01
ALT = ("A graph of the height in metres, from 0 to 5, against the time from 0 to T. Five arcs leave the origin with "
       "different slopes and are followed up to T, marked by a dashed line. Four grey arcs end at T on the way up or "
       "on the way down. One black arc ends at T at its top, a little over 3 metres high.")


@figure("m3-03-exr-free-end", size=(0.6 * FULL, 2.2), alt=ALT)
def free_end(c):
    f = ph.Frame(c, (0, TT), (0, 5), box=(0, 0, 3.0, 2.0))
    f.axes("t", "z", xunit="s", yunit="m", xticks=[0, 0.2, 0.4, 0.6, TT], xticklabels=["0", "0.2", "0.4", "0.6", "T"],
           yticks=[0, 1, 2, 3, 4, 5])
    c.segment(f(TT, 0), f(TT, 5), color="muted", width=style.CONSTR, dash="dashed")
    for v in (4.0, 5.5, 9.5, 10.0):
        f.curve(lambda t, v=v: v * t - 0.5 * k.G * t * t, 0, TT, color="muted", width=style.CTRL)
    f.curve(lambda t: V_TRUE * t - 0.5 * k.G * t * t, 0, TT, color="ink", width=style.VECTOR)
    f.point(TT, 0.5 * k.G * TT ** 2, color="ink", r=2.0)
