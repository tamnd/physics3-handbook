"""F2, Chapter 1, fig:msr-lab-results. The simulated readings of @lab:msr-scale-check.

The numbers are those of the table of section 7: for n = 1, 2, 5, 10 and 20 coins of nominal mass 5.000 g, three
readings each to 1 g. The mean minus the nominal mass is 0.00, 0.00, +0.33, +0.33 and +0.33 g (asserted from the
readings). The combined standard uncertainty combines the u of the nominal mass, 0.12, 0.16, 0.26, 0.37 and 0.52 g,
with the u of a display that reads to 1 g, 1/sqrt(12) = 0.29 g: 0.31, 0.33, 0.39, 0.47 and 0.59 g (asserted). The
grey band is +- 2 combined standard uncertainties, joined by straight lines between the stacks; every point is inside
it, so the scale reads correctly within the uncertainty (asserted).
"""

import math

from phb.figlib import figure, style
from phb.figlib import physics as ph

M0 = 5.000
NS = (1, 2, 5, 10, 20)
READ = {1: (5, 5, 5), 2: (10, 10, 10), 5: (25, 26, 25), 10: (51, 50, 50), 20: (100, 100, 101)}
U_NOM = {1: 0.12, 2: 0.16, 5: 0.26, 10: 0.37, 20: 0.52}
U_DISP = 1 / math.sqrt(12)
DIFF = {n: sum(READ[n]) / 3 - n * M0 for n in NS}
UC = {n: math.hypot(U_NOM[n], U_DISP) for n in NS}
assert [round(DIFF[n], 2) for n in NS] == [0.0, 0.0, 0.33, 0.33, 0.33]
assert [round(UC[n], 2) for n in NS] == [0.31, 0.33, 0.39, 0.47, 0.59]
assert all(abs(DIFF[n]) < 2 * UC[n] for n in NS)

ALT = ("Simulated data. A plot of the mean reading minus the nominal mass, in grams, from -1.5 to 1.5, against the "
       "number of coins, from 0 to 20. Five open circles with bars sit at 1 and 2 coins on zero, with bars of 0.31 and "
       "0.33 g, and at 5, 10 and 20 coins at +0.33 g, with bars of 0.39, 0.47 and 0.59 g. A dashed line at zero is a "
       "scale that reads correctly, and a grey band around it, of plus and minus two combined standard uncertainties, "
       "widens from a half width of 0.63 g at one coin to 1.19 g at twenty. All five circles lie inside the band.")


@figure("f2-01-lab-results", size=(4.7, 2.3), alt=ALT)
def lab_results(c):
    f = ph.Frame(c, (0, 21), (-1.5, 1.5), box=(0, 0, 3.5, 1.8))
    f.axes("n", r"\bar m - n m_0", "", "g", xticks=NS, yticks=(-1.5, -1, -0.5, 0, 0.5, 1, 1.5), grid=False)
    up = [f(n, 2 * UC[n]) for n in NS]
    lo = [f(n, -2 * UC[n]) for n in reversed(NS)]
    c.region(up + lo, color="muted", k=0.85)
    c.segment(f(0, 0), f(21, 0), color="ink", width=style.CTRL, dash="dashed")
    c.text(f(21, 0) + (0.12, 0), "reads correctly", pos="right")
    c.text(f(20, -2 * UC[20]) + (0.12, 0.0), r"$-2u_\mathrm{c}$", pos="right", color="mutedtext")
    c.text(f(20, 2 * UC[20]) + (0.12, 0.0), r"$+2u_\mathrm{c}$", pos="right", color="mutedtext")
    f.errorbars(NS, [DIFF[n] for n in NS], yerr=[UC[n] for n in NS], hollow=True, r=2.2)
    c.text(f(0.6, 1.4), "simulated", pos="right", color="mutedtext")
