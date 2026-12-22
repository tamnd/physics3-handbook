"""S14, Chapter 9, fig:wgt-lab-height (lab:wgt-phone-lift, SIMULATED). The height of the phone above its start,
found from each reading of the air pressure (a mean over 1 s, drawn at the middle of its second) by
h = (p_start - p) / (rho g), with rho g = 11.77 Pa/m (LAB_HP of _s14_09b), against the time. The dashed lines mark the
floors, every 3.2 m up to 16.0 m.
"""

from _s14_09b import FLOOR, FLOORS, LAB_END, LAB_HP, LAB_TP

from phb.figlib import figure
from phb.figlib import physics as ph

assert len(LAB_TP) == 20 and -0.2 < LAB_HP.min() and LAB_HP.max() < 16.5

ALT = ("A graph of the height in metres, from 0 to 18, against the time in seconds, from 0 to 20. Six dashed "
       "lines across the graph mark the floors, every 3.2 metres from 0 to 16. Twenty dots, one each second, stay at "
       "0 for the first 4 seconds, rise along a straight line through the floor lines, and level off at 16 after "
       "about 15 seconds.")


@figure("s14-09-lab-height", size=(4.6, 2.5), aspect="auto", alt=ALT)
def lab_height(c):
    f = ph.Frame(c, (0, LAB_END + 0.5), (-1, 18), box=(0.0, 0.0, 3.6, 2.0))
    f.axes("t", "h", "s", "m", xticks=range(0, 21, 2), yticks=[0, 3.2, 6.4, 9.6, 12.8, 16], over=(0.06, 0.08))
    for k in range(FLOORS + 1):
        c.path([f(0, k * FLOOR), f(LAB_END + 0.5, k * FLOOR)], color="muted", dash="dashed")
    for t, h in zip(LAB_TP, LAB_HP):
        c.point(f(t, h), color="accent", r=1.9)
