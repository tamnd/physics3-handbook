"""M1, Chapter 1, fig:fall-g-per-height. The value g = 2H/t^2 from each height of Harnsoongnoen et al. 2024.

The uncertainty is from eq:uncertainty-of-g with dH = 1 mm and dt = SD/sqrt(3). The line is the normal gravity of
GRS80 (Moritz 2000) at the latitude 16.2 degrees and the height 176 m of the laboratory: 9.784 m/s^2.
"""

import math

from _m1_01 import FALL_H, FALL_T, Frame, fall_stats

from phb.figlib import WIDE, figure, style


def grs80(lat_deg, h):
    s2 = math.sin(math.radians(lat_deg)) ** 2
    g0 = 9.7803267715 * (1 + 0.0052790414 * s2 + 0.0000232718 * s2 * s2)
    return g0 - 3.086e-6 * h


G_LOCAL = grs80(16.2, 176)
assert abs(G_LOCAL - 9.784) < 0.0006

ALT = ("Five points with error bars: the value of g from each height, from 0.6 to 1.4 metres. The points are at "
       "11.0, 10.4, 10.0, 10.3 and 10.3 metres per second squared; the first three have large bars and the last two "
       "small ones. A horizontal line at 9.784 lies below all five points.")


@figure("m1-01-fall-g-per-height", size=(WIDE, 2.5), alt=ALT)
def gper(c):
    f = Frame(c, (0.4, 1.6), (9.5, 11.6), (0, 0, 8.0, 4.4))
    f.axes(xlabel="H\\,(\\mathrm{m})", ylabel="g\\,(\\mathrm{m/s^2})", xticks=[0.6, 0.8, 1.0, 1.2, 1.4],
           yticks=[10.0, 10.5, 11.0, 11.5], xat=9.5, yat=0.4,
           xticklabels=["0.6", "0.8", "1", "1.2", "1.4"], yticklabels=["10", "10.5", "11", "11.5"])
    st, _, _ = fall_stats()
    c.path([f(0.4, G_LOCAL), f(1.6, G_LOCAL)], color="series2", width=style.CTRL)
    c.label(f(1.6, G_LOCAL), "9.784", pos="right", size="footnotesize", color="series2")
    for h, t, s in zip(FALL_H, FALL_T, st):
        g = 2 * h / t ** 2
        dg = g * math.sqrt((0.001 / h) ** 2 + (2 * s / t) ** 2)
        f.errbar(h, g, sy=dg)
        c.point(f(h, g), color="series1", r=1.8)
