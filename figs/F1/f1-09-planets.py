"""F1, Chapter 9, fig:pwl-planets. The period of the eight planets against the size of their orbit, on log-log axes
(data/F1/nasa-planets). The Earth and Neptune are in the accent, and the slope triangle between them gives the exponent
from two points: the rise over the run, both in powers of ten, is the slope of the thin third side.
"""

from phb.figlib import WIDE, figure

from _f1_01 import Frame, log_ticks
from _f1_04 import PLANET_NAMES, PLANETS
from _f1_09 import DLA, DLT, EARTH, NEPTUNE

XR, YR = (1e7, 1e10), (10.0, 1e5)
DAY = 86400.0


def kd(p):
    return p[0] / 1e3, p[1] / DAY


ALT = ("A graph on log axes of the period T in days, from 10 to 100 000 up, against the size a of the orbit in "
       "kilometres, from 10 million to 10 billion across. Eight dots lie on a straight line from Mercury at the lower "
       "left to Neptune at the upper right. The dots of the Earth and of Neptune are in the accent and are marked. A "
       "right triangle in the accent joins them: its flat side, from the Earth to below Neptune, is marked 1.480, "
       "its upright side, up to Neptune, is marked 2.214, and its third side is a thin line from the Earth to Neptune "
       "through the dots between them.")


@figure("f1-09-planets", size=(WIDE, 2.9), alt=ALT)
def planets(c):
    f = Frame(c, XR, YR, (0, 0, 3.5, 2.5), logx=True, logy=True)
    xt, xl = log_ticks(7, 10)
    yt, yl = log_ticks(1, 5)
    f.axes(xlabel=r"$a$ (km)", ylabel=r"$T$ (days)", xticks=xt, yticks=yt, xticklabels=xl, yticklabels=yl)
    (ae, te), (an, tn) = kd(EARTH), kd(NEPTUNE)
    c.path([f(ae, te), f(an, te), f(an, tn)], color="accent", width=0.8)
    c.path([f(ae, te), f(an, tn)], color="accent", width=0.5)
    for name, p in zip(PLANET_NAMES, PLANETS):
        a, t = kd(p)
        f.mark(a, t, color="accent" if name in ("Earth", "Neptune") else "ink", r=2.1)
    c.text(f(ae, te), "Earth", pos="above left", gap=5)
    c.text(f(an, tn), "Neptune", pos="above left", gap=5)
    c.text(f((ae * an) ** 0.5, te), f"{DLA:.3f}", pos="below", gap=4, color="accent")
    c.text(f(an, (te * tn) ** 0.5), f"{DLT:.3f}", pos="right", gap=4, color="accent")
