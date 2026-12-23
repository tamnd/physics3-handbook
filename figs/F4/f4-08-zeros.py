"""F4, Chapter 8, fig:stl-zeros. The first four modes of a hanging chain 80 cm long, the height up the page.

chain(n, u) of _f4_08. Mode 1 (accent) has no zero inside; modes 2, 3 and 4 have one, two and three, at
x = L z_k/z_n: 15.18 cm; 6.18 and 32.55 cm; 3.33, 17.53 and 43.09 cm (asserted). Thin dotted lines carry the zeros of
each mode across to the next, to show that the zeros interlace (asserted).
"""

import numpy as np
from _f4_08 import L_CH, Z, chain, up_axis

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

U = np.linspace(0, 1, 801)
NODES = [[100 * L_CH * Z[k] / Z[n - 1] for k in range(n - 1)] for n in range(1, 5)]
assert [[round(v, 2) for v in z] for z in NODES[1:]] == [[15.18], [6.18, 32.55], [3.33, 17.53, 43.09]]
for n in range(1, 3):
    edges = [0.0] + NODES[n] + [80.0]
    assert all(edges[i] < NODES[n - 1][i] < edges[i + 1] for i in range(n))

ALT = ("Four narrow graphs side by side of a chain 80 centimetres long hanging from a ceiling, with the height above "
       "the lower end up the page, marked n = 1 to 4. Mode 1 is highlighted and leans to one side without crossing "
       "the hanging line. Modes 2, 3 and 4 cross it once, twice and three times, at dots, and the crossings crowd "
       "toward the lower end. Thin dotted lines carry each crossing across to the next graph, where it falls between "
       "two crossings of the next mode.")


@figure("f4-08-zeros", size=(FULL, 2.4), alt=ALT)
def zeros(c):
    frames = [ph.Frame(c, (-1.15, 1.15), (0, 80), box=(1.25 * i, 0, 1.25 * i + 1.0, 2.0)) for i in range(4)]
    for n, f in enumerate(frames, 1):
        ph.ceiling(c, f(-0.45, 80)[0], f(0.45, 80)[0], f(0, 80)[1])
        c.path([f(0, 0), f(0, 80)], color="muted", width=style.CTRL, dash="dotted")
        y = chain(n, U)
        f.curve((y / np.max(np.abs(y)), 80 * U), color="accent" if n == 1 else "ink",
                width=style.CURVE if n == 1 else style.VECTOR)
        for h in NODES[n - 1]:
            f.point(0, h, r=2.0)
            if n < 4:
                c.path([f(0, h), frames[n](0, h)], color="muted", width=style.CTRL, dash="dotted")
        c.label(f(0, 0), f"n = {n}", pos="below", size="small", gap=4)
    up_axis(c, frames[0], -1.4, [0, 20, 40, 60, 80])
