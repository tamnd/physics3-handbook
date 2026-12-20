"""M2, Chapter 6, fig:weq-chain-pulse. A pulse after a long run on a coarse chain and on a fine chain.

The chain of _m2_06.chain_pulse: a Gaussian pulse of half-width w, started so that it moves to +x, after it has run the
distance 10 w at the speed v of long waves. On the coarse chain (a = w) the short waves in the pulse lag behind, so
the pulse is lower and trails a row of wiggles. On the fine chain (a = w/4) the pulse is almost the same as the pulse
of the string, y = gauss(x - vt), drawn dashed.
"""

import numpy as np

from _m2_06 import chain_pulse, gauss

from phb.figlib import FULL, figure, style

ALT = ("Two rows. In each row a grey bump on the left is the pulse at the start, and a dashed bump on the right is "
       "where the same pulse is on a string after it has run ten half-widths. Top row, a coarse chain with the spacing "
       "equal to the half-width: the beads after the run form a lower bump that is a little behind the dashed one, "
       "with a train of wiggles behind it. Bottom row, a fine chain with four beads in each half-width: the beads lie "
       "on the dashed bump.")

TRAVEL, ROW = 10.0, 1.7
RUNS = ((1, "a = w"), (4, "a = w/4"))


def runs():
    out = []
    for n, name in RUNS:
        x, y = chain_pulse(n, TRAVEL)
        out.append((x, y, n, name))
    return out


_R = runs()
assert abs(_R[1][1].max() - 1) < 0.03          # the fine chain keeps the pulse
assert _R[0][1].max() < 0.9                     # the coarse chain does not


@figure("m2-06-chain-pulse", size=(FULL, 2.2), alt=ALT)
def chain_pulse_fig(c):
    xs = np.linspace(-3, TRAVEL + 3, 500)
    for i, (x, y, n, name) in enumerate(_R):
        y0 = -i * ROW
        c.segment((-3, y0), (TRAVEL + 3, y0), color="muted", width=style.CONSTR)
        c.path([(u, y0 + float(gauss(u))) for u in xs if u < 3], color="muted", width=1.0)
        c.path([(u, y0 + float(gauss(u - TRAVEL))) for u in xs if u > 2], color="ink", width=style.CTRL,
               dash="dashed")
        keep = (x > -1.5) & (x < TRAVEL + 3)
        if n == 1:
            far = keep & (x > 1.0)
            c.path(list(zip(x[far], y0 + y[far])), color="ink", width=0.6)
            for u, v in zip(x[far], y[far]):
                c.point((u, y0 + v), r=2.2, color="ink")
        else:
            for u, v in zip(x[keep], y[keep]):
                if u > 4.0:
                    c.point((u, y0 + v), r=1.3, color="ink")
        c.label((-3.2, y0 + 0.4), name, pos="left")
    c.arrow((-1.0, 1.2), (1.0, 1.2), color="ink")
    c.label((1.0, 1.2), "v", pos="right")
    c.text((0, -ROW - 0.15), "start", pos="below")
    c.text((TRAVEL, -ROW - 0.15), "after a run of $10w$", pos="below")
