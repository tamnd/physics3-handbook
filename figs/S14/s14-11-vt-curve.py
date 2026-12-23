"""S14, Chapter 11, fig:drg-vt-curve (02-drg-terminal). The velocity-time graph of the shuttlecock of _s14_11a.py
(m = 5.0 g, b = 1.0e-3 kg/m, v_t = 7.00 m/s) from 0 to 2.5 s: the curve from steps of 0.001 s, the dots from steps of
0.1 s (as in the table), the dashed line v = v_t, and the grey line of a fall with no air, v = g t, up to 8 m/s.
"""

from _s14_11a import G, SH_B, SH_M, SH_VT, steps

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("A graph of the speed in metres per second, from 0 to 8, against the time in seconds, from 0 to 2.5. A grey "
       "straight line marked no air rises steeply from zero. A curve starts along it, bends over, and comes closer "
       "and closer to a dashed level line marked v sub t, near 7. Dots one tenth of a second apart lie on the curve "
       "or a little above it.")


@figure("s14-11-vt-curve", size=(4.7, 2.3), aspect="auto", alt=ALT)
def vt_curve(c):
    f = ph.Frame(c, (0, 2.5), (0, 8.5), box=(0, 0, 3.4, 1.8))
    f.axes("t", "v", "s", "m/s", xticks=[0, 0.5, 1.0, 1.5, 2.0, 2.5], yticks=[0, 2, 4, 6, 8], grid=False,
           over=(0.15, 0.12))
    t1 = 8.3 / G
    c.path([f(0, 0), f(t1, G * t1)], color="muted", width=1.0)
    c.text(f(t1, G * t1), "no air", pos="right", gap=4, color="muted")
    c.path([f(0, SH_VT), f(2.5, SH_VT)], color="ink", dash="dashed")
    c.label(f(2.5, SH_VT), "v_t", pos="right", gap=5)
    t, v = steps(SH_M, SH_B, 0.001, 2.5)
    f.curve((t, v), color="accent")
    t, v = steps(SH_M, SH_B, 0.1, 2.5)
    for x, y in zip(t, v):
        f.point(x, y)
