"""F2, Chapter 1, fig:msr-exr-four-results. Four results for one reference weight, from four laboratories.

The results are those of the exercise: A 200.012(5) g, B 200.020(4) g, C 199.998(6) g and D 200.009(3) g, each a dot
with a bar of one standard uncertainty. The dashed line marks 200.000 g. The program checks that every bar lies in
the drawn range, 199.985 g to 200.030 g.
"""

from phb.figlib import figure, style
from phb.figlib import physics as ph

RESULTS = [("A", 200.012, 0.005), ("B", 200.020, 0.004), ("C", 199.998, 0.006), ("D", 200.009, 0.003)]
Y0, Y1 = 199.985, 200.030
assert all(Y0 < v - u and v + u < Y1 for _, v, u in RESULTS)

ALT = ("A plot of four results, A, B, C and D, from left to right, against a mass axis from 199.99 g to 200.03 g, with "
       "a dashed horizontal line at 200.000 g. A is a dot at 200.012 g with a bar of 0.005 g, B at 200.020 g with "
       "0.004 g, C at 199.998 g with 0.006 g and D at 200.009 g with 0.003 g.")


@figure("f2-01-exr-four-results", size=(4.2, 2.3), alt=ALT)
def four_results(c):
    f = ph.Frame(c, (0.4, 4.6), (Y0, Y1), box=(0, 0, 2.6, 1.9))
    f.axes(r"\text{laboratory}", "m", "", "g", xticks=(1, 2, 3, 4), xticklabels=[r[0] for r in RESULTS],
           yticks=(199.99, 200.0, 200.01, 200.02, 200.03), yticklabels=("199.99", "200.00", "200.01", "200.02",
                                                                         "200.03"), grid=False)
    c.segment(f(0.4, 200.0), f(4.6, 200.0), color="ink", width=style.CTRL, dash="dashed")
    c.label(f(4.6, 200.0) + (0.05, 0), r"200.000\ \mathrm{g}", pos="right", gap=1.5)
    f.errorbars([1, 2, 3, 4], [v for _, v, _ in RESULTS], yerr=[u for _, _, u in RESULTS])
