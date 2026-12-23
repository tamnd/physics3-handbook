"""A1, Chapter 10, fig:mwy-exr-trumpler (exr:mwy-trumpler-sizes). Trumpler's test, with model clusters and not
measurements: the diameter D' = theta d' of each cluster against its distance d' from the distance modulus with the
dust left out.

Each of the 40 model clusters has the true diameter 4 pc times a scatter of 10 percent (log-normal, seed 10), and a true
distance d spread evenly from 0.3 to 2.8 kpc. The dust takes k = 0.70 mag/kpc (about Trumpler's 0.67, trumpler1930),
so the cluster looks A = k d magnitudes fainter, and the distance modulus with no dust term gives d' = d 10^(k d / 5).
The angle theta = D / d is not changed by the dust, so D' = theta d' = D 10^(k d / 5). For D = 4 pc and d' = 4 kpc
this law gives d = 2.06 kpc and D' = 7.8 pc, so A = 1.44 mag and k = 0.70 mag/kpc,
the answer of the problem.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

K = 0.70          # mag/kpc
D_TRUE = 4.0      # pc
RNG = np.random.default_rng(10)
DIST = np.linspace(0.3, 2.8, 40)
DIAM = D_TRUE * np.exp(RNG.normal(0.0, 0.10, DIST.size))
DP = DIST * 10 ** (K * DIST / 5)
DIAMP = DIAM * 10 ** (K * DIST / 5)


def true_d(dp: float) -> float:
    """The true distance d (kpc) whose distance without the dust is dp, by bisection."""
    lo, hi = 0.0, dp
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if mid * 10 ** (K * mid / 5) < dp else (lo, mid)
    return 0.5 * (lo + hi)


D4 = true_d(4.0)
assert abs(D4 - 2.06) < 0.005 and abs(D_TRUE * 4.0 / D4 - 7.8) < 0.05
assert abs(5 * math.log10(4.0 / D4) / D4 - K) < 1e-9
assert DP.max() < 7.0 and DIAMP.max() < 14.0 and DIAMP.min() > 3.0

ALT = ("A graph of 40 model clusters, not measurements. The horizontal axis is the distance with the dust left out, "
       "from 0 to 7 kiloparsecs; the vertical axis is the diameter worked out from that distance, from 0 to 14 "
       "parsecs. A dashed horizontal line marks the true diameter of 4 parsecs. The dots start near 4 parsecs for "
       "the near clusters and rise, steeply at first and then more slowly, to about 10 parsecs near 7 kiloparsecs.")


@figure("a1-10-exr-trumpler", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def exr_trumpler(c):
    f = ph.Frame(c, (0, 7), (0, 14), box=(0.0, 0.0, 3.6, 2.0))
    f.axes("d'", "D'", r"\mathrm{kpc}", r"\mathrm{pc}", xticks=[0, 1, 2, 3, 4, 5, 6, 7],
           yticks=[0, 2, 4, 6, 8, 10, 12, 14], grid=True, over=(0.15, 0.12))
    f.curve(lambda x: D_TRUE, 0, 7, color="muted", width=style.CONSTR, dash="dashed")
    c.text(f(7, D_TRUE), "true diameter", pos="above left", gap=2, color="muted", size="small")
    for x, y in zip(DP, DIAMP):
        c.point(f(x, y), color="ink", r=1.0)
    c.text(f(0.2, 13.0), "model clusters", pos="right", gap=0, size="small")
