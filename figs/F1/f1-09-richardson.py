"""F1, Chapter 9, fig:pwl-richardson. The length L of the walk with dividers along the coast of Great Britain
(data/F1/coastline-gb) against the opening G, for the five openings 10, 20, 40, 80 and 160 km (_f1_09.WALK_L), on log
axes. The line in the accent is the fit by least squares to the logarithms, with the slope 1 - D_f of eq:pwl-richardson.
"""

from phb.figlib import WIDE, figure

from _f1_01 import Frame
from _f1_09 import CL_A, CL_B, RULERS, WALK_L, lg

XR, YR = (7.0, 230.0), (2000.0, 7000.0)

ALT = ("A graph on log axes of the length L of the walk in kilometres, from 2000 to 7000 up, against the opening G "
       "in kilometres, from 7 to 230 across. Five dots at G = 10, 20, 40, 80 and 160 km fall from about 5400 km to "
       "about 2600 km. A straight line in the accent, marked slope minus 0.27, passes close to all five.")


@figure("f1-09-richardson", size=(WIDE, 2.6), alt=ALT)
def richardson(c):
    f = Frame(c, XR, YR, (0, 0, 3.5, 2.2), logx=True, logy=True)
    f.axes(xlabel=r"$G$ (km)", ylabel=r"$L$ (km)", xticks=RULERS, yticks=[2000, 3000, 4000, 5000, 7000],
           xticklabels=[str(g) for g in RULERS], yticklabels=["2000", "3000", "4000", "5000", "7000"])
    c.path([f(8, 10 ** (CL_A + CL_B * lg(8))), f(200, 10 ** (CL_A + CL_B * lg(200)))], color="accent", width=1.0)
    for g in RULERS:
        f.mark(g, WALK_L[g], r=2.0)
    c.text(f(25, 10 ** (CL_A + CL_B * lg(25))), f"slope ${CL_B:.2f}$", pos="above right", gap=6, color="accent")
