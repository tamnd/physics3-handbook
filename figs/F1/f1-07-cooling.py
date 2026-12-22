"""F1, Chapter 7, fig:scl-cooling. The part of the change of temperature that the centre of a ball has reached,
1 - centre(kappa t / R^2), against time, for two balls of one material with the radii R = 2.5 cm and 2R, after
their surfaces are put at a new temperature at t = 0 (the series of a sphere with its surface held). kappa is that of
the potato of ex:scl-potato. The dots are at 90 percent of the change, at the times FO_90 R^2 / kappa.
"""

from phb.figlib import FULL, figure

from _f1_01 import Frame
from _f1_07 import FO_90, KAPPA_POTATO, POT_R, centre

XR, YR = (0.0, 120.0), (0.0, 1.0)


def part(t_min, r):
    return 1 - centre(KAPPA_POTATO * t_min * 60 / r**2)


ALT = ("A graph of the part of the change at the centre, from 0 to 1 up, against the time t in minutes, from 0 to "
       "120 across. Two curves start at 0, stay flat for a short time and then rise towards 1. The curve in the "
       "accent, marked R, rises fast and has a dot at 0.9 near 23 minutes. The black curve, marked 2R, rises more "
       "slowly and has a dot at 0.9 near 90 minutes.")


@figure("f1-07-cooling", size=(FULL, 2.6), alt=ALT)
def cooling(c):
    f = Frame(c, XR, YR, (0, 0, 4.2, 2.1))
    f.axes(xlabel=r"$t$ (min)", ylabel="part of the change", xticks=[0, 30, 60, 90, 120],
           yticks=[0, 0.5, 0.9, 1.0], xticklabels=["0", "30", "60", "90", "120"],
           yticklabels=["0", "0.5", "0.9", "1"])
    ts = [0.25 * k for k in range(481)]
    for r, col, name in ((POT_R, "accent", "R"), (2 * POT_R, "ink", "2R")):
        c.path(f.pts(ts, [part(t, r) for t in ts]), color=col, width=1.2 if col == "accent" else 1.0)
        t90 = FO_90 * r**2 / KAPPA_POTATO / 60
        f.mark(t90, 0.9, color=col, r=2.2)
        c.label(f(t90, 0.9), name, pos="below right", gap=6, color=col)
