"""B2, Chapter 3, fig:ghg-opening, the opening. The Keeling curve: the carbon dioxide in dry air at Mauna Loa, each
month from March 1958 to December 2025 (data/B2/keeling-curve, refs/noaagml2026, refs/keeling1976), in umol/mol. The
thin line is the monthly mean, the thick line the same record with the mean cycle of the seasons taken away (the
deseasonalized column of NOAA). The inset is the mean of monthly minus deseasonalized value for each month over 2015
to 2024: highest in May, lowest in September, a swing of about 6.6 umol/mol from top to bottom."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_03 import MONTHLY, SEASON  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

assert MONTHLY[0][1] == 315.71 and max(m[1] for m in MONTHLY) < 432

ALT = ("A graph of the carbon dioxide in dry air at Mauna Loa in micromoles per mole, from 310 to 440, against the "
       "year from 1958 to 2025. A thin line, labelled monthly mean, swings up and down each year by a few units "
       "while it climbs from about 316 to about 427. A thick line, labelled seasons taken away, runs through the "
       "middle of the swings and curves upward, steeper at the end than at the start. An inset at the upper left "
       "shows the mean cycle of the seasons over 2015 to 2024 against the month: it is highest in May, at about "
       "plus 3, and lowest in September, at about minus 3.5.")


@figure("b2-03-opening", size=(5.3, 3.2), aspect="auto", alt=ALT)
def opening(c):
    ph.plot_frame(c, 1957, 2027, 310, 440, x="t", y=r"x_{\mathrm{CO_2}}\;(\mu\mathrm{mol/mol})", xunit="yr",
                  xticks=[1960, 1970, 1980, 1990, 2000, 2010, 2020], yticks=[320, 340, 360, 380, 400, 420, 440],
                  grid=False)
    c.curve([(m[0], m[1]) for m in MONTHLY], color="series1", width=0.5)
    c.curve([(m[0], m[2]) for m in MONTHLY], color="ink", width=1.4)
    c.text((2003, 352), "monthly mean", pos="right", color="series1")
    c.arrow((2003.0, 353), (1999.0, 363.5), color="series1", width=0.5)
    c.text((1976, 374), "seasons taken away", pos="right")
    c.arrow((1986.0, 371), (1990.0, 355.5), color="ink", width=0.5)
    f = ph.Frame(c, (0.5, 12.5), (-4.5, 4.5), box=(1965, 392, 1989, 428))
    f.axes("", "", xticks=[1, 3, 5, 7, 9, 11], yticks=[-3, 0, 3], yticklabels=["-3", "0", "+3"], grid=False,
           xat=-4.5, over=0.6)
    c.segment(f(0.5, 0), f(12.5, 0), color="muted", width=0.4, dash="dashed")
    c.curve([tuple(f(m + 1, v)) for m, v in enumerate(SEASON)], color="series1", width=1.2)
    for m, v in enumerate(SEASON):
        c.point(tuple(f(m + 1, v)), color="series1", r=1.2)
    c.text(tuple(f(6.5, 4.6)), "mean cycle, 2015 to 2024", pos="above")
    c.text(tuple(f(12.6, -4.5)), "month", pos="right")
