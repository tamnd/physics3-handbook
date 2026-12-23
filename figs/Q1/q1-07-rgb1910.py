"""Q1, Chapter 7, fig:dcy-rgb1910. The counts of Rutherford, Geiger and Bateman (1910), data/Q1/rutherford1910-counts:
(a) the terms (O - E)^2/E of chi-squared for the classes k = 0 to 10 and k >= 11 against the Poisson law with the
mean of the table, 3.8715; their sum is 12.96 for 12 - 1 - 1 = 10 degrees of freedom. (b) The mean count per
interval in each of the four parts I to IV, with the standard deviations sqrt(3.8715/n) for n intervals, and the
mean of all parts."""

import sys

sys.path.insert(0, "figs/Q1")

from _q1_07 import CHI2, CHI_TERMS, MU, PART_MEAN, PART_SD, bar  # noqa: E402

from phb.figlib import FULL, figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("Two panels. Panel (a): a bar chart of the term of chi squared, from 0 to 8, for each class k from 0 to 10 and "
       "a last class labelled 11 or more. All bars are below 1.5 except the bar at k equal to 8, which reaches 7.8. A "
       "note reads chi squared 12.96, 10 degrees of freedom. Panel (b): the mean count per interval, from 3.5 to 4.2, "
       "for the parts I, II, III and IV, as four dots with error bars of about plus or minus 0.08. A horizontal line "
       "at 3.87 is labelled all parts. The dot of part I lies above the line by more than its error bar, and the dot "
       "of part III lies below it.")

assert len(CHI_TERMS) == 12 and f"{CHI2:.2f}" == "12.96"
assert max(t for k, t in enumerate(CHI_TERMS) if k != 8) < 1.5 and f"{CHI_TERMS[8]:.1f}" == "7.8"
assert PART_MEAN[0] - MU > PART_SD[0] and MU - PART_MEAN[2] > PART_SD[2]
assert 3.5 < min(PART_MEAN) and max(PART_MEAN) < 4.2


@figure("q1-07-rgb1910", size=(FULL, 2.6), alt=ALT)
def rgb1910(c):
    g = ph.Frame(c, (-0.7, 11.7), (0, 8), box=(0, 0, 4.2, 2.8))
    g.axes("k", r"(O_k - E_k)^2/E_k", xticks=[0, 2, 4, 6, 8, 11], yticks=[0, 2, 4, 6, 8],
           xticklabels=["0", "2", "4", "6", "8", r"\ge 11"], over=(0.2, 0.25))
    for k, t in enumerate(CHI_TERMS):
        bar(c, g, k, 0.6, t, color="series1")
    c.text(g(0.0, 6.6), rf"$\chi^2 = {CHI2:.2f}$", pos="right")
    c.text(g(0.0, 5.6), "10 degrees of freedom", pos="right")
    c.text(g(11.7, 8) + (-0.05, 0.1), "(a)", pos="below left")
    h = ph.Frame(c, (0.4, 4.6), (3.5, 4.2), box=(5.6, 0, 8.0, 2.8))
    h.axes("", r"\mathrm{mean\ count}", xticks=[1, 2, 3, 4], yticks=[3.5, 3.6, 3.7, 3.8, 3.9, 4.0, 4.1, 4.2],
           xticklabels=[r"\mathrm{I}", r"\mathrm{II}", r"\mathrm{III}", r"\mathrm{IV}"])
    c.segment(h(0.4, MU), h(4.6, MU), color="series2", width=style.CTRL)
    c.text(h(4.6, MU), "all parts", pos="right", color="series2")
    h.errorbars([1, 2, 3, 4], PART_MEAN, yerr=PART_SD, color="ink")
    c.text(h(4.6, 4.2) + (-0.05, 0.1), "(b)", pos="below left")
