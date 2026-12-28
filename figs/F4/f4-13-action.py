"""F4, Chapter 13, fig:var-action. The action of a pendulum on trial motions and on the true motion.

A bob of 0.200 kg on 1.00 m passes the lowest point at t = 0 and is at theta = 0.50 at t1 = 0.40 s.
(a) theta(t) for the trial motions 0.50 t/t1 + a sin(pi t/t1) with a = 0, 0.059 and 0.12 (ink), and the true
motion (accent), which starts at 1.641 rad/s.
(b) The action S(a) of the family for a from -0.04 to 0.16, in mJ s: 30.21 at a = 0, least 26.59 at a = 0.059,
with the action of the true motion, 26.35 mJ s, dashed.
"""

import numpy as np
from _f4_13b import A_BEST, S_BEST, S_STEADY, S_TRUE, T1, TH1, TH_TRUE, T_TRUE, family, family_action

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

AS = (0.0, A_BEST, 0.12)
assert round(family_action(0.12) * 1e3, 2) == 30.53 and round(family_action(-0.04) * 1e3, 2) == 36.79
assert round(family_action(0.16) * 1e3, 2) == 37.35

ALT = ("(a) A graph of the angle against the time, from 0 at t = 0 to 0.50 at 0.40 seconds. Three trial motions "
       "join the two ends: a straight line, a curve a little above it and a curve higher still. The true motion "
       "starts steeply and flattens, close to the middle trial curve. (b) A graph of the action against the "
       "number a of the family: a bowl with its lowest point, 26.59 millijoule seconds, at a = 0.059. A dashed "
       "level line just below it marks the action of the true motion, 26.35.")


@figure("f4-13-action", size=(FULL, 2.4), panels=2, ratios=(1.0, 1.0), share=False, alt=ALT)
def action(a, b):
    f = ph.Frame(a, (0, T1), (0, 0.6), box=(0, 0, 2.4, 2.0))
    f.axes("t", "\\theta", "s", "", xticks=(0, 0.1, 0.2, 0.3, 0.4), yticks=(0, 0.25, 0.5))
    ts = np.linspace(0, T1, 200)
    for av in AS:
        f.curve((ts, family(av, ts)), color="ink", width=style.CTRL)
    a.label(f(0.14, float(family(0.0, 0.14))), "a = 0", pos="below right", gap=3)
    a.label(f(0.16, float(family(0.12, 0.16))), "a = 0.12", pos="above left", gap=2)
    a.path(f.pts([0.33, 0.31], [0.22, float(family(A_BEST, 0.31))]), color="ink", width=style.GRID)
    a.label(f(0.33, 0.22), "a = 0.059", pos="below", gap=2)
    f.curve((T_TRUE, TH_TRUE), color="accent")
    f.point(0, 0, r=2.2)
    f.point(T1, TH1, r=2.2)
    a.caption = "trial motions and the true one"

    g = ph.Frame(b, (-0.04, 0.16), (24, 38), box=(0, 0, 2.4, 2.0))
    g.axes("a", "S", "", "mJ\\,s", xticks=(0, 0.05, 0.1, 0.15), yticks=(26, 30, 34, 38))
    av = np.linspace(-0.04, 0.16, 81)
    g.curve((av, [family_action(x) * 1e3 for x in av]), color="ink")
    b.path(g.pts([-0.04, 0.16], [S_TRUE * 1e3] * 2), color="accent", width=style.CTRL, dash="dashed")
    b.label(g(0.115, S_TRUE * 1e3), "true motion", math=False, pos="below", size="small", gap=3, color="accent")
    g.point(A_BEST, S_BEST * 1e3, r=2.2)
    b.label(g(A_BEST, S_BEST * 1e3), f"{S_BEST * 1e3:.2f}", pos="above", gap=4)
    g.point(0, S_STEADY * 1e3, hollow=True, r=2.2)
    b.label(g(0, S_STEADY * 1e3), f"{S_STEADY * 1e3:.2f}", pos="left", gap=4)
    b.caption = "action of the family"
