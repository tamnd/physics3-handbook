"""F5, Chapter 2, fig:flt-clock. The errors of four clocks that count tenths of a second for 100 hours.

Clock of examples/F5/floats (clocks of _f5_02), every quarter of an hour. (a) The size of the error, on a logarithmic
scale, of the count times 1/10 chopped after 23 binary digits, as in the Patriot register (accent line); of the count
times the float32 nearest 1/10, the product taken in float64 (ink line); and of the sum of 0.1 in float64, one
addition a tick (dots, where the error is not zero). (b) The error of the sum of 0.1 in float32, one addition a tick.
The dotted lines are the hours at which the sum passes 2^15, 2^16, 2^17 and 2^18 seconds; above 2^15 s each tick adds
0.1015625 s, 1.5625 percent too much, and above 2^17 s it adds 0.09375 s, 6.25 percent too little.
"""

import math

from _f5_02 import CLOCKS, CROSS

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

assert [round(h, 2) for h, _ in CROSS] == [9.13, 18.09, 36.01, 74.85]
assert [s for _, s in CROSS] == [0.1015625, 0.1015625, 0.09375, 0.09375]
assert f"{CLOCKS[-1][3]:.2f}" == "-12975.22" and max(r[3] for r in CLOCKS) == 1420.84375
H = [r[0] for r in CLOCKS]
S64 = [(r[0], math.log10(abs(r[4]))) for r in CLOCKS[1::2] if r[4] != 0]

ALT = ("Two graphs against the hours of running, from 0 to 100. (a) The size of the error in seconds on a logarithmic "
       "scale, from 10 to the -10 to 1. A line labelled Patriot register rises from about 10 to the -3 to about 0.3. "
       "A second line, labelled float32 tenth, times count, lies below it by a factor of about 60. Dots labelled sum, "
       "float64 are scattered between 10 to the -10 and 10 to the -5. (b) The error in seconds of the float32 sum, "
       "from -14000 to 2000. Four dotted vertical lines stand at about 9, 18, 36 and 75 hours; the two last are "
       "labelled 2 to the 17 seconds and 2 to the 18 seconds. The error stays near 0 up to the first line, rises "
       "straight to about 1400 at 36 hours, labelled plus 1.56 percent, and then falls straight to about -13000 at "
       "100 hours, labelled minus 6.25 percent.")


@figure("f5-02-clock", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def clock(a, b):
    f = ph.Frame(a, (-4, 104), (-10.5, 0.4), box=(0, 0, 2.3, 1.7))
    f.axes("t", "|E|", "h", "s", xticks=[0, 20, 40, 60, 80, 100], yticks=[-10, -8, -6, -4, -2, 0],
           yticklabels=["10^{-10}", "10^{-8}", "10^{-6}", "10^{-4}", "10^{-2}", "1"], grid=False, xat=-10.5)
    f.curve((H, [math.log10(abs(r[1])) for r in CLOCKS]), color="accent", width=style.VECTOR)
    f.curve((H, [math.log10(abs(r[2])) for r in CLOCKS]), color="ink", width=style.VECTOR)
    for h, y in S64:
        f.point(h, y, r=0.9)
    a.text(f(100, -0.2), "Patriot register", pos="above left", color="accent")
    a.text(f(100, -3.2), "float32 tenth, times count", pos="below left")
    a.text(f(100, -10.2), "sum, float64", pos="above left")
    a.caption = "three clocks"
    g = ph.Frame(b, (-4, 104), (-14500, 2600), box=(0, 0, 2.3, 1.7))
    g.axes("t", "E", "h", "s", xticks=[0, 20, 40, 60, 80, 100], yticks=[-12000, -8000, -4000, 0],
           grid=False, xat=-14500)
    b.segment(g(-4, 0), g(104, 0), color="ink", width=style.AXIS)
    for k, (h, _) in zip((15, 16, 17, 18), CROSS):
        b.segment(g(h, -14500), g(h, 2300), color="ink", width=style.CONSTR, dash="dotted")
        if k > 16:
            b.label(g(h, 2300), f"2^{{{k}}}\\,\\mathrm{{s}}", pos="above")
    g.curve((H, [r[3] for r in CLOCKS]), color="accent", width=style.VECTOR)
    b.label(g(28, 700), "+1.56\\%", pos="above left")
    b.label(g(58, -4500), "-6.25\\%", pos="left")
    b.caption = "sum of 0.1 in float32"
