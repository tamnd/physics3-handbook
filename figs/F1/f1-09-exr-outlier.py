"""F1, Chapter 9, fig:pwl-exr-outlier. The simulated readings of fig:pwl-crumpled (_f1_09.LAB) with one reading changed
for the exercise: the third ball of half a sheet has 35.1 mm in place of 45.1 mm, as if the reader had slipped by
10 mm on the scale. On log axes, the diameter against the mass, with no line. The readings are simulated.
"""

from phb.figlib import WIDE, figure

from _f1_01 import Frame
from _f1_09 import LAB

XR, YR = (0.2, 8.0), (15.0, 80.0)
MT = [0.2, 0.5, 1, 2, 5]
DT = [20, 30, 50, 80]
READ = [(m, 35.1 if i == 11 else d) for i, (m, d) in enumerate(LAB)]

ALT = ("A graph on log axes of the diameter d of a paper ball in millimetres, from 15 to 80 up, against its mass m in "
       "grams, from 0.2 to 8 across, marked simulated readings. Five groups of three dots, at 0.31, 0.62, 1.25, 2.5 "
       "and 5.0 g, rise from about 20 mm to about 60 mm. In the group at 2.5 g two dots lie near 45 mm and one lies "
       "lower, at about 35 mm, near the dots of the group at 1.25 g.")


@figure("f1-09-exr-outlier", size=(WIDE, 2.7), alt=ALT)
def exr_outlier(c):
    f = Frame(c, XR, YR, (0, 0, 3.5, 2.3), logx=True, logy=True)
    f.axes(xlabel=r"$m$ (g)", ylabel=r"$d$ (mm)", xticks=MT, yticks=DT, xticklabels=["0.2", "0.5", "1", "2", "5"],
           yticklabels=[str(d) for d in DT])
    for m, d in READ:
        f.mark(m, d, r=1.8)
    c.text(f(0.2, 80), "simulated readings", pos="below right", gap=6, color="mutedtext")
