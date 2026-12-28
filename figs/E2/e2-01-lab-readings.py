"""E2, Chapter 1, fig:ckt-lab-readings. The simulated record of lab:ckt-battery-thevenin.

(a) The terminal voltage of the battery against the current I = V/R, for no load and the loads 1000, 470, 220, 100
and 47 ohm: new (dots), and after ten minutes on 220 ohm (open dots), with the straight line fitted to each set. The
fits give E = 9.399 V, r = 4.01 ohm, then E = 9.281 V, r = 4.31 ohm. (b) The closed box of a friend: the readings
3.821 V on 1.0 kohm and 2.617 V on 470 ohm fix the line V = V_Th - R_Th I with V_Th = 6.454 V and R_Th = 689 ohm.
The line predicts 1.562 V on 220 ohm; the third reading, 1.561 V, lies on it.
"""

from _e2_01 import LAB_BOX, LAB_NEW, LAB_OLD, LOADS

from phb.figlib import FULL, figure
from phb.figlib import physics as ph


def currents(volts):
    """The currents (mA) of the readings: none with no load, V/R with each load."""
    return [0.0] + [1000 * v / r for v, r in zip(volts[1:], LOADS, strict=True)]


I_NEW, I_OLD = currents(LAB_NEW), currents(LAB_OLD)
FIT_NEW, FIT_OLD = ph.linear_fit(I_NEW, LAB_NEW), ph.linear_fit(I_OLD, LAB_OLD)
assert abs(FIT_NEW(0) - 9.399) < 0.001 and abs(-1000 * FIT_NEW.slope - 4.01) < 0.006
assert abs(FIT_OLD(0) - 9.281) < 0.001 and abs(-1000 * FIT_OLD.slope - 4.31) < 0.006

(R1, V1), (R2, V2), (R3, V3) = LAB_BOX
J1, J2, J3 = 1000 * V1 / R1, 1000 * V2 / R2, 1000 * V3 / R3      # mA
R_TH = (V1 - V2) / (J2 - J1)                                     # kohm
V_TH = V1 + R_TH * J1
assert abs(R_TH - 0.689) < 0.0005 and abs(V_TH - 6.454) < 0.0005
assert abs(V_TH * R3 / (1000 * R_TH + R3) - 1.562) < 0.0005

ALT = ("Two graphs of voltage against current, marked simulated. The first is the battery, from 0 to 200 "
       "milliamperes and from 8.4 to 9.5 volts. Six dots, the new battery, fall on a straight line from 9.40 volts "
       "at zero current to 8.66 volts at 184 milliamperes. Six open dots, the battery after ten minutes, fall on a "
       "lower and steeper line from 9.28 volts to 8.50 volts. The second graph is the closed box, from 0 to 10 "
       "milliamperes and from 0 to 7 volts. Two dots, at 3.8 milliamperes and 3.82 volts and at 5.6 milliamperes "
       "and 2.62 volts, fix a line that falls from 6.45 volts at zero current. A third reading, 1.561 volts at 7.1 "
       "milliamperes with 220 ohms, lies on the line.")


@figure("e2-01-lab-readings", size=(FULL, 2.4), panels=2, share=False, ratios=(1.25, 1.0), alt=ALT)
def lab_readings(a, b):
    # (a) the battery, new and after ten minutes
    f = ph.Frame(a, (0, 200), (8.4, 9.5), box=(0, 0, 3.0, 2.0))
    f.axes("I", "V", "mA", "V", xticks=[0, 50, 100, 150, 200], yticks=[8.4, 8.6, 8.8, 9.0, 9.2, 9.4],
           yticklabels=["8.4", "8.6", "8.8", "9.0", "9.2", "9.4"])
    f.fit_line(FIT_NEW, 0, 200, color="accent")
    f.fit_line(FIT_OLD, 0, 200, color="ink")
    for i, v in zip(I_NEW, LAB_NEW, strict=True):
        f.point(i, v, color="accent")
    for i, v in zip(I_OLD, LAB_OLD, strict=True):
        f.point(i, v, hollow=True)
    a.text(f(115, 9.12), "new", pos="above right", size="footnotesize", color="accent")
    a.text(f(125, 8.72), "after ten minutes", pos="below left", size="footnotesize")
    a.text(f(150, 9.42), "simulated", pos="center", size="footnotesize")
    a.caption = "the battery"
    # (b) the box
    g = ph.Frame(b, (0, 10), (0, 7), box=(0, 0, 2.2, 2.0))
    g.axes("I", "V", "mA", "V", xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 2, 4, 6])
    g.curve(lambda i: V_TH - R_TH * i, 0, V_TH / R_TH)
    g.point(J1, V1)
    g.point(J2, V2)
    g.point(J3, V3, hollow=True)
    b.label(g(J1, V1), r"1.0\ \mathrm{k}\Omega", pos="above right", size="footnotesize")
    b.label(g(J2, V2), r"470\ \Omega", pos="above right", size="footnotesize")
    b.label(g(J3, V3), r"220\ \Omega", pos="above right", size="footnotesize")
    b.label(g(0, V_TH), r"6.45\ \mathrm{V}", pos="above right", size="footnotesize")
    b.caption = "the box"
