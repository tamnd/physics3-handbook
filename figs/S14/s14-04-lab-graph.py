"""S14, Chapter 4, fig:ffa-lab-graph. 2h against t^2 for the acoustic lab (SIMULATED readings, _s14_04b.py).

True g = 9.81 m/s^2; each time is sqrt(2h/g) less the delay h/343 of the start sound, plus a normal scatter of 0.003 s
(default_rng(415)), three times for each of five heights. The plotted times are the means with h/343 added back. The
horizontal error bars are 2 t (0.004 s), the vertical ones 0.006 m (smaller than the dots). The solid line is the best
line through the origin (least squares), slope 9.832 m/s^2. The dashed lines are the steepest (9.977 m/s^2) and the
least steep (9.673 m/s^2) lines through the origin and all the error boxes.
"""

from _s14_04b import LAB_EX, LAB_EY, LAB_HI, LAB_K, LAB_LO, LAB_X, LAB_Y

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert f"{LAB_K:.2f} {LAB_HI:.2f} {LAB_LO:.2f}" == "9.83 9.98 9.67"

ALT = ("A graph of 2h in metres, from 0 to 3.3, against t squared in seconds squared, from 0 to 0.34. Five points at "
       "2h = 0.630, 0.904, 1.256, 1.572 and 2.994 m, each with a short horizontal error bar, lie on a straight line "
       "through the origin marked 9.83 m/s squared. Two dashed lines through the origin, marked 9.98 and 9.67, open "
       "a narrow wedge around it.")


@figure("s14-04-lab-graph", size=(5.1, 2.5), aspect="auto", alt=ALT)
def lab_graph(c):
    f = ph.Frame(c, (0, 0.34), (0, 3.3))
    f.axes("t^2", "2h", "s^2", "m", xticks=[0, 0.1, 0.2, 0.3], yticks=[0, 1, 2, 3],
           xticklabels=["0", "0.1", "0.2", "0.3"], over=(0.012, 0.1))
    for k in (LAB_HI, LAB_LO):
        f.curve(lambda x, k=k: k * x, 0, 0.33, color="ink", width=style.CTRL, dash="dashed")
    f.curve(lambda x: LAB_K * x, 0, 0.33, color="accent")
    f.errorbars(LAB_X, LAB_Y, xerr=LAB_EX, yerr=LAB_EY, r=1.8)
    c.label(f(0.2, LAB_K * 0.2), r"9.83\,\mathrm{m/s^2}", pos="below right", color="accent", gap=5)
    c.label(f(0.33, LAB_HI * 0.33), "9.98", pos="left", gap=4)
    c.label(f(0.33, LAB_LO * 0.33), "9.67", pos="below right", gap=3)
