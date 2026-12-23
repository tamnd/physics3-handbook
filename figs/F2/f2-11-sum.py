"""F2, Chapter 11, fig:mcp-sum. Two rectangular resistors and their sum, by simulation (sec:mcp-idea).

(a) The histogram of the 10^6 simulated values of R1, drawn as a density in cells 0.05 ohm wide. (b) The histogram of
the 10^6 sums R = R1 + R2 in cells 0.1 ohm wide, with the normal density of the law (mean 200 ohm, standard deviation
RS_U) as a curve and two bars under it for the 95 percent intervals of the law and of the simulation. The asserts
check the numbers of the caption.
"""

from _f2_11 import K95, RS_HI, RS_LO, RS_U, hist, ibar, law_curve, resistors, steps

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

S, R1, R2 = resistors()
D1 = hist(R1, RS_LO, RS_HI, 40)
DS = hist(R1 + R2, 2 * RS_LO, 2 * RS_HI, 40)
LAW = (200 - K95 * RS_U, 200 + K95 * RS_U)
assert S["M"] == 10 ** 6 and len(R1) == 10 ** 6
assert all(abs(v - 0.5) < 0.02 for v in D1)
assert abs(max(DS) - 0.5) < 0.015 and abs(DS.index(max(DS)) - 19.5) <= 1.5 and DS[0] < 0.02 and DS[-1] < 0.02
assert f"{RS_U:.4f}" == "0.8165"
assert (f"{LAW[0]:.3f}", f"{LAW[1]:.3f}") == ("198.400", "201.600")
assert (f"{S['sym'][0]:.3f}", f"{S['sym'][1]:.3f}") == ("198.448", "201.552")

ALT = ("Two panels. (a) A histogram of R1 in ohm, from 98.5 to 101.5, drawn as a density from 0 to 0.6 per ohm: flat "
       "at 0.5 from 99 to 101 and zero outside. (b) A histogram of R in ohm, from 197.5 to 202.5, on the same density "
       "scale: a triangle rising from 198 to a peak of 0.5 at 200 and falling to 202. A bell curve over it peaks a "
       "little below 0.5 at 200. Under the plot, two horizontal bars: law, from 198.400 to 201.600, and simulation, "
       "from 198.448 to 201.552, nearly the same.")


@figure("f2-11-sum", size=(FULL, 2.5), panels=2, share=False, ratios=(1, 1), alt=ALT)
def resistor_sum(a, b):
    f = ph.Frame(a, (98.5, 101.5), (0, 0.6), box=(0, 0, 1.9, 1.7))
    f.axes(r"R_1\;(\Omega)", r"p(R_1)\;(\Omega^{-1})", "", "", xticks=(99, 100, 101), yticks=(0, 0.2, 0.4, 0.6),
           grid=False, over=0.1)
    steps(a, f, D1, RS_LO, 0.05)

    g = ph.Frame(b, (197.5, 202.5), (0, 0.6), box=(0, 0, 1.9, 1.7))
    g.axes(r"R\;(\Omega)", r"p(R)\;(\Omega^{-1})", "", "", xticks=(198, 199, 200, 201, 202), yticks=(0, 0.2, 0.4, 0.6),
           grid=False, over=0.1)
    steps(b, g, DS, 2 * RS_LO, 0.1)
    law_curve(g, 200, RS_U, 197.5, 202.5)
    ibar(b, g, *LAW, 0, r"\text{law}")
    ibar(b, g, *S["sym"], 1, r"\text{simulation}")
