"""S15, Chapter 3, fig:kpe-ex-launcher (ex:kpe-launcher, sec:kpe-springs). The push of the launcher spring
(k = 400 N/m) on the ball against its compression x, from 0 to 0.060 m: the line F = k x reaches 20 N at the
compression of 0.050 m (a dot, with dashed guides to both axes). The triangle under the line up to 0.050 m is shaded
in the colour of U_s: its area, k x^2 / 2 = 0.50 J, is the elastic energy of the squashed spring (LA_* of
_s15_03b.py).
"""

from _s15_03a import COL_US
from _s15_03b import LA_F, LA_K, LA_US, LA_X

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert f"{LA_F:.0f}" == "20" and f"{LA_US:.2f}" == "0.50"

ALT = ("A graph of the push F of the spring in newtons, from 0 to 25, against the compression x in metres, from 0 to "
       "0.060. A straight line, marked F = k x above it, rises from the origin through a dot at 0.050 metres and 20 newtons, with "
       "dashed lines from the dot to both axes. The triangle under the line from 0 to 0.050 metres is shaded and "
       "marked U_s = 0.50 J. The words k = 400 N/m stand at the top left.")


@figure("s15-03-ex-launcher", size=(4.5, 2.6), alt=ALT)
def ex_launcher(c):
    f = ph.Frame(c, (0, 0.06), (0, 25), box=(0, 0, 6.0, 3.2))
    f.axes("x", "F", "m", "N", xticks=[0, 0.01, 0.02, 0.03, 0.04, 0.05, 0.06], yticks=[0, 5, 10, 15, 20, 25],
           over=(0.3, 0.3))
    c.region([f(0, 0), f(LA_X, 0), f(LA_X, LA_F)], color=COL_US, k=style.REGION_STRONG)
    c.path([f(0, 0), f(0.06, LA_K * 0.06)], color=COL_US, width=style.CURVE)
    for p, q in ((f(LA_X, 0), f(LA_X, LA_F)), (f(0, LA_F), f(LA_X, LA_F))):
        c.path([p, q], color="muted", width=style.CTRL, dash="dashed")
    c.point(f(LA_X, LA_F), r=2.0)
    c.label(f(0.024, 15.5), "F = k x", pos="center", color=COL_US)
    c.label(f(0.034, 4.5), r"U_s = 0.50\,\mathrm{J}", pos="center")
    c.label(f(0.003, 23.5), r"k = 400\,\mathrm{N/m}", pos="right")
