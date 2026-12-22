"""F1, Chapter 6, fig:smy-walk-run. The speed at which people change from a walk to a run, against the acceleration
of gravity. The dots are the means of nine subjects in the simulated gravity of Kram, Domingo and Ferris (1997),
Table 1; the hollow dot with its bar (one standard deviation) is the mean of eight subjects in lunar gravity in the
flights of De Witt and colleagues (2014). The curves are v = sqrt(Fr g L) for Fr = 0.5 and Fr = 1, with the mean
leg length L = 0.89 m of Kram's subjects.
"""

from phb.figlib import FULL, figure

from _f1_01 import Frame
from _f1_06 import DEWITT_SD, DEWITT_V, G_KRAM, G_MOON, KRAM, LEG_KRAM, walk_run

XR, YR = (0.0, 10.0), (0.0, 3.2)
GS = [0.1 * k for k in range(101)]

ALT = ("A graph of the speed v of the change from a walk to a run, in metres per second, from 0 to 3.2 up, against "
       "the acceleration of gravity g, in metres per second squared, from 0 to 10 across. A curve in the accent "
       "rises from the origin like a square root to about 2.1 at the right, marked Fr = 0.5. A dashed curve above "
       "it reaches about 3 at the right, marked Fr = 1. Seven black dots lie close to the accent curve from g = 4 "
       "to g = 10 and rise above it at g = 2 and g = 1, where they are near the dashed curve. A hollow dot with a "
       "vertical bar at g = 1.6 is near 1.4, above the dashed curve, marked Moon.")


@figure("f1-06-walk-run", size=(FULL, 2.7), alt=ALT)
def walk_run_fig(c):
    f = Frame(c, XR, YR, (0, 0, 4.2, 2.2))
    f.axes(xlabel=r"$g$ (m/s$^{2}$)", ylabel=r"$v$ (m/s)", xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 1, 2, 3],
           xticklabels=["0", "2", "4", "6", "8", "10"], yticklabels=["0", "1", "2", "3"])
    c.path([f(g, walk_run(LEG_KRAM, g)) for g in GS], color="accent", width=1.2)
    c.path([f(g, walk_run(LEG_KRAM, g, 1.0)) for g in GS], color="ink", width=0.9, dash="dashed")
    c.text(f(10, walk_run(LEG_KRAM, 10)), r"$\mathrm{Fr} = 0.5$", pos="right", gap=4, color="accent")
    c.text(f(10, walk_run(LEG_KRAM, 10, 1.0)), r"$\mathrm{Fr} = 1$", pos="right", gap=4)
    for frac, v, _ in KRAM:
        f.mark(frac * G_KRAM, v, color="ink", r=2.2)
    c.path([f(G_MOON, DEWITT_V - DEWITT_SD), f(G_MOON, DEWITT_V + DEWITT_SD)], color="ink", width=0.7)
    f.mark(G_MOON, DEWITT_V, color="ink", r=2.4, hollow=True)
    c.text(f(G_MOON, DEWITT_V + DEWITT_SD), "Moon", pos="above", gap=3)
