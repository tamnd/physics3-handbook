"""Q1, Chapter 4, fig:pho-lines. The stopping potential against the frequency for potassium, sodium and magnesium by
Einstein's equation, with the work functions 2.30, 2.75 and 3.66 eV of Michaelson (1977): three parallel lines of
slope h/e that meet the axis at the thresholds 5.56, 6.65 and 8.85 times 10^14 Hz."""

import sys

sys.path.insert(0, "figs/Q1")

from _q1_04 import H_E, WF, threshold  # noqa: E402

from phb.figlib import FULL, figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

METALS = [("K", "series1"), ("Na", "series2"), ("Mg", "series3")]
NU0 = {m: threshold(WF[m]) / 1e14 for m, _ in METALS}
assert [f"{NU0[m]:.2f}" for m, _ in METALS] == ["5.56", "6.65", "8.85"]
TOP = {m: H_E * 16e14 - WF[m] for m, _ in METALS}
assert [f"{TOP[m]:.2f}" for m, _ in METALS] == ["4.32", "3.87", "2.96"]

ALT = ("A plot of the stopping potential V0 in volts, from 0 to 4.5, against the frequency nu from 0 to 16 times "
       "10 to the 14 hertz. Three parallel straight lines rise to the right, labelled K, Na and Mg. They start "
       "on the frequency axis at the thresholds 5.56, 6.65 and 8.85 times 10 to the 14 hertz, marked by dots, "
       "and reach 4.32, 3.87 and 2.96 volts at 16 times 10 to the 14 hertz.")


@figure("q1-04-lines", size=(FULL, 2.5), alt=ALT)
def lines(c):
    g = ph.Frame(c, (0, 16), (0, 4.5), box=(0, 0, 7.0, 3.0))
    g.axes(r"\nu", r"V_0", r"10^{14}\ \mathrm{Hz}", "V", xticks=[0, 2, 4, 6, 8, 10, 12, 14, 16],
           yticks=[0, 1, 2, 3, 4])
    for m, col in METALS:
        g.curve(lambda x, m=m: H_E * x * 1e14 - WF[m], NU0[m], 16, color=col, n=2)
        g.point(NU0[m], 0, color=col, r=2.2)
        c.label(g(16, TOP[m]), rf"\mathrm{{{m}}}", pos="right", color=col)
