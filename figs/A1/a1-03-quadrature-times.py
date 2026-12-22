"""A1, Chapter 3, fig:kep-quadrature-times. The radius of the orbit of Mars from each cycle, by the method of
quadrature: for each opposition from 2010 to 2035, a = 1/cos(360 degrees x dt / T_syn) (eq:kep-outer-radius), with dt
the time from the opposition to the next eastern quadrature (filled) or from the last western quadrature to the
opposition (hollow), and T_syn = 779.9 days. A single cycle gives anything from 1.36 to 2.13 au, because the orbit of
Mars is far from a circle; the mean of the 24 times, 106.16 days, gives 1.524 au, the mean radius of the orbit.

The data: events-2010-2035.csv of data/A1/horizons-sky (JPL Horizons, DE441).
"""

import numpy as np

import _a1_03 as p3
from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

SYN = p3.synodic(p3.P["Mars"])
OP = [e["jd_ut"] for e in p3.events("Mars", "opposition")]
EQ = [e["jd_ut"] for e in p3.events("Mars", "east quadrature")]
WQ = [e["jd_ut"] for e in p3.events("Mars", "west quadrature")]
DE = [(t, min(q for q in EQ if q > t) - t) for t in OP if any(q > t for q in EQ)]
DW = [(t, t - max(q for q in WQ if q < t)) for t in OP if any(q < t for q in WQ)]
MEAN = np.mean([d for _, d in DE + DW])
RM = p3.r_quadrature(MEAN, SYN)
RS = [p3.r_quadrature(d, SYN) for _, d in DE + DW]
# the numbers of the text
assert len(DE) == 12 and len(DW) == 12 and abs(SYN - 779.93) < 0.01
assert abs(MEAN - 106.16) < 0.01 and abs(RM - 1.524) < 0.001
assert abs(min(RS) - 1.355) < 0.001 and abs(max(RS) - 2.129) < 0.001
assert str(p3.date_of(DE[7][0])) == "2025-01-16" and abs(DE[7][1] - 94.96) < 0.01


def year(t):
    return 2000.0 + (t - 2451544.5) / 365.25


ALT = ("A graph of the radius of the orbit of Mars found from one cycle, in au, against the year of the opposition, "
       "from 2010 to 2035. Each opposition gives two points, one from the time to the next eastern quadrature, "
       "filled, and one from the time since the last western quadrature, hollow. The points scatter from 1.36 to "
       "2.13 au: they are near 1.4 au for oppositions from 2010 to 2014 and from 2022 to 2029, and near 2 au for the "
       "oppositions of 2018 and 2020 and of 2033 and 2035. A dashed line at 1.524 au, the radius from the mean of "
       "all the times, runs through the middle of the points.")


@figure("a1-03-quadrature-times", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def quadrature_times(c):
    f = ph.Frame(c, (2009, 2037), (1.2, 2.3))
    f.axes("", "a", "", r"\mathrm{au}", xticks=[2010, 2015, 2020, 2025, 2030, 2035],
           yticks=[1.4, 1.6, 1.8, 2.0, 2.2])
    c.path([f(2009, RM), f(2037, RM)], color="accent", width=0.6, dash="dashed")
    c.text(f(2009.3, RM), "mean of the times: 1.524 au", pos="above right", gap=2, color="accent")
    for ds, hollow in ((DE, False), (DW, True)):
        for t, d in ds:
            c.point(f(year(t), p3.r_quadrature(d, SYN)), r=1.9, hollow=hollow)
