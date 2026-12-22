"""Q1, Chapter 3, fig:bbr-einstein-solid. Weber's heat capacity of diamond (data/Q1/weber1875-diamond), with
Einstein's curve for the Einstein temperature that he chose, 1325 K, and for the least-squares value, 1296 K. Right:
the residuals from the least-squares curve. The moving figure einstein-solid lets the reader drag the Einstein
temperature and watch the curve, the residuals and their sum of squares.

The program checks the numbers of the text: the fit gives 1296.0 K, the residuals run from +0.68 J/(mol K) at 222.4 K
to -0.51 at 413.0 K, and the point at 879.7 K lies 1.25 above the curve.
"""

from _q1_03b import R3, THETA_D, einstein, weber

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

PTS = weber()
RES = [(t, c - R3 * einstein(THETA_D / t)) for t, c in PTS]
assert f"{RES[0][1]:.2f}" == "0.68" and f"{min(r for _, r in RES):.2f}" == "-0.51"
assert f"{RES[9][1]:.2f}" == "1.25" and RES[9][0] == 879.7

ALT = ("Two panels. Left: a plot of the heat capacity in J per mole per kelvin, from 0 to 25, against "
       "temperature from 0 to 1400 K. Twelve dots rise from 3.2 at 222 K to 23.0 at 1258 K. A solid curve and a "
       "dashed curve, named in a legend as Einstein temperature 1296 K and 1325 K, start near 0 at the left, "
       "rise in an S shape close to each other and to the dots, and level off toward a dotted horizontal line at "
       "24.9, labelled 3R. Right: a plot of the residual, the dot minus the solid curve, from minus 1 to 1.5, "
       "against temperature from 0 to 1400 K, with a line at 0. The residuals fall from 0.68 at 222 K through 0 "
       "to minus 0.51 at 413 K, rise to near 0 at 520 K, and the dot at 880 K lies far above the others at 1.25.")


@figure("q1-03-einstein-solid", size=(FULL, 2.5), alt=ALT)
def einstein_solid(c):
    g = ph.Frame(c, (0, 1400), (0, 27), box=(0, 0, 4.6, 3.2))
    g.axes("T", "C", "K", r"J/(mol\,K)", xticks=[0, 400, 800, 1200], yticks=[0, 5, 10, 15, 20, 25])
    c.segment(g(0, R3), g(1400, R3), color="muted", width=style.CTRL, dash="dotted")
    c.label(g(60, R3), "3R", pos="above right", size="footnotesize", color="muted")
    g.curve(lambda t: R3 * einstein(1325 / max(t, 1)), 20, 1400, color="series2", width=style.VECTOR, dash="dashed")
    g.curve(lambda t: R3 * einstein(THETA_D / max(t, 1)), 20, 1400, color="series1", width=style.VECTOR)
    for t, cc in PTS:
        g.point(t, cc, color="ink", r=1.8)
    c.segment(g(700, 8), g(840, 8), color="series1", width=style.VECTOR)
    c.label(g(840, 8), r"\Theta_\mathrm{E} = 1296\ \mathrm{K}", pos="right", size="footnotesize")
    c.segment(g(700, 4.5), g(840, 4.5), color="series2", width=style.VECTOR, dash="dashed")
    c.label(g(840, 4.5), r"\Theta_\mathrm{E} = 1325\ \mathrm{K}", pos="right", size="footnotesize")
    h = ph.Frame(c, (0, 1400), (-1, 1.5), box=(6.8, 0, 11.4, 3.2))
    h.axes("T", r"C - C_\mathrm{fit}", "K", r"J/(mol\,K)", xticks=[0, 400, 800, 1200],
           yticks=[-1, -0.5, 0, 0.5, 1, 1.5])
    c.segment(h(0, 0), h(1400, 0), color="muted", width=style.CTRL)
    for t, r in RES:
        h.point(t, r, color="ink", r=1.8)
