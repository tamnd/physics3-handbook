"""S14, Chapter 4, fig:ffa-max-height. The height of the top of a throw straight up, h = v0^2 / (2 g), against the
launch speed v0 from 0 to 20 m/s, with no air. Twice the speed gives four times the height: 6 m/s gives 1.83 m and
12 m/s gives 7.34 m.
"""

from _s14_04a import G

from phb.figlib import figure
from phb.figlib import physics as ph

V1, V2 = 6.0, 12.0
H1, H2 = V1 ** 2 / (2 * G), V2 ** 2 / (2 * G)
assert (f"{H1:.2f}", f"{H2:.2f}") == ("1.83", "7.34") and abs(H2 / H1 - 4) < 1e-12

ALT = ("A graph of the height h in metres, from 0 to 21, against the launch speed v_0 in metres per second, from 0 "
       "to 20. A curve starts flat at the origin and bends up more and more steeply, to about 20.4 m at 20 m/s. "
       "Dashed lines mark two points on it: 6 m/s with 1.83 m, and 12 m/s with 7.34 m.")


@figure("s14-04-max-height", size=(4.0, 2.1), aspect="auto", alt=ALT)
def max_height(c):
    f = ph.Frame(c, (0, 20), (0, 21), box=(0.0, 0.0, 3.0, 1.7))
    f.axes("v_0", "h", "m/s", "m", xticks=range(0, 21, 4), yticks=[0, 5, 10, 15, 20])
    f.curve(lambda v: v * v / (2 * G), 0, 20, label=r"h = v_0^2/(2g)", at=0.8, pos="left")
    for v, h in ((V1, H1), (V2, H2)):
        c.helper(f(0, h), f(v, h))
        c.helper(f(v, h), f(v, 0))
        f.point(v, h, r=2.2)
        c.label(f(v, h), f"{h:.2f}", pos="above left", size="footnotesize", tick=True, gap=3)
