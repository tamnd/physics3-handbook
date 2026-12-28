"""Q2, Chapter 2, fig:sst-pair. The even and the odd state of the lowest pair of two wells of 0.5 nm and 10 eV with a
barrier of 0.3, 0.2 and 0.1 nm (tbl:sst-splitting, asserted in _q2_02b.py).
"""

import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_02b import PAIRS  # noqa: E402

ALT = ("Three panels with two grey-edged wells each and a barrier between them that gets narrower from panel to "
       "panel. The solid curve has two bumps above the axis. The dashed curve has the same bump on the right and "
       "an equal one below the axis on the left. Between the bumps the solid curve sinks nearly to zero in panel "
       "a, to a third of its height in panel b and to two thirds in panel c. The dashed curve passes through "
       "zero.")


@figure("q2-02-pair", size=(FULL, 2.0), panels=3, share=True, alt=ALT)
def pair(*panels):
    for c, b in zip(panels, (0.3, 0.2, 0.1)):
        p, w = PAIRS[b], b / 2 + 0.5
        g = ph.Frame(c, (-1.0, 1.0), (-1.7, 1.7), box=(0, 0, 3.8, 2.8))
        for x0, x1 in ((-1.0, -w), (-b / 2, b / 2), (w, 1.0)):
            c.region([g(x0, -1.7), g(x1, -1.7), g(x1, 1.7), g(x0, 1.7)], color="muted", k=0.8)
        c.arrow(g(-1.0, 0), g(1.0, 0) + (0.15, 0), color="ink", width=style.AXIS)
        c.label(g(1.0, 0) + (0.15, 0), "x", pos="right", gap=3)
        g.curve(lambda x, p=p: p.psi(x), n=400, color="accent")
        g.curve(lambda x, p=p: p.psi(x, True), n=400, color="ink", dash="dashed", width=style.VECTOR)
        c.caption = f"${b}\\,\\mathrm{{nm}}$"
