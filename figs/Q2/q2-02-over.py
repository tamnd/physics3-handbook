"""Q2, Chapter 2, fig:sst-over. The density of an electron that starts in the left well as (psi_e + psi_o)/sqrt(2),
for a barrier of 0.1 nm, at 0, 1/4, 1/2 and 1 of the time of eq:sst-over, 13.3 fs (asserted in _q2_02b.py). The odd
state has the sign that puts the electron on the left at the start.
"""

import math
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_02b import PAIRS  # noqa: E402

P = PAIRS[0.1]
XS = [-0.85 + 1.7 * i / 300 for i in range(301)]
STATES = [(P.psi(x), -P.psi(x, True)) for x in XS]
WORDS = [r"$t = 0$", r"$t = \tfrac14 t_\mathrm{over}$", r"$t = \tfrac12 t_\mathrm{over}$", r"$t = t_\mathrm{over}$"]
ALT = ("Four panels with the density in two wells side by side. At first there is one hump, in the left well. "
       "After a quarter of the time a small hump has appeared on the right, and the left one is lower. After "
       "half of the time both are equal. At the end the whole hump is in the right well.")


@figure("q2-02-over", size=(FULL, 1.7), panels=4, share=True, alt=ALT)
def over(*panels):
    for k, (c, t) in enumerate(zip(panels, (0, 0.25, 0.5, 1))):
        g = ph.Frame(c, (-0.85, 0.85), (0, 4.0), box=(0, 0, 2.9, 2.5))
        for x0, x1 in ((-0.85, -0.55), (-0.05, 0.05), (0.55, 0.85)):
            c.region([g(x0, 0), g(x1, 0), g(x1, 4.0), g(x0, 4.0)], color="muted", k=0.8)
        ys = [(e * e + o * o) / 2 + e * o * math.cos(math.pi * t) for e, o in STATES]
        assert max(ys) < 4.0
        c.region([g(-0.85, 0)] + [g(x, y) for x, y in zip(XS, ys)] + [g(0.85, 0)], color="accent", k=0.6)
        g.axes("x", r"|\Psi|^2" if k == 0 else "", "", "", xticks=[], yticks=[], over=(0.13, 0.05))
        g.curve((XS, ys), color="accent")
        c.caption = WORDS[k]
