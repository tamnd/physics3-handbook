"""Q2, Chapter 1, fig:wfn-hill. An electron packet of 1.0 eV with the width 1.5 nm meets a thin hill of 1.2 eV,
exp(-x^2/(2 w^2)) with w = 0.15 nm, computed by cross() of _q2_01b. (a) The density at 0 and at 30 fs. (b) The mean place,
and the path of a ball of the same energy, which turns back at the hill. Asserted: half of the packet passes, and the
mean stays within 0.3 nm of the hill after 20 fs.
"""

import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_01b import V, cross  # noqa: E402

ALT = ("Two panels. Panel a: a density over x. A dashed bell near minus 9 nanometres is the packet at the start. A solid "
       "curve has two bells, one near minus 8 and one near plus 8.5 nanometres, each about half as high. Between them "
       "stands a thin grey hill at 0. Panel b: the mean place against the time from 0 to 30 femtoseconds. The solid "
       "curve rises in a straight line from minus 9, bends near 15 femtoseconds and stays at 0. A dashed line rises "
       "with it and turns back at the hill, down to minus 9.")
XS, D0, D1, MEANS, RIGHT = cross(1.2, 0.15)
assert 0.49 < RIGHT < 0.51, RIGHT
assert all(abs(m) < 0.3 for t, m in MEANS if t >= 20)
T0 = 9 / V


@figure("q2-01-hill", size=(FULL, 2.5), panels=2, share=True, alt=ALT)
def hill(a, b):
    g = ph.Frame(a, (-15, 15), (0, 0.3), box=(0, 0, 5.3, 3.0))
    a.polygon([g(-0.45, 0), g(-0.2, 0.05), g(0, 0.15), g(0.2, 0.05), g(0.45, 0)], fill="muted!50", color="muted")
    a.label(g(0, 0.15), "U", pos="above", color="muted", gap=2)
    g.axes("x", r"|\Psi|^2", "nm", "", xticks=[-10, 0, 10], yticks=[], over=(0.05, 0.08))
    g.curve(([x for x in XS if -15 <= x <= 15], [d for x, d in zip(XS, D0) if -15 <= x <= 15]), color="ink",
            dash="dashed", width=style.CURVE)
    g.curve(([x for x in XS if -15 <= x <= 15], [d for x, d in zip(XS, D1) if -15 <= x <= 15]), color="accent",
            width=style.VECTOR)
    a.label(g(-7.4, 0.24), r"t = 0", pos="right", size="footnotesize", gap=2)
    a.label(g(8.5, 0.11), r"\qty{30}{fs}", pos="above", color="accent", size="footnotesize", gap=2)
    h = ph.Frame(b, (0, 31), (-11, 4), box=(0, 0, 5.0, 3.0))
    h.axes("t", r"\langle x \rangle", "fs", "nm", xticks=[0, 10, 20, 30], yticks=[-10, -5, 0], over=(0.05, 0.08))
    h.curve(([0, T0, 30], [-9, 0, -(30 - T0) * V]), color="series2", dash="dashed", width=style.CURVE)
    h.curve(([t for t, _ in MEANS], [m for _, m in MEANS]), color="accent", width=style.VECTOR)
    b.label(h(29, 0.2), r"\langle x \rangle", pos="above", color="accent", gap=3)
    b.text(h(21, -5), "ball", pos="right", color="series2", size="footnotesize", gap=5)
