"""Q2, Chapter 2, fig:sst-doubled. The lowest state of a box of the width a in a box of the width 2a: the wave function
right after the jump, the levels of both boxes, and |c_n|^2 (ex:sst-doubled, asserted).
"""

import math
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_02 import box  # noqa: E402

AMP = [2 ** -0.5 if n == 2 else 4 * 2 ** 0.5 * math.sin(n * math.pi / 2) / (math.pi * (4 - n * n)) for n in range(1, 7)]
P = [c * c if abs(c) > 1e-9 else 0.0 for c in AMP]
assert [f"{p:.3f}" for p in P] == ["0.360", "0.500", "0.130", "0.000", "0.007", "0.000"]
ALT = ("Three panels. Panel a: a box from 0 to 2a. The solid curve is half a wave from 0 to a and zero from a to 2a. "
       "The dashed curve is half a wave from 0 to 2a, lower and wider. Panel b: two columns of levels. The old box "
       "has levels at 1, 4 and 9 times the lowest energy. The new box has them at one quarter, 1, 9 quarters, 4, 25 "
       "quarters and 9. The levels at 1, 4 and 9 join across the two columns. Panel c: bars of the probabilities, "
       "0.36 for n = 1, 0.50 for 2, 0.13 for 3, nothing for 4, a trace for 5 and nothing for 6.")


@figure("q2-02-doubled", size=(FULL, 2.2), panels=3, share=True, alt=ALT)
def doubled(a, b, d):
    g = ph.Frame(a, (0, 2), (0, 1.7), box=(0, 0, 3.9, 3.0))
    g.axes("x", r"\Psi", "", "", xticks=[], yticks=[], over=(0.12, 0.05))
    a.segment(g(2, 0), g(2, 1.7), color="ink", width=style.VECTOR)
    a.segment(g(1, 0), g(1, 1.7), color="muted", width=style.CTRL, dash="dotted")
    g.curve(lambda x: box(1, x, 2), n=121, color="ink", dash="dashed", width=style.VECTOR)
    g.curve(lambda x: box(1, x), n=241, color="accent")
    for x, name in ((0, "0"), (1, "a"), (2, "2a")):
        a.label(g(x, 0), name, pos="below", size="footnotesize")
    g = ph.Frame(b, (0, 3), (0, 9.6), box=(0, 0, 3.3, 3.0))
    for n in range(1, 7):
        e = n * n / 4
        old = n % 2 == 0
        b.segment(g(1.7, e), g(2.7, e), color="accent" if old else "ink", width=style.CURVE)
        if old:
            b.segment(g(0.3, e), g(1.3, e), color="accent", width=style.CURVE)
            b.segment(g(1.3, e), g(1.7, e), color="muted", width=style.CTRL, dash="dotted")
            b.label(g(0.3, e), ["E_1", "4E_1", "9E_1"][n // 2 - 1], pos="left", size="footnotesize", gap=3)
    b.text(g(0.8, 0), "old", pos="below", size="footnotesize", gap=3)
    b.text(g(2.2, 0), "new", pos="below", size="footnotesize", gap=3)
    g = ph.Frame(d, (0, 6.8), (0, 0.58), box=(0, 0, 3.7, 3.0))
    g.axes("n", r"|c_n|^2", "", "", xticks=[1, 2, 3, 4, 5, 6], yticks=[0, 0.2, 0.4], over=(0.08, 0.05))
    for n, p in enumerate(P, 1):
        if p:
            d.polygon([g(n - 0.3, 0), g(n + 0.3, 0), g(n + 0.3, p), g(n - 0.3, p)], fill="accent!50",
                      color="accent", width=style.AXIS)
