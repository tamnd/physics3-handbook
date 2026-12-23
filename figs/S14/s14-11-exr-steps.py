"""S14, Chapter 11, fig:drg-exr-steps (exr:drg-steps-ball). The speed of the table-tennis ball of _s14_11c.py (m = 2.7 g,
b = 3.8e-4 kg/m, v_t = 8.35 m/s) falling from rest, from 0 to 1.0 s: the curve from steps of 0.001 s (fall), the dashed
line v = v_t, and the grey line of a fall with no air, v = g t. A grid of 0.1 s by 0.5 m/s for the reader's points. The
points of the four steps of 0.2 s are not drawn: the problem asks the reader to plot them.
"""

from _s14_11c import G, PG_B, PG_M, PG_VT, ST_V0001, fall

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert f"{PG_VT:.2f} {ST_V0001:.2f}" == "8.35 6.14"
T1, V1 = 1.0, 10.0

ALT = ("A graph of the speed in metres per second, from 0 to 10, against the time in seconds, from 0 to 1.0, on a "
       "fine grid. A grey straight line marked no air rises from zero to 9.8 at 1.0 s. A curve starts along it, "
       "bends over, and reaches about 6.1 at 0.8 s and 6.9 at 1.0 s, below a dashed level line marked v sub t, near "
       "8.3.")


@figure("s14-11-exr-steps", size=(4.4, 2.4), aspect="auto", alt=ALT)
def exr_steps(c):
    f = ph.Frame(c, (0, T1), (0, V1), box=(0, 0, 3.4, 2.0))
    for k in range(1, 10):
        c.path([f(k / 10, 0), f(k / 10, V1)], color="light", width=0.4)
    for k in range(1, 20):
        c.path([f(0, k / 2), f(T1, k / 2)], color="light", width=0.4)
    f.axes("t", "v", "s", "m/s", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0], yticks=[0, 2, 4, 6, 8, 10], grid=False,
           xticklabels=["0", "0.2", "0.4", "0.6", "0.8", "1.0"],
           over=(0.15, 0.12))
    c.path([f(0, 0), f(T1, G * T1)], color="muted", width=1.0)
    c.text(f(0.5, G * 0.5), "no air", pos="above left", gap=6, color="muted")
    c.path([f(0, PG_VT), f(T1, PG_VT)], color="ink", dash="dashed")
    c.label(f(T1, PG_VT), "v_t", pos="right", gap=5)
    t, v = fall(PG_M, PG_B, 0.001, T1)
    f.curve((t, v), color="accent")
