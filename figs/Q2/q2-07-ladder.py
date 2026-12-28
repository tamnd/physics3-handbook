"""Q2, Chapter 7, fig:agm-ladder. The values of L_z for each l, and the length of the arrow.
"""

import math

from phb.figlib import FULL, figure, style

COLS = [i / 2 for i in range(8)]
assert all(l < math.sqrt(l * (l + 1)) for l in COLS[1:])
ALT = ("Eight columns for l from 0 to seven halves, in steps of one half. In each column short level lines stand at a distance "
       "of 1 from each other: one at 0, two at plus and minus one half, three at minus 1, 0 and 1, and so on up to eight. "
       "The columns with half numbers are grey. Two dashed curves above and below, plus and minus the root of l times l "
       "plus 1, lie a little outside the last lines.")


@figure("q2-07-ladder", size=(FULL, 3.1), alt=ALT)
def ladder(c):
    k = 1.15
    c.arrow((-0.6, -4.1 * 0.62), (-0.6, 4.3 * 0.62), color="ink", width=style.AXIS)
    c.label((-0.6, 4.3 * 0.62), r"L_z/\hbar", pos="above", size="footnotesize")
    for m in range(-3, 4):
        c.tick((-0.6, 0.62 * m), (1, 0))
        c.label((-0.6, 0.62 * m), str(m), pos="left", size="footnotesize", gap=3, tick=True)
    for i, l in enumerate(COLS):
        n = int(2 * l)
        for j in range(n + 1):
            y = 0.62 * (-l + j)
            c.segment((k * i - 0.3, y), (k * i + 0.3, y), color="muted" if n % 2 else "accent", width=style.CURVE)
        c.label((k * i, -4.1 * 0.62), rf"\tfrac{{{n}}}{{2}}" if n % 2 else str(n // 2), pos="below", size="footnotesize", gap=3)
    for s in (1, -1):
        c.path([(k * t / 20, 0.62 * s * math.sqrt(t / 40 * (t / 40 + 1))) for t in range(0, 147)], color="ink",
               width=style.CTRL, dash="dashed")
    c.label((-0.6, -4.1 * 0.62), "l", pos="below", size="footnotesize", gap=3)
