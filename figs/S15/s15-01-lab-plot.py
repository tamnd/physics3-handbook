"""S15, Chapter 1, fig:fan-lab-plot (lab:fan-tilt). SIMULATED readings (LAB_* of _s15_01b.py, seed 1505). (a) The
reading along the board against h/L, with error bars of 0.05 m/s^2, the least squares line (slope 9.83 m/s^2,
intercept 0.04 m/s^2). The error bars are smaller than the dots, so the least steep and the steepest lines through
them (slopes 9.62 and 10.10 m/s^2, in the text) are not drawn. (b) The two readings joined by Pythagoras, sqrt(along^2 + across^2), at each height,
with a dashed line at 9.81 m/s^2: all six lie between 9.76 and 9.82 m/s^2.
"""

from _s15_01b import G, LAB_ALONG, LAB_ERR, LAB_FIT, LAB_HIGH, LAB_LOW, LAB_PYTH, LAB_X

from phb.figlib import figure, style
from phb.figlib import physics as ph


assert f"{LAB_FIT.slope:.2f}" == "9.83" and f"{LAB_LOW[0]:.2f}" == "9.62" and f"{LAB_HIGH[0]:.2f}" == "10.10"
assert [f"{p:.2f}" for p in (min(LAB_PYTH), max(LAB_PYTH))] == ["9.76", "9.82"]

ALT = ("Two graphs of simulated readings. (a) The reading along the board in metres per second squared, from 0 to 4.5, "
       "against h over L, from 0 to 0.45. Six dots lie on a straight line through the origin, "
       "from 0 to about 3.9 at h over L of 0.39. A solid line runs through them, marked slope 9.83 m/s squared. "
       "The error bars are smaller than the dots. (b) The two "
       "readings joined by Pythagoras, from 9.6 to 10.0, against h over L. Six dots lie close to a dashed horizontal "
       "line marked 9.81 m/s squared.")


@figure("s15-01-lab-plot", size=(5.1, 1.95), panels=2, aspect="auto", alt=ALT)
def lab_plot(a, b):
    a.caption = "the reading along the board"
    fa = ph.Frame(a, (0, 0.45), (0, 4.5), box=(0, 0, 2.0, 1.4))
    fa.axes("h/L", r"\text{along}", "", "m/s^2", xticks=[0, 0.1, 0.2, 0.3, 0.4], yticks=[0, 1, 2, 3, 4],
            over=(0.12, 0.1))
    fa.fit_line(LAB_FIT, 0, 0.43, color="series1")
    fa.errorbars(LAB_X, LAB_ALONG, yerr=LAB_ERR, color="series1")
    a.label(fa(0.2, LAB_FIT(0.24)), r"\text{slope } 9.83\,\mathrm{m/s^2}", pos="below right", gap=6,
            color="series1")
    b.caption = "both readings joined by Pythagoras"
    fb = ph.Frame(b, (0, 0.45), (9.6, 10.0), box=(0, 0, 2.0, 1.4))
    fb.axes("h/L", r"\sqrt{\text{along}^2 + \text{across}^2}", "", "m/s^2", xticks=[0, 0.1, 0.2, 0.3, 0.4],
            yticks=[9.6, 9.7, 9.8, 9.9, 10.0], over=(0.12, 0.1))
    b.path([fb(0, G), fb(0.45, G)], color="series2", width=style.CTRL, dash="dashed")
    b.label(fb(0.45, G), r"9.81\,\mathrm{m/s^2}", pos="above left", gap=2, color="series2")
    fb.errorbars(LAB_X, LAB_PYTH, color="series1")
