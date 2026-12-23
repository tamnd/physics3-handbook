"""S14, Chapter 12, fig:spr-lab-fit (sec:spr-wire-lab). The mean extensions of the fishing line of
lab:spr-wire-modulus (SIMULATED, MEAN of _s14_12b) against the loads of one to five bags, with error bars of 1 mm
(UNC). The best line through the origin (accent, slope S = 1.781 mm/N) and the steepest and least steep lines
through the origin and all the error bars (dashed, S_HI = 1.794 and S_LO = 1.758 mm/N). (a) The whole graph.
(b) The top end of the graph, enlarged, where the three lines part.
"""

from _s14_12b import FX, FY, S, S_HI, S_LO, UNC

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert f"{S:.3f} {S_HI:.3f} {S_LO:.3f}" == "1.781 1.794 1.758"

ALT = ("Two graphs of the extension delta L in millimetres against the load F in newtons. (a) The whole graph, "
       "with F from 0 to 25 and delta L from 0 to 45: five dots with short error bars near 5, 10, 15, 20 and 25 N, "
       "at about 9, 18, 27, 36 and 43 mm. A solid straight line from the origin passes through all the error bars, "
       "and two dashed lines from the origin lie almost on it. (b) The top end of the same graph, enlarged, with F "
       "from 13 to 26 and delta L from 22 to 46: the three upper dots with their error bars. The two dashed lines "
       "open a narrow wedge around the solid line, and each line passes through all three error bars.")

X1, Y1 = 26.0, 47.0
XZ, YZ = (13.0, 26.0), (22.0, 46.0)


def lines(f, xr, yr, pts):
    """The three lines inside the frame xr x yr, and the points pts (indices into FX) with their error bars."""
    for k, colour, dash in ((S_HI, "ink", "dashed"), (S_LO, "ink", "dashed"), (S, "accent", None)):
        x0, x1 = max(xr[0], yr[0] / k), min(xr[1], yr[1] / k)
        if dash:
            f.curve(lambda x, k=k: k * x, x0, x1, color=colour, width=style.CTRL, dash=dash)
        else:
            f.curve(lambda x, k=k: k * x, x0, x1, color=colour)
    f.errorbars([FX[i] for i in pts], [FY[i] for i in pts], yerr=UNC, r=1.8, color="accent")


@figure("s14-12-lab-fit", size=(4.7, 2.3), panels=2, aspect="auto", share=False, alt=ALT)
def lab_fit(a, b):
    a.caption = "the whole graph"
    b.caption = "the top end, enlarged"
    f = ph.Frame(a, (0, X1), (0, Y1))
    f.axes("F", "", "N", "", xticks=[0, 5, 10, 15, 20, 25], yticks=[0, 10, 20, 30, 40], over=(0.1, 0.06))
    a.label(f(0, Y1) + (0, 0.06), r"\Delta L\ (\mathrm{mm})", pos="right", gap=4)
    lines(f, (0, X1), (0, Y1), range(5))
    g = ph.Frame(b, XZ, YZ)
    g.axes("F", "", "N", "", xticks=[15, 20, 25], yticks=[25, 30, 35, 40, 45], over=(0.1, 0.06))
    b.label(g(XZ[0], YZ[1]) + (0, 0.06), r"\Delta L\ (\mathrm{mm})", pos="right", gap=4)
    lines(g, XZ, YZ, range(2, 5))
