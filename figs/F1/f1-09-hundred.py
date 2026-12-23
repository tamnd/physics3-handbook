"""F1, Chapter 9, fig:pwl-hundred. The exponent found from each of 100 simulated samples of 1000 values from the density
1.5 x^-2.5 above x = 1 (_f1_09.HUNDRED), by three methods: least squares on the histogram with linear bins, the same
with log bins, and the maximum likelihood of eq:pwl-mle. One dot for each sample; the dots of a row are spread up and
down only to keep them apart. The dashed line is the exponent 2.5 of the samples.
"""

from phb.figlib import WIDE, figure

from _f1_01 import Frame
from _f1_09 import HUNDRED, TRUE_A

XR, YR = (0.5, 3.0), (0.4, 3.6)
ROWS = [(3, 0, "linear bins", "ink"), (2, 1, "log bins", "ink"), (1, 2, "likelihood", "accent")]

ALT = ("Three rows of 100 small dots each against the fitted exponent from 0.5 to 3.0 across, with a dashed "
       "vertical line at 2.5. The top row, marked linear bins, spreads from about 0.8 to 2.1, all to the left of "
       "the line. The middle row, marked log bins, spreads from about 1.9 to 2.7, mostly to the left of the line. "
       "The bottom row in the accent, marked likelihood, is narrow, from about 2.4 to 2.6, and lies on the line.")


@figure("f1-09-hundred", size=(WIDE, 2.3), alt=ALT)
def hundred(c):
    f = Frame(c, XR, YR, (0.85, 0, 4.15, 1.9))
    c.path([f(XR[0], YR[0]), (f(XR[1], YR[0])[0] + 0.15, f(XR[1], YR[0])[1])], color="ink", width=0.6,
           arrow="->", layer=0)
    for x in (0.5, 1.0, 1.5, 2.0, 2.5, 3.0):
        p = f(x, YR[0])
        c.tick(p, (0, 1))
        c.label(p, f"{x:.1f}", pos="below", gap=2.6)
    c.text((f(XR[1], YR[0])[0] + 0.15, f(XR[1], YR[0])[1] - 0.25), "fitted exponent", pos="left")
    c.path([f(TRUE_A, YR[0]), f(TRUE_A, YR[1])], color="ink", width=0.6, dash="dashed")
    for y, j, name, col in ROWS:
        c.text(f(XR[0], y), name, pos="left", gap=8, color="accent" if col == "accent" else "ink")
        for i, t in enumerate(HUNDRED):
            f.mark(t[j], y + ((i * 37) % 11 - 5) * 0.06, color=col, r=1.1)
