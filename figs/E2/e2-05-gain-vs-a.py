"""E2, Chapter 5, fig:opa-gain-vs-a. The closed-loop gain G = A_0 / (1 + A_0 beta_f) of eq:opa-loop with beta_f = 1/11,
against the open-loop gain A_0 on a log scale from 1 to 10^6.

G is half of 1/beta_f = 11 where A_0 beta_f = 1, at A_0 = 11; it is within 1 % of 11 from A_0 = 1100 up (10.89). The
band is the range of the MCP6002, 25 100 to 398 000 [microchip2020mcp6002], where G is 10.9952 to 10.9997.
"""

import math

from _e2_02 import log_ticks
from _e2_05 import A_MIN, A_TYP, noninv

from phb.figlib import figure, style
from phb.figlib import physics as ph

BETA = 1 / 11
assert abs(noninv(11, BETA) - 5.5) < 1e-9 and abs(noninv(1100, BETA) - 10.891) < 0.001
assert abs(1 - noninv(1100, BETA) * BETA - 0.0099) < 0.0001
assert abs(noninv(A_MIN, BETA) - 10.9952) < 0.0001 and abs(noninv(A_TYP, BETA) - 10.9997) < 0.0001

ALT = ("A graph of the closed-loop gain, from 0 to 12, against the open-loop gain on a log scale, from 1 to 1 million. "
       "A dashed line runs across at 11. The curve starts near 1 at the left, rises along an S, passes 5.5 at an "
       "open-loop gain of 11, marked by a dot, and reaches 10.9 at 1100, marked by a second dot. From there it lies "
       "on the dashed line. A shaded band from 25 100 to 398 000, marked MCP6002, covers a part of the flat stretch.")


@figure("e2-05-gain-vs-a", size=(4.6, 2.3), alt=ALT)
def gain_vs_a(c):
    f = ph.Frame(c, (0, 6), (0, 12), box=(0, 0, 3.6, 1.9))
    f.axes("A_0", "G", "", "", xticks=[0, 6], xticklabels=["", ""], yticks=[0, 5.5, 11],
           yticklabels=["0", "5.5", "11"], grid=False)
    log_ticks(c, f, 0, 6, 0, {0: "1", 1: "10", 2: "10^2", 3: "10^3", 4: "10^4", 5: "10^5", 6: "10^6"})
    lo, hi = math.log10(A_MIN), math.log10(A_TYP)
    c.region([f(lo, 0), f(hi, 0), f(hi, 12), f(lo, 12)], color="muted")
    c.text(f((lo + hi) / 2, 7.0), "MCP6002", pos="center", size="footnotesize", color="mutedtext")
    c.path([f(0, 11), f(6, 11)], color="ink", width=style.CTRL, dash="dashed")
    c.label(f(0.15, 11), r"1/\beta_\mathrm{f} = 11", pos="above right", size="footnotesize", gap=2)
    f.curve(lambda x: noninv(10 ** x, BETA), 0, 6, n=300)
    f.point(math.log10(11), 5.5, r=1.8)
    c.label(f(math.log10(11), 5.5), r"A_0\beta_\mathrm{f} = 1", pos="right", size="footnotesize", gap=4, halo=True)
    f.point(math.log10(1100), noninv(1100, BETA), r=1.8)
    c.label(f(math.log10(1100), noninv(1100, BETA)), r"-1\ \%", pos="below right", size="footnotesize", gap=3,
            halo=True)
