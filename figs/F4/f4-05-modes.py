"""F4, Chapter 5, fig:lpl-modes. Each pole is a mode.

(a) The s plane with six poles or pairs (accent crosses), numbered: 1 at -1, 2 at 0, 3 at 0.3, 4 at -0.3 +- 2i,
5 at +-2i and 6 at 0.15 +- 2i. The real axis is drawn KX = 4 times longer per unit than the imaginary axis, so that
the poles near the imaginary axis keep apart; the tick at -1 says so. (b) Six small graphs over 0 <= t <= 10 of the
mode that each gives: e^(-t), 1, e^(0.3t), e^(-0.3t) cos 2t, cos 2t and e^(0.15t) cos 2t, each scaled to fit its box
(the growing ones reach e^3 = 20.09 at t = 10 and about 4.1 near t = 3 pi, under the envelope e^1.5 = 4.48;
asserted).
"""

import math

import numpy as np
from _f4_05 import cross, splane

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

POLES = [(-1.0, 0.0), (0.0, 0.0), (0.3, 0.0), (-0.3, 2.0), (0.0, 2.0), (0.15, 2.0)]
T = np.linspace(0, 10, 501)
MODES = [np.exp(s * T) * np.cos(w * T) for s, w in POLES]
assert abs(MODES[2][-1] - math.exp(3)) < 1e-9 and 4.0 < MODES[5].max() < math.exp(1.5)
KX = 4.0                                          # the stretch of the real axis in panel (a)

ALT = ("(a) A plane with the axes Re s and Im s, the real axis stretched, and numbered crosses: 1 on the real "
       "axis left of 0, 2 at 0, 3 on the real axis a little right of 0, and the pairs 4, 5 and 6 high above and "
       "below the axis, 4 to the left of the vertical axis, 5 on it and 6 to the right. (b) Six small graphs of the "
       "modes. 1 decays; 2 stays flat; 3 grows; 4 oscillates and decays; 5 oscillates with a constant size; 6 "
       "oscillates and grows.")


@figure("f4-05-modes", size=(FULL, 2.3), panels=2, ratios=(0.85, 1.6), share=False, alt=ALT)
def modes(a, b):
    a.view(-5.0, 3.6, -3.0, 3.3)
    splane(a, -4.6, 1.8, -2.2, 2.2, xticks=[-KX], yticks=[-2, 2], xticklabels=["-1"], yticklabels=["", ""],
           zero="")
    for k, (s, w) in enumerate(POLES):
        ys = (w, -w) if w else (0.0,)
        for y in ys:
            cross(a, (KX * s, y), 0.15)
        pos = "below" if w else ("below right" if s == 0 else "above")
        a.label((KX * s, -w), str(k + 1), pos=pos, size="small", gap=5)
    a.caption = "the poles"

    for k in range(6):
        col, row = k % 3, k // 3
        x0, y0 = col * 1.25, (1 - row) * 1.05
        m = MODES[k]
        top = max(1.0, float(np.abs(m).max()))
        f = ph.Frame(b, (0, 10), (-top, top), box=(x0, y0, x0 + 1.0, y0 + 0.75))
        b.path([f(0, 0), f(10, 0)], color="muted", width=style.AXIS)
        b.path([f(0, -top), f(0, top)], color="muted", width=style.AXIS)
        f.curve((T, m), color="accent", width=style.VECTOR)
        b.label(f(0, top), str(k + 1), pos="left", size="small", gap=4)
    b.caption = "the modes"
