"""M2, Chapter 4, fig:cpl-lab-results (sec:cpl-coupled-pendulums). The results of the simulated runs of the lab, not
a measurement: the readings of data/M2/cpl-coupled-pendulums and the analysis of _m2_04_lab. (a) The beat period from
the times of rest against the distance d between the threads, with the model of eq:cpl-lab-modes for L = 0.50 m,
D = 1.20 m, an inextensible cord of S = 1.22 m between the ties, whose sag is h = sqrt(((S - d)/2)^2 - ((D - d)/2)^2),
and g = 9.81 m/s^2. (b) The beat period from the times of rest against 2 pi/(omega2 - omega1) from the pure modes,
with their uncertainties, and the dashed line of equal values."""

from _m2_04_lab import analysis, model
from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("Two graphs of simulated readings, not a measurement. Left: the beat period in seconds, from 0 to 90, against "
       "the distance d in metres, from 0.1 to 0.9. Five dots with small error bars at 0.20, 0.35, 0.50, 0.65 and "
       "0.80 metres, at 20, 26, 34, 48 and 78 seconds, lie on a curve that rises faster and faster to the right. "
       "Right: the beat period from the times of rest against the beat period from the two modes, both from 0 to 90 "
       "seconds. Five dots lie near a dashed line of equal values; their horizontal error bars grow from very small "
       "at 20 seconds to about 6 seconds at 80 seconds.")

ROWS = analysis()
DS = [r["d"] for r in ROWS]
TB = [r["tb"] for r in ROWS]
DTB = [r["dtb"] for r in ROWS]
TM = [r["tm"] for r in ROWS]
DTM = [r["dtm"] for r in ROWS]


@figure("m2-04-lab-results", size=(FULL, 2.8), alt=ALT)
def lab_results(c):
    c.view(0, 10.6, 0, 5.6)
    f = ph.Frame(c, (0.1, 0.9), (0, 90), box=(0.9, 0.5, 4.7, 4.7))
    f.axes("d", r"T_\mathrm{b}", "m", "s", xticks=[0.1, 0.3, 0.5, 0.7, 0.9], yticks=[0, 20, 40, 60, 80])
    f.curve(lambda d: model(d)[3], 0.1, 0.835, color="accent", width=0.9)
    f.errorbars(DS, TB, yerr=DTB)
    c.text((0.3, 5.3), "(a)", pos="right")
    g = ph.Frame(c, (0, 90), (0, 90), box=(6.3, 0.5, 10.0, 4.7))
    g.axes(r"2\pi/(\omega_2 - \omega_1)", r"T_\mathrm{b}", "s", "s", xticks=[0, 20, 40, 60, 80],
           yticks=[0, 20, 40, 60, 80])
    c.path([g(0, 0), g(90, 90)], color="muted", width=0.6, dash="dashed")
    g.errorbars(TM, TB, yerr=DTB, xerr=DTM)
    c.text((5.7, 5.3), "(b)", pos="right")
