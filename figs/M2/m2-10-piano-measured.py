"""M2, Chapter 10, fig:dsp-piano-measured. The measured partials of the lowest note of a piano (A0, 27.5 Hz), from
Table I of fletcher1962: f_n/(n f_1) against n for n = 1 to 49 (dots), the curve sqrt((1 + B n^2)/(1 + B)) with their
B = 0.00053 (accent), and the ideal string (flat line at 1). The 16th partial is 103 cents sharp, the 49th 681 cents."""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_10b import FBS_A0, FBS_A0_B, ratio

R = [f / (n * FBS_A0[0]) for n, f in enumerate(FBS_A0, 1)]
assert abs(R[-1] - 1.482) < 0.001 and abs(ratio(49, FBS_A0_B) - 1.507) < 0.001

ALT = ("The frequency of each partial of the lowest note of a piano, divided by n times the fundamental, against the "
       "partial number n from 1 to 49. The measured points rise from 1 at the first partial to about 1.48 at the "
       "49th. A smooth curve for the stiff string with B equal to 0.00053 runs through the points and ends a little "
       "above them, at about 1.51. A flat line at 1 shows the ideal string.")


@figure("m2-10-piano-measured", size=(FULL, 2.6), alt=ALT, aspect="auto")
def measured(c):
    f = ph.Frame(c, (0, 50), (0.9, 1.55), box=(0, 0, 8.0, 3.6))
    f.axes("n", "f_n/(n f_1)", xticks=(1, 10, 20, 30, 40, 49), yticks=(1.0, 1.1, 1.2, 1.3, 1.4, 1.5), over=0.3)
    f.curve(lambda n: 1.0, 1, 49, color="ink", width=style.VECTOR, dash="dashed")
    c.label(f(40, 1.0), "\\text{ideal string}", pos="above", gap=3)
    f.curve(lambda n: ratio(n, FBS_A0_B), 1, 49)
    c.label(f(30, ratio(30, FBS_A0_B)), "B = 0.00053", pos="above left", color="accent", gap=6)
    for n, r in enumerate(R, 1):
        f.point(n, r, color="ink", r=1.4)
    c.label(f(12, 1.32), "\\text{measured, A0, 27.5 Hz}", pos="right", gap=0)
    f.point(9.8, 1.32, color="ink", r=1.4)
