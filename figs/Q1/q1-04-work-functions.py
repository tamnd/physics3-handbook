"""Q1, Chapter 4, fig:pho-work-functions. The work functions of thirteen metals, the preferred values of Michaelson
(1977), with the band of the photon energies of visible light, 1.63 eV (760 nm) to 3.26 eV (380 nm)."""

import sys

sys.path.insert(0, "figs/Q1")

from _q1_04 import VISIBLE, WF  # noqa: E402

from phb.figlib import FULL, figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

INSIDE = [m for m, p in WF.items() if p < VISIBLE[1]]
assert INSIDE == ["Cs", "K", "Na", "Ca"] and list(WF.values()) == sorted(WF.values())

ALT = ("A bar chart of the work function in electronvolts, from 0 to 6, for thirteen metals in order: Cs 2.14, K "
       "2.30, Na 2.75, Ca 2.87, Mg 3.66, Ag 4.26, Al 4.28, Zn 4.33, W 4.55, Cu 4.65, Au 5.1, Ni 5.15 and Pt "
       "5.65. A shaded horizontal band from 1.63 to 3.26 electronvolts runs across the chart and is labelled "
       "visible light. The bars of Cs, K, Na and Ca end inside the band; the other nine end above it.")


@figure("q1-04-work-functions", size=(FULL, 2.5), alt=ALT)
def work_functions(c):
    n = len(WF)
    g = ph.Frame(c, (0, n + 0.2), (0, 6), box=(0, 0, 7.4, 3.0))
    g.axes("", r"\phi", "", "eV", xticks=[k + 0.6 for k in range(n)],
           xticklabels=[rf"\mathrm{{{m}}}" for m in WF], yticks=[0, 1, 2, 3, 4, 5, 6], grid=False)
    c.region([g(0, VISIBLE[0]), g(n + 0.2, VISIBLE[0]), g(n + 0.2, VISIBLE[1]), g(0, VISIBLE[1])],
             color="series2", k=0.85)
    c.text(g(n + 0.2, (VISIBLE[0] + VISIBLE[1]) / 2), "visible light", pos="right", color="series2")
    for k, (m, p) in enumerate(WF.items()):
        col = "series1" if p < VISIBLE[1] else "muted"
        c.polygon([g(k + 0.3, 0), g(k + 0.9, 0), g(k + 0.9, p), g(k + 0.3, p)], fill=col, color="ink",
                  width=style.CTRL)
