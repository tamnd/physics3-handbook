"""Q2, Chapter 2, fig:sst-ex-vee. The well U = F|x| with F = 10 eV/nm and its first three states at the heights of
their energies, 1.591, 3.652 and 5.073 eV (exr:sst-grid-test, asserted).
"""

import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_02 import grid, level  # noqa: E402

XS = grid(-1.5, 1.5, 1200)
STATES = [level(lambda x: 10 * abs(x), n, XS, hi=9) for n in (1, 2, 3)]
assert [f"{e:.2f}" for e, _ in STATES] == ["1.59", "3.65", "5.07"]
ALT = ("A potential in the form of the letter V, with its tip at zero and straight sides that reach 8 "
       "electronvolts at 0.8 nanometres on both sides. Three waves stand in it at the heights 1.59, 3.65 and "
       "5.07 electronvolts, with one, two and three bumps.")


@figure("q2-02-ex-vee", size=(WIDE, 2.6), alt=ALT)
def ex_vee(c):
    g = ph.Frame(c, (-0.8, 0.8), (0, 8), box=(0, 0, 7.4, 4.4))
    g.axes("x", "E", "nm", "eV", xticks=[-0.8, -0.4, 0, 0.4, 0.8], yticks=[0, 2, 4, 6, 8], over=(0.2, 0.1))
    c.path([g(-0.8, 8), g(0, 0), g(0.8, 8)], color="ink", width=style.CURVE)
    for n, (e, ys) in enumerate(STATES, 1):
        c.segment(g(-0.8, e), g(0.8, e), color="muted", width=style.CTRL, dash="dashed")
        pts = [(x, e + 0.45 * y) for x, y in zip(XS, ys) if abs(x) <= 0.8]
        g.curve(([p[0] for p in pts], [p[1] for p in pts]), color="accent")
        c.label(g(0.8, e), f"E_{n}", pos="right", size="footnotesize", gap=4)
