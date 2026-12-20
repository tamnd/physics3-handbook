"""M2, Chapter 5, fig:chn-mis-short-waves (mis:chn-short-fast). The dispersion relation of a chain,
omega/omega_0 = 2|sin(ka/2)| (eq:chn-dispersion), drawn past the cut-off, for ka from 0 to 2 pi. The dots are the
waves of ka = 2 pi/3 (length 3a) and ka = 4 pi/3 (length 1.5a), both at omega/omega_0 = 2 sin(pi/3) = 1.732, joined by
a dotted line. The dotted vertical line is ka = pi (length 2a). The dashed line is a smooth string,
omega/omega_0 = ka, cut at the top of the frame."""

import math

from _m2_05 import dispersion
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A graph of omega over omega 0, from 0 to 2.5, against k a, from 0 to 2 pi. The curve rises from the origin to "
       "2 at k a equals pi, marked by a dotted vertical line, and falls back to 0 at 2 pi, the mirror image. Two dots "
       "on the curve at the same height, 1.73, are at 2 pi over 3, marked lambda equals 3 a, and at 4 pi over 3, "
       "marked lambda equals 1.5 a, and a dotted line joins them. A dashed straight line from the origin, the smooth "
       "string, leaves the curve and goes on rising.")

Y = 2 * math.sin(math.pi / 3)


@figure("m2-05-mis-short-waves", size=(FULL * 0.75, 2.4), alt=ALT)
def mis_short_waves(c):
    T = 2 * math.pi
    f = ph.Frame(c, (0, T), (0, 2.5), box=(0, 0, 3.2, 2.1))
    f.axes("ka", r"\omega/\omega_0", xticks=[0, T / 3, T / 2, 2 * T / 3, T], yticks=[0, 1, 2], grid=False,
           xticklabels=["0", r"2\pi/3", r"\pi", r"4\pi/3", r"2\pi"])
    c.path([f(math.pi, 0), f(math.pi, 2.5)], color="muted", width=style.CTRL, dash="dotted")
    f.curve(lambda x: x, 0, 2.5, color="ink", width=style.CTRL, dash="dashed")
    f.curve(dispersion, 0, T, color="accent", n=300)
    c.path([f(T / 3, Y), f(2 * T / 3, Y)], color="muted", width=style.CTRL, dash="dotted")
    f.point(T / 3, Y, r=2.4)
    f.point(2 * T / 3, Y, r=2.4)
    c.label(f(T / 3 + 0.12, Y - 0.05), r"\lambda = 3a", pos="below right")
    c.label(f(2 * T / 3 + 0.1, Y), r"\lambda = 1.5a", pos="right")
    c.label(f(2.25, 2.25), r"\text{string}", pos="right")
