"""F5, Chapter 2, fig:flt-sum-error. The error of a sum of N random numbers, plain and compensated.

The numbers are the first N outputs of SplitMix64 with the seed 1, each m/2^53 in [0, 1), and the exact sum is
taken in integers (run of examples/F5/sums/sums_test.go, sum_runs of _f5_02). Filled dots: |error| of Plain; hollow
dots: |error| of Kahan. The line is the random-walk estimate sqrt(Σ g²/12), with g the gap above each partial sum,
and the dashed line the bound Σ g/2, at N = 10, 20, 50, ... 10^6.
"""

import math

from _f5_02 import RUNS

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

N, PL, KA, WALK, BOUND, _ = zip(*RUNS)
assert N[-1] == 10 ** 6 and f"{PL[-1]:.3e}" == "-1.148e-08" and f"{KA[-1]:.3e}" == "-1.743e-11"
assert f"{WALK[-1]:.3e}" == "1.247e-08" and f"{BOUND[-1]:.3e}" == "1.894e-05"
assert all(abs(p) <= b for p, b in zip(PL, BOUND))
LN = [math.log10(n) for n in N]

ALT = ("A graph with logarithmic scales of the size of the error, from 10 to the -16 to 10 to the -4, against the "
       "number of terms N, from 10 to a million. A dashed line labelled bound rises from about 3 times 10 to the -15 "
       "to about 2 times 10 to the -5. A solid line labelled random walk rises less steeply, to about 10 to the -8. "
       "Filled dots, labelled plain, scatter about the solid line. Hollow dots, labelled Kahan, stay far lower, "
       "reaching about 2 times 10 to the -11 at a million.")


@figure("f5-02-sum-error", size=(FULL, 2.5), aspect="auto", alt=ALT)
def sum_error(c):
    f = ph.Frame(c, (0.8, 6.2), (-16.3, -3.7), box=(0, 0, 3.8, 2.0))
    f.axes("N", "|E|", "", "", xticks=[1, 2, 3, 4, 5, 6],
           xticklabels=["10", "10^2", "10^3", "10^4", "10^5", "10^6"], yticks=[-16, -14, -12, -10, -8, -6, -4],
           yticklabels=["10^{-16}", "10^{-14}", "10^{-12}", "10^{-10}", "10^{-8}", "10^{-6}", "10^{-4}"],
           grid=False, xat=-16.3)
    f.curve((LN, [math.log10(b) for b in BOUND]), color="ink", width=style.CTRL, dash="dashed")
    f.curve((LN, [math.log10(w) for w in WALK]), color="accent", width=style.VECTOR)
    for x, p, k in zip(LN, PL, KA):
        f.point(x, math.log10(abs(p)), r=1.8)
        f.point(x, math.log10(abs(k)), r=1.8, hollow=True)
    c.text(f(LN[12], math.log10(BOUND[12])), "bound", pos="above left")
    c.text(f(LN[15], math.log10(WALK[15])), "random walk", pos="above left", color="accent")
    c.text(f(6.0, math.log10(abs(PL[-1]))), "plain", pos="right")
    c.text(f(6.0, math.log10(abs(KA[-1]))), "Kahan", pos="right")
