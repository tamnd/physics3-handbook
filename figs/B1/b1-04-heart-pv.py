"""B1, Chapter 4, fig:bdy-heart-pv, Section 5 (heart and breath). A model pressure-volume loop of the left heart for
one beat. Filling from 50 to 120 mL with the pressure rising from 5 to 10 mmHg; squeezing at 120 mL to 80 mmHg;
ejection of 70 mL (the stroke volume of eq:bdy-cardiac-output) with p = 80 + a sin(pi s) + 15 s mmHg, s from 0 to 1,
a chosen so that the peak is 120 mmHg (the 120/80 of Betts et al. 2022); relaxing at 50 mL. The area inside the
loop, computed here by the shoelace formula, is the work of one beat, 0.95 J. All values are model values;
interactive=bdy-heart lets the reader change the pressures and the volumes."""

import math

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph

MMHG = 133.322387415
ESV, EDV = 50.0, 120.0


def eject(s, a):
    return 80 + a * math.sin(math.pi * s) + 15 * s


lo, hi = 10.0, 60.0
for _ in range(60):
    mid = (lo + hi) / 2
    if max(eject(s, mid) for s in np.linspace(0, 1, 2001)) > 120:
        hi = mid
    else:
        lo = mid
AMP = (lo + hi) / 2
FILL = [(v, 5 + 5 * ((v - ESV) / (EDV - ESV)) ** 2) for v in np.linspace(ESV, EDV, 141)]
EJECT = [(EDV - (EDV - ESV) * s, eject(s, AMP)) for s in np.linspace(0, 1, 141)]
LOOP = FILL + EJECT
AREA = abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(LOOP, LOOP[1:] + LOOP[:1]))) / 2
WORK = AREA * 1e-6 * MMHG
assert round(WORK, 2) == 0.95 and round(EJECT[-1][1]) == 95

ALT = ("A graph of the pressure in the left heart in millimetres of mercury, from 0 to 140, against its volume in "
       "millilitres, from 40 to 130. A closed loop runs anticlockwise: along the bottom from 50 to 120 millilitres "
       "at 5 to 10 millimetres of mercury, labelled filling; straight up at 120 millilitres to 80, labelled "
       "squeeze; along a hump over the top from 120 back to 50 millilitres, peaking at 120 millimetres of mercury, "
       "labelled ejection; and straight down at 50 millilitres, labelled relax. The inside is shaded and labelled "
       "W = 0.95 J.")


@figure("b1-04-heart-pv", size=(4.2, 2.6), aspect="auto", alt=ALT)
def heart_pv(c):
    ph.plot_frame(c, 40, 132, 0, 140, x="V", xunit="mL", y="p", yunit="mmHg",
                  xticks=[50, 70, 90, 110, 130], yticks=[0, 40, 80, 120])
    c.region(LOOP, color="accent", k=0.85)
    c.path(FILL, color="accent", width=1.2, arrow="->")
    c.path([FILL[-1], EJECT[0]], color="accent", width=1.2, arrow="->")
    c.path(EJECT, color="accent", width=1.2, arrow="->")
    c.path([EJECT[-1], FILL[0]], color="accent", width=1.2, arrow="->")
    c.text((85, 8), "filling", pos="above")
    c.text((EDV, 45), "squeeze", pos="right")
    c.text((85, 120), "ejection", pos="above")
    c.text((ESV, 50), "relax", pos="left")
    c.label((85, 60), r"W = 0.95\ \mathrm{J}", pos="center")
