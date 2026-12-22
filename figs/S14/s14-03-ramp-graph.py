"""S14, Chapter 3, fig:acc-ramp-graph. The results of the ramp lab (SIMULATED readings).

RAMP_* in _s14_03b.py: hand times simulated from a true acceleration of 0.40 m/s^2 with a normal scatter of 0.05 s,
three times for each of five distances. Each mean time has the uncertainty 0.05 s, the largest half range of the five
sets. (a) The distance against the mean time: a curve, not a line. (b) The distance against the square of the mean
time, with horizontal error bars 2 t (0.05 s): a straight line. The trend line (least squares, numpy polyfit) has the
slope 0.1998 m/s^2, so a = 0.400 m/s^2. The dashed lines are the steepest (0.2141 m/s^2) and the least steep
(0.1876 m/s^2) lines through all the error bars.
"""

from _s14_03b import RAMP_FIT, RAMP_FLAT, RAMP_MEAN, RAMP_STEEP, RAMP_T2, RAMP_T2_ERR, RAMP_U, RAMP_X

from phb.figlib import figure, style
from phb.figlib import physics as ph

M, B = RAMP_FIT
assert f"{M:.3f} {RAMP_STEEP[0]:.3f} {RAMP_FLAT[0]:.3f}" == "0.200 0.214 0.188"


def line(mb):
    return lambda x: mb[0] * x + mb[1]


ALT = ("Two graphs of the distance Δx in metres, from 0 to 1.6, with five points at 0.30, 0.60, 0.90, 1.20 and "
       "1.50 m, each with a horizontal error bar. (a) Δx against the time t from 0 to 3 s: the points lie on a curve "
       "that bends upward. (b) Δx against t squared from 0 to 8 s squared: the points lie on a straight line from "
       "near the origin, marked 0.200 m/s squared. Two dashed lines cross it, marked 0.214 above and 0.188 below at "
       "the right.")


@figure("s14-03-ramp-graph", size=(5.1, 2.4), panels=2, aspect="auto", share=False, alt=ALT)
def graph(a, b):
    f = ph.Frame(a, (0, 3.1), (0, 1.7))
    f.axes("t", r"\Delta x", "s", "m", xticks=[0, 1, 2, 3], yticks=[0, 0.5, 1.0, 1.5],
           yticklabels=["0", "0.5", "1.0", "1.5"], over=(0.12, 0.08))
    f.curve(lambda t: M * t * t + B, 0, 2.95, color="accent")
    f.errorbars(RAMP_MEAN, RAMP_X, xerr=RAMP_U, r=1.6)

    g = ph.Frame(b, (0, 8.4), (0, 1.7))
    g.axes("t^2", r"\Delta x", "s^2", "m", xticks=[0, 2, 4, 6, 8], yticks=[0, 0.5, 1.0, 1.5],
           yticklabels=["0", "0.5", "1.0", "1.5"], over=(0.3, 0.08))
    g.curve(line(RAMP_FIT), 0, 8.2, color="accent")
    for mb in (RAMP_STEEP, RAMP_FLAT):
        g.curve(line(mb), 0.4, 8.2, color="ink", width=style.CTRL, dash="dashed")
    g.errorbars(RAMP_T2, RAMP_X, xerr=RAMP_T2_ERR, r=1.6)
    b.label(g(3.2, line(RAMP_FIT)(3.2)), r"0.200\,\mathrm{m/s^2}", pos="above left", color="accent", gap=5)
    b.label(g(8.2, line(RAMP_STEEP)(8.2)), r"0.214", pos="left", gap=4)
    b.label(g(8.2, line(RAMP_FLAT)(8.2)), r"0.188", pos="below right", gap=3)
