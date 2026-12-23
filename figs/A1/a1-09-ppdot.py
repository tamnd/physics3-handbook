"""A1, Chapter 9, fig:die-ppdot. The P-Pdot diagram: how fast each known pulsar slows down against its period.

The points are the 2898 pulsars of the ATNF Pulsar Catalogue, version 2.9.0 (manchester2005; data/A1/atnf-pulsars),
that have a measured period P and a measured dP/dt above zero. (The 77 with dP/dt below zero are mostly in globular
clusters, where the pull of the cluster hides the true slowing down.) The Crab pulsar, J0534+2200, is the accent
dot; CP 1919, the first pulsar found (hewish1968), now J1921+2153, is the black dot.

The dashed lines are the lines of equal characteristic age, eq:die-characteristic-age: tau_c = P / (2 dP/dt), so
dP/dt = P / (2 tau_c), straight lines of slope one on the log-log plot, for tau_c = 10^3, 10^5, 10^7 and 10^9 years
(a Julian year of 365.25 days). The program checks the ages of the two marked pulsars: 1257 years for the Crab (at
the epoch of its catalogue entry, 1991) and 15.7 million years for CP 1919.
"""

import math
import os

from phb.figlib import figure, style
from phb.figlib import physics as ph

from _a1_09 import DATA, YEAR, rows

PSR = [r for r in rows(os.path.join(DATA, "atnf-pulsars", "extract", "pulsars.csv")) if r["pdot"] > 0]
BY = {r["name"]: r for r in PSR}
CRAB, CP1919 = BY["J0534+2200"], BY["J1921+2153"]
assert len(PSR) == 2898


def age(r: dict) -> float:
    """The characteristic age in years."""
    return r["p_s"] / (2 * r["pdot"]) / YEAR


assert round(age(CRAB)) == 1257 and round(age(CP1919) / 1e6, 1) == 15.7

ALT = ("A log-log plot of the rate at which the period grows, from 10 to the minus 22 to 10 to the minus 9, "
       "against the period in seconds, from a thousandth of a second to 100 seconds, with about 2900 grey dots. "
       "Most dots form a large cloud at periods from 0.1 to a few seconds and rates near 10 to the minus 15. A "
       "smaller group, labelled millisecond pulsars, sits at the bottom left, with periods of a few thousandths of a "
       "second and rates near 10 to the minus 20. A few dots at the top right have periods of seconds and rates "
       "above 10 to the minus 12. Four dashed parallel lines rise to the right: the lines of characteristic age "
       "1000, 100 000, 10 million and 1 billion years. The Crab pulsar is a highlighted dot at 0.033 seconds and "
       "4.2 times 10 to the minus 13, near the line of 1000 years. CP 1919 is a black dot at 1.34 seconds and 1.3 "
       "times 10 to the minus 15, between the lines of 10 million and 1 billion years.")

LP, LD = (-3.0, 2.0), (-23.0, -9.0)


@figure("a1-09-ppdot", size=(4.25, 3.3), aspect="auto", alt=ALT)
def ppdot(c):
    f = ph.Frame(c, LP, LD, box=(0, 0, 6.4, 5.0))
    f.axes(r"P\ (\mathrm{s})", r"\dot P", xticks=[-3, -2, -1, 0, 1, 2],
           xticklabels=["10^{-3}", "10^{-2}", "0.1", "1", "10", "100"],
           yticks=[-22, -20, -18, -16, -14, -12, -10], yticklabels=[f"10^{{{k}}}" for k in range(-22, -9, 2)],
           grid=False, over=(0.2, 0.15))
    for r in PSR:
        lp, ld = math.log10(r["p_s"]), math.log10(r["pdot"])
        if LD[0] <= ld <= LD[1]:
            f.point(lp, ld, color="muted", r=0.55)
    for k in (3, 5, 7, 9):
        def line(lp, k=k):
            return lp - math.log10(2 * YEAR) - k
        x0 = max(LP[0], LD[0] + math.log10(2 * YEAR) + k)
        x1 = min(1.5, LD[1] + math.log10(2 * YEAR) + k)
        f.curve(line, x0, x1, color="ink", width=style.CTRL, dash="dashed", n=2)
        lab = r"\tau_\mathrm{c} = 10^{3}\ \mathrm{yr}" if k == 3 else f"10^{{{k}}}\\ \\mathrm{{yr}}"
        c.label(f(x1, line(x1)), lab, pos="right", gap=2)
    c.path([f(-2.3, -20.5), f(-1.8, -21.0)], color="ink", width=style.CONSTR)
    c.text(f(-1.8, -21.0), "millisecond pulsars", pos="right", gap=1, halo=True)
    for r, name, colour in ((CRAB, "Crab", "accent"), (CP1919, "CP 1919", "ink")):
        at = f(math.log10(r["p_s"]), math.log10(r["pdot"]))
        c.point(at, color=colour, r=2.2)
        c.text(at, name, pos="above left" if name == "Crab" else "above right", gap=3, color=colour, halo=True)
