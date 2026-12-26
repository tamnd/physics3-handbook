"""Q2, Chapter 2, fig:sst-tent. A tent over a box and its first terms, c_n = 4 sqrt(6) sin(n pi/2)/(pi^2 n^2), with the
squares of the amplitudes on a logarithmic scale (ex:sst-tent, asserted).
"""

import math
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_02 import box  # noqa: E402

ALT = ("Three panels. Panels a and b show a dashed tent over the box from 0 to a. In panel a the solid curve is half "
       "a wave, a little lower than the top of the tent and a little outside its sides. In panel b, with the third "
       "state added, the solid curve follows the tent and is round only at the top. Panel c: four bars for n = 1, 3, "
       "5 and 7 on a scale from 0.0001 to 1. They fall from 0.99 to 0.012, 0.0016 and 0.0004.")
AMP = {n: 4 * math.sqrt(6) / (math.pi * n) ** 2 * math.sin(n * math.pi / 2) for n in (1, 3, 5, 7)}
assert [f"{c * c:.4f}" for c in AMP.values()] == ["0.9855", "0.0122", "0.0016", "0.0004"]


@figure("q2-02-tent", size=(FULL, 2.0), panels=3, share=True, alt=ALT)
def tent(a, b, d):
    for c, ns in ((a, (1,)), (b, (1, 3))):
        g = ph.Frame(c, (0, 1), (0, 2.0), box=(0, 0, 3.8, 2.8))
        g.axes("x", r"\Psi", "", "", xticks=[], yticks=[], over=(0.12, 0.05))
        c.segment(g(1, 0), g(1, 2.0), color="ink", width=style.AXIS)
        c.path([g(0, 0), g(0.5, math.sqrt(3)), g(1, 0)], color="ink", dash="dashed", width=style.VECTOR)
        g.curve(lambda x, ns=ns: sum(AMP[n] * box(n, x) for n in ns), n=161, color="accent")
        c.label(g(0, 0), "0", pos="below", size="footnotesize")
        c.label(g(1, 0), "a", pos="below", size="footnotesize")
    g = ph.Frame(d, (0, 8), (-4, 0.3), box=(0, 0, 3.8, 2.8))
    g.axes("n", r"|c_n|^2", "", "", xticks=[1, 3, 5, 7], yticks=[], over=(0.08, 0.05))
    for k, name in ((0, "1"), (-1, "0.1"), (-2, "0.01"), (-3, "0.001"), (-4, "0.0001")):
        d.label(g(0, k), name, pos="left", size="footnotesize", gap=4)
        d.segment(g(0, k), g(8, k), color="muted", width=style.GRID)
    for n, amp in AMP.items():
        y = math.log10(amp * amp)
        d.polygon([g(n - 0.3, -4), g(n + 0.3, -4), g(n + 0.3, y), g(n - 0.3, y)], fill="accent!50", color="accent",
                  width=style.AXIS)
    a.caption, b.caption, d.caption = "one term", "two terms", "the probabilities"
