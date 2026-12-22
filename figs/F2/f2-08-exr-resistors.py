"""F2, Chapter 8, fig:cmb-exr-resistors (exr:cmb-resistors). The five simulated values of one resistor, RS_X with the
bars of RS_U, in ohms, against the number of the student (_f2_08). The fourth value, 100.31, is labelled. The asserts
check the numbers of the caption and that every bar lies inside the frame.
"""

from _f2_08 import RS_U, RS_X

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

assert len(RS_X) == len(RS_U) == 5
REST = RS_X[:3] + RS_X[4:]
assert (min(REST), max(REST), RS_X[3]) == (99.79, 99.90, 100.31)
Y0, Y1 = 99.65, 100.48
assert Y0 < min(x - u for x, u in zip(RS_X, RS_U)) and max(x + u for x, u in zip(RS_X, RS_U)) < Y1

ALT = ("A plot of R in Ω, from 99.7 to 100.4, against the student, from 1 to 5. Five dots with vertical error "
       "bars. The first, second, third and fifth lie between 99.79 and 99.90; the fourth, labelled 100.31, lies well "
       "above them, and its bar does not reach theirs.")


@figure("f2-08-exr-resistors", size=(WIDE, 2.4), alt=ALT)
def exr_resistors(c):
    f = ph.Frame(c, (0, 6), (Y0, Y1), box=(0, 0, 3.2, 2.2))
    f.axes(r"\text{student}", r"R\;(\Omega)", "", "", xticks=(1, 2, 3, 4, 5),
           yticks=(99.7, 99.8, 99.9, 100.0, 100.1, 100.2, 100.3, 100.4), grid=True, over=0.12)
    f.errorbars([1, 2, 3, 4, 5], RS_X, yerr=RS_U, color="accent", r=1.8, cap=3.0)
    c.label(f(4, RS_X[3]), f"{RS_X[3]:.2f}", pos="right", gap=5)
