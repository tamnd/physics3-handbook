"""Q1, Chapter 2, fig:fst-bertozzi-v2. The square of the speed of Bertozzi's electrons against their kinetic energy
(data/Q1/bertozzi1964), with Newton's rule v^2 = 2K/m_e and the line c^2.

The program checks the numbers of the alt text: Newton's line leaves the top of the plot (12 in units of 1e16
m^2/s^2) at 0.34 MeV, c^2 is 8.99, and the five points are 6.76, 7.44, 8.28, 8.75 and 9.00.
"""

from _q1_02 import C, MEC2, runs

from phb.figlib import figure, style
from phb.figlib import physics as ph

Y_TOP = 12.0
RUNS = runs()
V2 = [r["v"] ** 2 / 1e16 for r in RUNS]
C2 = C ** 2 / 1e16
SLOPE = 2 * C2 / MEC2            # v^2 per MeV by Newton, in units of 1e16 m^2/s^2
K_TOP = Y_TOP / SLOPE
assert [f"{v:.2f}" for v in V2] == ["6.76", "7.44", "8.28", "8.75", "9.00"]
assert f"{C2:.2f}" == "8.99" and f"{K_TOP:.2f}" == "0.34"

ALT = ("A plot of the square of the speed, in units of 10 to the 16 square metres per square second, against the "
       "kinetic energy from 0 to 16 MeV. A straight line from the origin, labelled Newton, rises steeply and leaves"
       " the top of the plot at about 0.34 MeV. A dashed horizontal line at 8.99 is labelled c squared. Five "
       "measured points lie at 6.76, 7.44, 8.28, 8.75 and 9.00 for 0.5, 1.0, 1.5, 4.5 and 15 MeV: they rise at "
       "first and then stay near the dashed line.")


@figure("q1-02-bertozzi-v2", size=(4.15, 2.4), alt=ALT)
def bertozzi_v2(c):
    g = ph.Frame(c, (0, 16), (0, Y_TOP), box=(0, 0, 4.7, 2.6))
    g.axes("K", r"v^2", "MeV", r"10^{16}\,m^2/s^2", xticks=[0, 4, 8, 12, 16], yticks=[0, 4, 8, 12], grid=False)
    c.segment(g(0, 0), g(K_TOP, Y_TOP), color="muted", width=style.VECTOR)
    c.text(g(K_TOP, Y_TOP) + (0.08, -0.05), "Newton", pos="right", size="footnotesize", color="muted")
    c.segment(g(0, C2), g(16, C2), color="muted", width=style.CTRL, dash="dashed")
    c.label(g(16, C2), r"c^2", pos="above left", size="footnotesize")
    for r, v in zip(RUNS, V2):
        g.point(r["K"], v, color="accent", r=2.4)
    c.text(g(2.0, 6.9), "measured", pos="right", size="footnotesize", color="accent")
