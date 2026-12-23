"""S14, Chapter 11, fig:drg-mis-speeds (mis:drg-same-speed). The speed against the time of one case (0.50 g) and of
a stack of four cases (2.00 g), from rest, with one drag factor b = 0.0050 kg/m, computed step by step (fall of
_s14_11b, steps of 0.0005 s). Dashed lines mark the terminal speeds 0.99 m/s and 1.98 m/s. Both start along the
same slope g; the stack of four speeds up for longer and levels off twice as high.
"""

from _s14_11b import MIS_T, MIS_V1, MIS_V4, VT_TRUE

from phb.figlib import figure, style
from phb.figlib import physics as ph

ALT = ("A graph of the speed v in metres per second, from 0 to 2.2, against the time t in seconds, from 0 to 1.0. "
       "Two curves start together at zero and rise along the same steep start. The curve marked one case bends "
       "early and levels off near 1 m/s. The curve marked four cases keeps rising for longer and levels off near "
       "2 m/s. A dashed level line at the top of each curve is marked v t.")


@figure("s14-11-mis-speeds", size=(4.6, 2.3), aspect="auto", alt=ALT)
def mis_speeds(c):
    f = ph.Frame(c, (0, 1.0), (0, 2.2))
    tt = [0, 0.2, 0.4, 0.6, 0.8, 1.0]
    yt = [0, 0.5, 1.0, 1.5, 2.0]
    f.axes("t", "v", "s", "m/s", xticks=tt, yticks=yt, xticklabels=[f"{t:.1f}" if t else "0" for t in tt],
           yticklabels=[f"{y:.1f}" if y else "0" for y in yt], over=(0.1, 0.06))
    for vt in (VT_TRUE[0], VT_TRUE[3]):
        c.path([f(0, vt), f(1.0, vt)], color="muted", width=style.CTRL, dash="dashed")
        c.label(f(1.0, vt), "v_t", pos="above left", gap=3, color="muted")
    f.curve((MIS_T, MIS_V1), color="accent")
    f.curve((MIS_T, MIS_V4), color="ink")
    c.text(f(0.45, VT_TRUE[0]), "one case", pos="below", gap=5, color="accent")
    c.text(f(0.55, 1.88), "four cases", pos="below right", gap=5)
