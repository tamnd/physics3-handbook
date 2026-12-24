"""F5, Chapter 1, fig:gop-opening. The expected height of the closest approach of the Mars Climate Orbiter.

The values are those of the report of the board of inquiry (mcomib1999): the last correction of the path (TCM-4),
computed on 8 September 1999 for a first periapsis of 226 km; estimates of 150 to 170 km in the week between that
correction and the arrival on 23 September; about 110 km one hour before the arrival; 80 km, the lowest height the
craft could survive; and 57 km, the height found after the loss. The date axis runs in days of September 1999.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

PLANNED = (8.0, 226.0)            # 8 September, the height for which TCM-4 was computed, km
WEEK = (16.0, 22.0, 150.0, 170.0)  # the days and the range of the estimates of the last week, km
HOUR = (23.0 - 1.0 / 24, 110.0)    # one hour before the arrival
AFTER = (23.0, 57.0)               # the height found after the loss
SURVIVE = 80.0                     # km, the lowest survivable height

ALT = ("A graph of height in kilometres, from 0 to 250, against the date in September 1999, from the 6th to the "
       "25th. A dot at the 8th stands at 226 km, labelled planned. A shaded band from the 16th to the 22nd covers "
       "150 to 170 km, labelled estimates of the last week. A dot on the 23rd stands at 110 km, labelled one hour "
       "before arrival. A dashed horizontal line at 80 km is labelled lowest survivable height. A hollow dot on the "
       "23rd at 57 km is labelled found after the loss.")


@figure("f5-01-opening", size=(FULL, 2.5), aspect="auto", alt=ALT)
def opening(c):
    f = ph.Frame(c, (6, 25), (0, 250), box=(0, 0, 5.2, 2.0))
    f.axes("\\text{date in September 1999}", "\\text{height}", "", "km", xticks=[8, 12, 16, 20, 23],
           yticks=[0, 50, 100, 150, 200, 250], grid=False)
    c.segment(f(6, SURVIVE), f(25, SURVIVE), color="ink", width=style.CONSTR, dash="dashed")
    c.text(f(6.4, SURVIVE), "lowest survivable height", pos="above right")
    x0, x1, lo, hi = WEEK
    c.region([f(x0, lo), f(x1, lo), f(x1, hi), f(x0, hi)], color="accent", k=0.8)
    c.text(f((x0 + x1) / 2, hi), "estimates of the last week", pos="above")
    f.point(*PLANNED, r=2.0)
    c.text(f(*PLANNED), "planned, 226 km", pos="right")
    f.point(*HOUR, r=2.0)
    c.text(f(*HOUR), "one hour before arrival", pos="left")
    f.point(*AFTER, r=2.2, hollow=True, color="accent")
    c.text(f(*AFTER), "found after the loss", pos="left")
