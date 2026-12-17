"""M1, Chapter 6, fig:braking-distance-vs-v. The braking distance d = v0^2 / (2 mu g) for mu = 0.7 (dry) and
mu = 0.4 (wet), without the reaction time. Marked: 25 m/s and 30 m/s on the dry road (45.5 m and 65.5 m)."""

from _m1_06 import G, Frame

from phb.figlib import WIDE, figure


def d(v, mu):
    return v * v / (2 * mu * G)


assert round(d(30, 0.7), 1) == 65.5 and round(d(25, 0.7), 1) == 45.5

ALT = ("A graph of braking distance, 0 to 160 metres, against the starting speed, 0 to 35 metres per second. Two "
       "parabolas rise from the origin: the lower one for a dry road, the steeper one for a wet road. On the dry curve "
       "the points at 25 and 30 metres per second are marked at 45.5 and 65.5 metres.")


@figure("m1-06-braking-distance-vs-v", size=(WIDE, 2.4), alt=ALT)
def braking(c):
    f = Frame(c, (0, 36), (0, 165), (0, 0, 7.0, 4.0))
    f.axes(xlabel=r"v_0\ (\mathrm{m/s})", ylabel=r"d\ (\mathrm{m})", xticks=[0, 10, 20, 30],
           yticks=[0, 40, 80, 120, 160])
    c.curve(f.fn(lambda v: d(v, 0.7), 0, 36), color="series1")
    c.curve(f.fn(lambda v: d(v, 0.4), 0, 35.4), color="series2", dash="dashed")
    c.label(f(35.5, d(35.5, 0.7)), r"\mu = 0.7", pos="right", color="series1")
    c.label(f(33, d(33, 0.4)), r"\mu = 0.4", pos="left", color="series2")
    for v in (25, 30):
        c.point(f(v, d(v, 0.7)), color="series1")
        c.helper(f(v, 0), f(v, d(v, 0.7)))
        c.label(f(v, d(v, 0.7)), f"{d(v, 0.7):.1f}" + r"\ \mathrm{m}", pos="above left", size="footnotesize")
