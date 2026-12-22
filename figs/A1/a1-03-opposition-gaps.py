"""A1, Chapter 3, fig:kep-opposition-gaps. The time from one opposition to the next for Mars, Jupiter and Saturn,
for the oppositions from 2010 to 2035, against the date of the second opposition. Each gap is a synodic period; the
gaps of Mars spread from 764 to 810 days because its orbit is far from a circle, and their mean is 780.0 days.

The dates of the oppositions are from data/A1/horizons-sky (events-2010-2035.csv): the days when the difference of
the ecliptic longitudes of the planet and the Sun, seen from the Earth, passes 180 degrees (JPL Horizons, DE441).
"""

import numpy as np

import _a1_03 as p3
from phb.figlib import FULL, figure
from phb.figlib import physics as ph


def gaps(body):
    t = np.array([e["jd_ut"] for e in p3.events(body, "opposition")])
    return t[1:], np.diff(t)


def year(t):
    return 2000.0 + (t - 2451544.5) / 365.25


MARS, JUP, SAT = gaps("Mars"), gaps("Jupiter"), gaps("Saturn")
# the numbers of the text
assert len(MARS[1]) == 12 and abs(MARS[1].mean() - 780.0) < 0.05
assert abs(MARS[1].min() - 764.0) < 0.05 and abs(MARS[1].max() - 809.8) < 0.05
assert abs(JUP[1].mean() - 399.08) < 0.01 and 395.3 < JUP[1].min() and JUP[1].max() < 402.9
assert abs(SAT[1].mean() - 378.0) < 0.05 and 377.0 < SAT[1].min() and SAT[1].max() < 379.3
# the means agree with the synodic periods from the sidereal periods to about 0.2 day
assert abs(MARS[1].mean() - p3.synodic(p3.P["Mars"])) < 0.2
assert abs(JUP[1].mean() - p3.synodic(p3.P["Jupiter"])) < 0.3
assert abs(SAT[1].mean() - p3.synodic(p3.P["Saturn"])) < 0.2

ALT = ("Two graphs of the time between two oppositions, in days, against the year of the second opposition, from "
       "2010 to 2036. In the first graph, for Mars, twelve points lie between 764 and 810 days: they rise from 764 "
       "in 2012 to 810 in 2020, fall to 765 in 2027 and 2029 and rise again to 810 in 2035, about a dashed line "
       "at the mean, 780.0 days. In "
       "the second graph, Jupiter's points lie between 395 and 403 days about their mean, 399.1 days, and Saturn's "
       "points lie between 377 and 379 days about their mean, 378.0 days.")


@figure("a1-03-opposition-gaps", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def opposition_gaps(a, b):
    xt = [2010, 2020, 2030]
    f = ph.Frame(a, (2010, 2037), (742, 820), box=(0, 0, 2.2, 1.7))
    f.axes("", r"\Delta t", "", "d", xticks=xt, yticks=[760, 780, 800, 820])
    a.path([f(2010, 780.0), f(2037, 780.0)], color="accent", width=0.6, dash="dashed")
    a.text(f(2023.5, 751.0), "mean 780.0 d", pos="center", color="accent")
    for t, g in zip(*MARS):
        f.point(year(t), g, r=2.0)
    a.caption = "Mars"
    g = ph.Frame(b, (2010, 2037), (374, 406), box=(0, 0, 2.2, 1.7))
    g.axes("", r"\Delta t", "", "d", xticks=xt, yticks=[375, 385, 395, 405])
    for (ts, gs), mean, words, hollow, y in ((JUP, JUP[1].mean(), "Jupiter, mean 399.1 d", False, 391.0),
                                             (SAT, SAT[1].mean(), "Saturn, mean 378.0 d", True, 382.5)):
        b.path([g(2010, mean), g(2037, mean)], color="accent", width=0.6, dash="dashed")
        b.text(g(2023.5, y), words, pos="center", color="accent")
        for t, d in zip(ts, gs):
            g.point(year(t), d, r=1.8, hollow=hollow)
    b.caption = "Jupiter and Saturn"
