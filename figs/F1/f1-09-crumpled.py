"""F1, Chapter 9, fig:pwl-crumpled. Simulated readings of the lab of sec:pwl-crumpled-lab (_f1_09.LAB): three balls
from each of 1/16, 1/8, 1/4, 1/2 and 1 sheet of A4 paper of 80 g/m^2, with diameters made from d = 60 mm (m/m_sheet)^0.4
and a scatter of 5 % in d. On log axes, the diameter against the mass, and the fit by least squares of lg d against
lg m, with the slope 1/D_f. The readings are simulated, as the label says.
"""

from phb.figlib import WIDE, figure

from _f1_01 import Frame
from _f1_09 import LAB, LAB_K, LAB_S, lg

XR, YR = (0.2, 8.0), (15.0, 80.0)
MT = [0.2, 0.5, 1, 2, 5]
DT = [20, 30, 50, 80]

ALT = ("A graph on log axes of the diameter d of a paper ball in millimetres, from 15 to 80 up, against its mass m in "
       "grams, from 0.2 to 8 across, marked simulated readings. Five groups of three dots, at 0.31, 0.62, 1.25, 2.5 "
       "and 5.0 g, rise from about 20 mm to about 60 mm. A straight line in the accent, marked slope 0.41, passes "
       "through the groups; the dots of each group lie within a few millimetres of it.")


@figure("f1-09-crumpled", size=(WIDE, 2.7), alt=ALT)
def crumpled(c):
    f = Frame(c, XR, YR, (0, 0, 3.5, 2.3), logx=True, logy=True)
    f.axes(xlabel=r"$m$ (g)", ylabel=r"$d$ (mm)", xticks=MT, yticks=DT, xticklabels=["0.2", "0.5", "1", "2", "5"],
           yticklabels=[str(d) for d in DT])
    c.path([f(0.25, 10 ** (LAB_K + LAB_S * lg(0.25))), f(7, 10 ** (LAB_K + LAB_S * lg(7)))], color="accent", width=1.0)
    for m, d in LAB:
        f.mark(m, d, r=1.8)
    c.text(f(1.2, 10 ** (LAB_K + LAB_S * lg(1.2))), f"slope ${LAB_S:.2f}$", pos="below right", gap=8,
           color="accent")
    c.text(f(0.2, 80), "simulated readings", pos="below right", gap=6, color="mutedtext")
