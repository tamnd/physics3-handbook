"""F1, Chapter 1, fig:fer-tuners-bls. The estimate of the piano tuners, one for each 60 000 people, against the count of
musical instrument repairers and tuners of OEWS May 2025 for the 11 largest metro areas and the nation.

The data come from data/F1/bls-oews-tuners. The bars are one relative standard error of the count. The line is
agreement, and the band is the factor of uncertainty F_N of the estimate around it.
"""

import math

from phb.figlib import WIDE, figure

from _f1_01 import F_N, PER_TUNER, Frame, log_ticks, tuners

ROWS = tuners()
NATION = [r for r in ROWS if r[0] == "United States"][0]
METROS = [r for r in ROWS if r[0] != "United States"]
RATIO = {r[0]: r[1] / PER_TUNER / r[2] for r in ROWS}
_logs = [math.log(RATIO[r[0]]) for r in METROS]
_m = sum(_logs) / len(_logs)
SPREAD = math.sqrt(sum((v - _m) ** 2 for v in _logs) / (len(_logs) - 1))
assert len(METROS) == 11 and round(NATION[1] / PER_TUNER, -1) == 5670 and round(RATIO["United States"], 2) == 1.05
assert round(RATIO["Washington"], 2) == 0.67 and round(RATIO["Riverside"], 2) == 1.98 and round(SPREAD, 2) == 0.29
assert all(1 / F_N < RATIO[r[0]] < F_N for r in ROWS)

LO, HI = 20, 1e4
NAMED = {"New York": "right", "Chicago": "below right", "Washington": "left", "Riverside": "right",
         "United States": "left"}

ALT = ("A graph on log axes. Across is the estimate of the number of tuners, from 20 to 10 000; up is the count of "
       "repairers and tuners of May 2025, over the same range. A solid line marks agreement, and a shaded band "
       "around it marks a factor of 2.64 each way. Eleven dots for metro areas lie between about 40 and 330 on both "
       "axes, each with a vertical bar of one standard error; the dots for New York, Chicago, Washington and "
       "Riverside are named. A square for the nation lies near 5700 across and 5380 up. All points are inside the "
       "band.")


@figure("f1-01-tuners-bls", size=(WIDE, 3.5), alt=ALT)
def tuners_bls(c):
    f = Frame(c, (LO, HI), (LO, HI), (0, 0, 2.95, 2.95), logx=True, logy=True)
    t, lab = log_ticks(2, 4)
    lab[-1] = "10^{4}"
    f.axes(xlabel="estimate", ylabel="count of May 2025", xticks=t, yticks=t, xticklabels=lab, yticklabels=lab)
    band = [f(LO, LO / F_N), f(HI, HI / F_N), f(HI, HI), f(HI / F_N, HI), f(LO, LO * F_N)]
    c.region(band, color="accent", k=0.88)
    c.path([f(LO, LO), f(HI, HI)], color="accent", width=0.9)
    for name, pop, emp, rse in ROWS:
        x = pop / PER_TUNER
        c.path([f(x, emp * (1 - rse / 100)), f(x, emp * (1 + rse / 100))], color="ink", width=0.6)
        if name == "United States":
            s = 0.035
            p = f(x, emp)
            c.polygon([(p[0] - s, p[1] - s), (p[0] + s, p[1] - s), (p[0] + s, p[1] + s), (p[0] - s, p[1] + s)],
                      fill="ink", color="ink", width=0.4)
        else:
            f.mark(x, emp, color="ink", r=1.8)
        if name in NAMED:
            c.text(f(x, emp), "nation" if name == "United States" else name, pos=NAMED[name], gap=4)
