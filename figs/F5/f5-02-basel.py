"""F5, Chapter 2, fig:flt-basel. The error of the sum of 1/k² for k = 1 to N in float32, forward and backward.

Basel32 of examples/F5/sums (basel32 of _f5_02) against the sum in float64 (math.fsum), for N = 10, 20, 50, ...
10^6. Filled dots: forward, from k = 1 up; hollow dots: backward, from k = N down. From k = 4097 on, 1/k² is less
than half the gap 2^-23 between float32 numbers near 1.64, so the forward sum stops changing; its error then grows
toward 1/4096. The dashed line marks that gap, 2^-23, above every backward error.
"""

import math

from _f5_02 import BASEL_B, BASEL_F, BASEL_N, BASEL_X

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

EF = [f - x for f, x in zip(BASEL_F, BASEL_X)]
EB = [b - x for b, x in zip(BASEL_B, BASEL_X)]
assert f"{BASEL_F[-1]:.7f}" == "1.6447253" and f"{BASEL_B[-1]:.7f}" == "1.6449330"
assert f"{EF[-1]:.3e}" == "-2.077e-04" and max(abs(e) for e in EB) < 2.0 ** -23
LN = [math.log10(n) for n in BASEL_N]

ALT = ("A graph with logarithmic scales of the size of the error, from 10 to the -9 to 10 to the -3, against the "
       "number of terms N, from 10 to a million. A dashed vertical line at N = 4097 is labelled forward sum stops. "
       "Filled dots, labelled forward, rise from about 10 to the -9 at N = 10 to about 2 times 10 to the -4 beyond "
       "N = 10000. Hollow dots, labelled backward, stay between about 10 to the -9 and 10 to the -7, below a dashed "
       "horizontal line labelled one gap.")


@figure("f5-02-basel", size=(FULL, 2.5), aspect="auto", alt=ALT)
def basel(c):
    f = ph.Frame(c, (0.8, 6.2), (-9.3, -3), box=(0, 0, 3.8, 2.0))
    f.axes("N", "|E|", "", "", xticks=[1, 2, 3, 4, 5, 6],
           xticklabels=["10", "10^2", "10^3", "10^4", "10^5", "10^6"], yticks=[-9, -8, -7, -6, -5, -4, -3],
           yticklabels=["10^{-9}", "10^{-8}", "10^{-7}", "10^{-6}", "10^{-5}", "10^{-4}", "10^{-3}"],
           grid=False, xat=-9.3)
    xs = math.log10(4097)
    c.segment(f(xs, -9.3), f(xs, -3.2), color="ink", width=style.CONSTR, dash="dashed")
    c.text(f(xs, -3.2), "forward sum stops", pos="left")
    yh = math.log10(2.0 ** -23)
    c.segment(f(0.8, yh), f(6.2, yh), color="accent", width=style.CONSTR, dash="dashed")
    c.text(f(6.0, yh), "one gap", pos="above left", color="accent")
    f.curve((LN, [math.log10(abs(e)) for e in EF]), color="ink", width=style.CONSTR)
    for x, a, b in zip(LN, EF, EB):
        f.point(x, math.log10(abs(a)), r=1.8)
        f.point(x, math.log10(abs(b)), r=1.8, hollow=True)
    c.text(f(5.0, math.log10(abs(EF[13]))), "forward", pos="above")
    c.text(f(4.5, -8.7), "backward", pos="right")
