"""M2, Chapter 10, fig:dsp-exr-partials. The measured partials n = 1 to 20 of the note G2 (98 Hz) of a good upright
piano, from Table III of fletcher1962, plotted as (f_n/(n f_1))^2 against n^2. A stiff string gives a straight line
of slope B (to first order in B). Their fit gives B = 0.00015; a line through the first point gives 1.5e-4."""

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

from _m2_10b import FBS_G2, fit_B

Y = [(f / (n * FBS_G2[0])) ** 2 for n, f in enumerate(FBS_G2, 1)]
assert abs(Y[-1] - 1.0611) < 0.001 and f"{fit_B(FBS_G2):.1e}" == "1.5e-04"

ALT = ("Twenty measured points for the note G2 of a piano: the square of the frequency of each partial divided by n "
       "times the fundamental, against n squared from 1 to 400. The points rise from 1 at the first partial to about "
       "1.06 at the twentieth, close to a straight line, with some scatter from rounding to whole hertz.")


@figure("m2-10-exr-partials", size=(FULL, 2.5), alt=ALT, aspect="auto")
def partials(c):
    f = ph.Frame(c, (0, 420), (0.99, 1.07), box=(0, 0, 8.0, 3.4))
    f.axes("n^2", "(f_n/(n f_1))^2", xticks=(0, 100, 200, 300, 400), yticks=(1.00, 1.02, 1.04, 1.06), over=0.3)
    for n, y in enumerate(Y, 1):
        f.point(n * n, y, color="accent", r=2.0)
    c.label(f(20, 1.06), "\\text{measured, G2, 98 Hz}", pos="right", gap=0)
