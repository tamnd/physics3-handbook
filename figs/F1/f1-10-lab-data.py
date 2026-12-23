"""F1, Chapter 10, fig:ssm-lab-data. The simulated readings of the lab (_f1_10.LAB) on log axes, with the fit to the
seven early points and the fit to all 12 points (_f1_04.fit), and the last height dotted.
"""

from phb.figlib import WIDE, figure

from _f1_01 import Frame
from _f1_10 import LAB, LAB_K, LAB_KA, LAB_N, LAB_NA

XR, YR = (1, 5000), (0.4, 20)

ALT = ("A graph on log axes of the height h of the front in centimetres, from 0.4 to 20 up, against the time t in "
       "seconds, from 1 to 5000 across, marked simulated. Twelve dots rise from 0.6 cm at 2 s to 12 cm at 3600 s; "
       "the last four bend below a straight line. A solid line in the accent through the first seven dots is marked "
       "slope 0.498. A dashed line through all the dots, less steep, is marked slope 0.41. A dotted level line is at "
       "12 cm.")


@figure("f1-10-lab-data", size=(WIDE, 2.7), alt=ALT)
def lab_data(c):
    f = Frame(c, XR, YR, (0, 0, 3.6, 2.2), logx=True, logy=True)
    f.axes(xlabel=r"$t$ (s)", ylabel=r"$h$ (cm)", xticks=[1, 10, 100, 1000], yticks=[0.5, 1, 2, 5, 10, 20],
           xticklabels=["1", "10", "100", "1000"], yticklabels=["0.5", "1", "2", "5", "10", "20"])
    c.path([f(1.5, 10 ** LAB_K * 1.5 ** LAB_N), f(5000, 10 ** LAB_K * 5000 ** LAB_N)], color="accent", width=1.0)
    c.path([f(1.5, 10 ** LAB_KA * 1.5 ** LAB_NA), f(5000, 10 ** LAB_KA * 5000 ** LAB_NA)], color="ink", width=0.8,
           dash="dashed")
    f.hline(LAB[-1][1], color="muted", width=0.6, dash="dotted")
    for t, h in LAB:
        f.mark(t, h, r=2.0)
    c.text(f(1000, 10 ** LAB_K * 1000 ** LAB_N), f"slope {LAB_N:.3f}", pos="above left", gap=8, color="accent")
    c.text(f(1500, 10 ** LAB_KA * 1500 ** LAB_NA), f"slope {LAB_NA:.2f}", pos="below right", gap=8)
    c.text(f(1, 20), "simulated", pos="below right", gap=6, color="mutedtext")
