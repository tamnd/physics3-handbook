"""A1, Chapter 10, fig:mwy-exr-sgr-motion (exr:mwy-sgr-motion). Simulated positions of Sgr A* against a far quasar,
in galactic longitude and latitude, over 18 years.

Simulated, not measured: the positions follow the motions that Reid and Brunthaler measured with the VLBA, -6.411
mas/yr in longitude and -0.219 mas/yr in latitude (reid2020), at 15 epochs from 2002 to 2020, with errors of 0.25 mas
in longitude and 0.40 mas in latitude (random, seed 7). The zero of each axis is the place in 2011. The straight lines
of the true motions are not drawn: the problem asks for them. A fit of a line by least squares to the simulated points
gives a slope within 0.05 mas/yr of the true slope in longitude.
"""

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

MU_L, MU_B = -6.411, -0.219        # mas/yr (reid2020)
RNG = np.random.default_rng(7)
YEARS = np.linspace(2002.0, 2020.0, 15)
SL, SB = 0.25, 0.40
DL = MU_L * (YEARS - 2011) + RNG.normal(0.0, SL, YEARS.size)
DB = MU_B * (YEARS - 2011) + RNG.normal(0.0, SB, YEARS.size)
FIT_L = np.polyfit(YEARS - 2011, DL, 1)[0]
FIT_B = np.polyfit(YEARS - 2011, DB, 1)[0]
assert abs(FIT_L - MU_L) < 0.05 and abs(FIT_B - MU_B) < 0.1, (FIT_L, FIT_B)
assert DL.max() < 62 and DL.min() > -62 and np.abs(DB).max() < 3.0

ALT = ("Two graphs of simulated positions of Sgr A* against the year, from 2000 to 2022, with 15 points in "
       "each. Top: the shift in galactic longitude, in thousandths of an arcsecond, from minus 60 to 60. The points "
       "fall along a straight line from about plus 58 in 2002 to about minus 58 in 2020. Bottom: the shift in "
       "galactic latitude, from minus 3 to 3, on a scale twenty times finer. The points have error bars of 0.4 and "
       "scatter about a line that falls slowly, by about 4 over the 18 years.")


@figure("a1-10-exr-sgr-motion", size=(WIDE, 2.9), aspect="auto", alt=ALT)
def exr_sgr_motion(c):
    fl = ph.Frame(c, (2000, 2022), (-60, 60), box=(0.0, 1.35, 3.6, 2.55))
    fl.axes("", r"\Delta l", "", r"\mathrm{mas}", xticks=[2000, 2005, 2010, 2015, 2020],
            xticklabels=["", "", "", "", ""], yticks=[-60, -40, -20, 0, 20, 40, 60], grid=True, over=(0.12, 0.1))
    fb = ph.Frame(c, (2000, 2022), (-3, 3), box=(0.0, 0.0, 3.6, 1.0))
    fb.axes("t", r"\Delta b", r"\mathrm{yr}", r"\mathrm{mas}", xticks=[2000, 2005, 2010, 2015, 2020],
            yticks=[-3, -2, -1, 0, 1, 2, 3], grid=True, over=(0.12, 0.1))
    for f, ys, s in ((fl, DL, SL), (fb, DB, SB)):
        for t, y in zip(YEARS, ys):
            c.segment(f(t, y - s), f(t, y + s), color="ink", width=style.CONSTR)
            c.point(f(t, y), color="ink", r=1.1)
    c.text(fl(2021.5, 52), "simulated", pos="left", gap=0, size="small", color="muted")
