"""F5, Chapter 1, fig:gop-fall. The height and the speed of a ball dropped from 20 m with no air.

(a) y(t) = h - g t^2/2 from t = 0 to the landing at T = sqrt(2h/g) = 2.019620 s; (b) the speed g t up to
v = sqrt(2gh) = 19.805706 m/s (_f5_01). The dots mark the two numbers that the first program prints.
"""

from _f5_01 import G, H, T20, V20

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("(a) A graph of height in metres against time in seconds. A curve falls from 20 m at time 0, slowly at first "
       "and then faster, and meets the time axis at 2.020 s, where a dot is labelled T. (b) A graph of speed against "
       "time. A straight line rises from 0 to 19.81 m/s at 2.020 s, where a dot is labelled v.")


@figure("f5-01-fall", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def fall(a, b):
    f = ph.Frame(a, (0, 2.8), (0, 22), box=(0, 0, 2.3, 1.6))
    f.axes("t", "y", "s", "m", xticks=[0, 0.5, 1, 1.5, 2], yticks=[0, 5, 10, 15, 20], grid=False)
    f.curve(lambda t: H - G * t * t / 2, 0, T20, color="accent")
    f.point(0, H, r=1.8)
    f.point(T20, 0, r=2.0)
    a.label(f(T20, 0), "T = 2.020\\ \\mathrm{s}", pos="above right")
    a.caption = "height"

    g = ph.Frame(b, (0, 2.4), (0, 22), box=(0, 0, 2.3, 1.6))
    g.axes("t", "|v|", "s", "m/s", xticks=[0, 0.5, 1, 1.5, 2], yticks=[0, 5, 10, 15, 20], grid=False)
    g.curve(lambda t: G * t, 0, T20, color="accent", width=style.CURVE)
    g.point(T20, V20, r=2.0)
    b.label(g(T20, V20), "v = 19.81\\ \\mathrm{m/s}", pos="above left")
    b.caption = "speed"
