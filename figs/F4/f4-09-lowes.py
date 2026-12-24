"""F4, Chapter 9, fig:lgd-lowes. The power of the field of the Earth in each degree, eq:lgd-lowes, for 2025.

R_n = (n + 1) sum over m of (g_nm^2 + h_nm^2) from coefficients() of _f4_09 (data set igrf14), n = 1 to 13, on a log
scale (log10 of nT^2). (a) At the ground, r = a = 6371.2 km: from 1.768e9 nT^2 for the dipole, 92.9 % of the sum, to
127.5 nT^2 for n = 13, nearly a straight line from n = 2 on (asserted). (b) At the top of the core, r = c = 3485 km,
each R_n times (a/c)^(2n + 4): from n = 2 to 13 they lie between 4.5e9 and 1.6e10 nT^2, within a factor of 4
(asserted), while the dipole stands out at 6.6e10. Dots, the dipole in accent; thin lines join them.
"""

import math

from _f4_09 import A_REF, coefficients

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

G, H = coefficients("2025.0")
NS = list(range(1, 14))
R = [(n + 1) * sum(G[(n, m)] ** 2 + H[(n, m)] ** 2 for m in range(n + 1)) for n in NS]
CORE = 3485.0
RC = [r * (A_REF / CORE) ** (2 * n + 4) for n, r in zip(NS, R)]
assert f"{R[0]:.4g}" == "1.768e+09" and round(R[-1], 1) == 127.5 and round(100 * R[0] / sum(R), 1) == 92.9
assert 4.4e9 < min(RC[1:]) < 4.5e9 and 1.6e10 < max(RC[1:]) < 1.65e10 and max(RC[1:]) / min(RC[1:]) < 4
assert round(RC[0] / 1e10, 1) == 6.6
LR, LC = [math.log10(v) for v in R], [math.log10(v) for v in RC]

ALT = ("Two plots of the power of the Earth's field in each degree n from 1 to 13, on a logarithmic scale. (a) At "
       "the ground: the highlighted dipole is near 2 times 10 to the 9 nanotesla squared, and the higher degrees fall "
       "almost on a straight line down to about 100 at n = 13. (b) The same powers carried down to the top of the "
       "core: from n = 2 on the dots lie in a level band between about 5 times 10 to the 9 and 2 times 10 to the "
       "10, and only the dipole stands above it.")


def plot(c, logs, lo, hi, ticks):
    f = ph.Frame(c, (0, 14), (lo, hi), box=(0, 0, 2.0, 1.6))
    f.axes("n", "R_n", "", "\\mathrm{nT}^2", xticks=[1, 5, 9, 13], yticks=ticks,
           yticklabels=[f"10^{{{t}}}" for t in ticks], grid=False)
    f.curve((NS, logs), color="ink", width=style.CONSTR)
    for n, v in zip(NS, logs):
        c.point(f(n, v), color="accent" if n == 1 else "ink", r=1.7 if n == 1 else 1.4)
    return f


@figure("f4-09-lowes", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def lowes(a, b):
    plot(a, LR, 1.5, 10, [2, 4, 6, 8, 10])
    a.caption = "at the ground"
    plot(b, LC, 9, 11, [9, 10, 11])
    b.caption = "at the top of the core"
