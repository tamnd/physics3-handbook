"""F5, Chapter 3, fig:rts-golden. The golden section on the Lennard-Jones potential, and its error against Newton's.

V(r) = 4(r^-12 - r^-6) in units of its depth, r in units of sigma (lj of _f5_03, as LJ in examples/F5/roots).
(a) V on [1, 2]. Below it, the brackets [a, b] of Golden on [1, 2] before each of the first four steps and after the
fourth, from the top down, with ticks at the inner points c and d (golden_steps of _f5_03). (b) |error| against the
number of evaluations. Hollow dots: the midpoint of the bracket after n steps, at n + 2 evaluations (the two inner
points of the start count), for tol 1e-12, 58 steps. Filled dots: Newton on V' from r = 1, the guess after n steps at
2n evaluations (V' and V''); the seventh guess is within one unit in the last place of 2^(1/6) and is left out. The
dotted line is the floor 1.39e-9 of eq:rts-min-floor, the error of the golden section at tol 1e-12 in the Go output.
"""

import math

from _f5_03 import GOLD, GOLD_MIDS, LJ_NEWTON, R_MIN, lj

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

FLOOR = 1.39e-9
GOLD_E = [abs(m - R_MIN) for m in GOLD_MIDS]
NEW_E = [abs(x - R_MIN) for x in LJ_NEWTON[1:7]]
assert len(GOLD_E) == 58 and 1e-10 < min(GOLD_E[40:]) and max(GOLD_E[45:]) < 1e-8 and NEW_E[-1] < 1e-10

ALT = ("Two panels. Left: the graph of V against r from 1 to 2, a curve falling from 0 at r = 1 to a lowest point of "
       "-1 near r = 1.12 and rising toward 0. Below it five horizontal bars, one under the other, each with short "
       "ticks at its ends and at two inner points. The top bar runs from 1 to 2, and each bar below is shorter, the "
       "fifth running from about 1.09 to 1.24. Right: the size of the error on a logarithmic scale, from 10 to the -16 "
       "to 1, against the number of evaluations, from 0 to 60. Hollow dots, labelled golden section, fall along a "
       "straight line from about 0.1 to about 10 to the -9 near 45 evaluations, and then stay between about 10 to "
       "the -10 and 10 to the -8. A dotted horizontal line, labelled floor, is drawn near 10 to the -9. Filled dots, "
       "labelled Newton, at 2, 4, 6, 8, 10 and 12 evaluations, fall slowly and then steeply, to about 10 to the -11 "
       "at 12.")


@figure("f5-03-golden", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def golden(a, b):
    f = ph.Frame(a, (0.92, 2.08), (-2.1, 0.35), box=(0, 0, 2.3, 1.7))
    f.axes("r", "V", "", "", xticks=[1, 1.5, 2], yticks=[-1, 0], grid=False, xat=-2.1, yat=0.92)
    a.segment(f(0.92, 0), f(2.08, 0), color="ink", width=style.CONSTR)
    f.curve(lj, 1.0, 2.0, color="accent", width=style.CURVE)
    for k, (lo, hi, c, d) in enumerate(GOLD[:5]):
        y = -1.3 - 0.17 * k
        a.segment(f(lo, y), f(hi, y), color="ink", width=style.CTRL)
        for x in (lo, hi):
            a.segment(f(x, y - 0.06), f(x, y + 0.06), color="ink", width=style.CTRL)
        for x in (c, d):
            a.segment(f(x, y - 0.045), f(x, y + 0.045), color="accent", width=style.CTRL)
    a.caption = "brackets"
    g = ph.Frame(b, (-2, 62), (-16.5, 0.8), box=(0, 0, 2.3, 1.7))
    g.axes("\\text{evaluations}", "|\\text{error}|", "", "", xticks=[0, 20, 40, 60],
           yticks=[-16, -12, -8, -4, 0], yticklabels=["10^{-16}", "10^{-12}", "10^{-8}", "10^{-4}", "1"],
           grid=False, xat=-16.5, yat=-2)
    b.segment(g(-2, math.log10(FLOOR)), g(62, math.log10(FLOOR)), color="ink", width=style.CONSTR, dash="dotted")
    for n, e in enumerate(GOLD_E, start=1):
        g.point(n + 2, math.log10(e), r=1.4, hollow=True)
    for n, e in enumerate(NEW_E, start=1):
        g.point(2 * n, math.log10(e), r=1.8)
    b.text(g(22, math.log10(GOLD_E[19])), "golden section", pos="above right")
    b.text(g(12, math.log10(NEW_E[5])), "Newton", pos="below")
    b.text(g(61, math.log10(FLOOR)), "floor", pos="below left")
    b.caption = "errors"
