"""S14, Chapter 2, fig:vel-lab-graph. The position-time graph of the toy car lab (SIMULATED readings).

LAB_T, LAB_X in _s14_02b.py: simulated from a true velocity of 0.36 m/s and 0.150 m at t = 0, with clicks that
scatter by 0.005 m; error bars of 0.01 m. The trend line has the slope 0.360 m/s. The dashed lines are the steepest
(0.369 m/s) and the least steep (0.353 m/s) lines that pass through all the error bars. (a) The whole run. (b) The
same graph near the end of the run, at a larger scale, where the three lines are apart.
"""

from _s14_02b import LAB_FLAT, LAB_SIGMA, LAB_STEEP, LAB_T, LAB_X

from phb.figlib import figure, style
from phb.figlib import physics as ph

FIT = ph.linear_fit(LAB_T, LAB_X)
assert f"{FIT.slope:.3f}" == "0.360" and f"{FIT.intercept:.3f}" == "0.150"
assert max(abs(FIT(t) - x) for t, x in zip(LAB_T, LAB_X)) < 0.006


def line(mb):
    return lambda t: mb[0] * t + mb[1]


ALT = ("Two graphs of position x in metres against time t in seconds. (a) x from 0 to 1.0 against t from 0 to 2.2: "
       "eleven points with short error bars, one each 0.2 s from 0.15 m to 0.87 m, lie on a straight rising line "
       "marked 0.360 m/s. (b) The part from 1.4 to 2.0 seconds at a larger scale: four points with error bars, the "
       "solid line, and two dashed lines that spread apart to the right, marked 0.369 m/s above and 0.353 m/s below.")


@figure("s14-02-lab-graph", size=(5.1, 2.4), panels=2, aspect="auto", share=False, alt=ALT)
def graph(a, b):
    f = ph.Frame(a, (0, 2.2), (0, 1.0))
    f.axes("t", "x", "s", "m", xticks=[0, 0.5, 1.0, 1.5, 2.0], yticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0],
           xticklabels=["0", "0.5", "1.0", "1.5", "2.0"], yticklabels=["0", "0.2", "0.4", "0.6", "0.8", "1.0"], over=(0.12, 0.05))
    f.fit_line(FIT, 0, 2.2, color="accent")
    f.errorbars(LAB_T, LAB_X, yerr=LAB_SIGMA, r=1.6)
    a.label(f(1.0, FIT(1.0)), r"0.360\,\mathrm{m/s}", pos="above left", color="accent", gap=4)

    g = ph.Frame(b, (1.3, 2.1), (0.60, 0.92))
    g.axes("t", "x", "s", "m", xticks=[1.4, 1.6, 1.8, 2.0], yticks=[0.6, 0.7, 0.8, 0.9],
           xticklabels=["1.4", "1.6", "1.8", "2.0"], yticklabels=["0.6", "0.7", "0.8", "0.9"], over=(0.05, 0.02))
    g.fit_line(FIT, 1.3, 2.1, color="accent")
    for mb in (LAB_STEEP, LAB_FLAT):
        fn = line(mb)
        b.path([g(1.3, fn(1.3)), g(2.1, fn(2.1))], color="ink", width=style.CTRL, dash="dashed")
    b.label(g(2.04, line(LAB_STEEP)(2.04)), r"0.369\,\mathrm{m/s}", pos="above left", gap=5)
    b.label(g(2.04, line(LAB_FLAT)(2.04)), r"0.353\,\mathrm{m/s}", pos="below right", gap=5)
    ts = [t for t in LAB_T if t >= 1.4]
    g.errorbars(ts, LAB_X[-len(ts):], yerr=LAB_SIGMA, r=1.8)
