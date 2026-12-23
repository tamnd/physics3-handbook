"""F4, Chapter 8, fig:stl-opening. A light chain 80 cm long hanging from a hook, in its first two modes.

chain(n, u) of _f4_08: S(lam_n L u) with u = x/L from the lower end, 1 at the lower end. (a) Mode 1 at 0.670 Hz at
its two extremes (accent). (b) Mode 2 at 1.538 Hz, with the still point 15.18 cm above the lower end (asserted in
_f4_08) and the ratio f2/f1 = 2.295 (asserted). The swing is drawn much larger than in life.
"""

import numpy as np
from _f4_08 import F_CH, L_CH, Z, chain, up_axis

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

U = np.linspace(0.0, 1.0, 401)
NODE = 100 * L_CH * Z[0] / Z[1]
assert round(F_CH[1] / F_CH[0], 3) == 2.295 and round(NODE, 1) == 15.2

ALT = ("Two drawings of a chain hanging from a hook, with the height above its lower end from 0 to 80 centimetres "
       "up the page. (a) The first mode: two highlighted curves, mirror images about the straight hanging line, "
       "that leave the hook together and spread apart toward the bottom, where the lower end swings most; marked "
       "0.670 hertz. (b) The second mode, marked 1.538 hertz: the two curves cross the hanging line at a still point "
       "15.2 centimetres above the lower end, swinging one way above it and the other way below it.")


def chain_panel(c, n, freq):
    f = ph.Frame(c, (-1.25, 1.25), (0, 80), box=(0, 0, 1.5, 2.0))
    ph.ceiling(c, f(-0.5, 80)[0], f(0.5, 80)[0], f(0, 80)[1])
    c.path([f(0, 0), f(0, 80)], color="muted", width=style.CTRL, dash="dotted")
    for s in (1, -1):
        f.curve((s * chain(n, U), 80 * U), color="accent", width=style.CURVE)
    up_axis(c, f, -1.25, [0, 20, 40, 60, 80])
    c.label(f(0, 0), freq, pos="below", size="small", gap=4)
    return f


@figure("f4-08-opening", size=(FULL, 2.4), panels=2, share=True, alt=ALT)
def opening(a, b):
    chain_panel(a, 1, "0.670\\,\\mathrm{Hz}")
    a.caption = "mode 1"
    f = chain_panel(b, 2, "1.538\\,\\mathrm{Hz}")
    f.point(0, NODE, r=2.0)
    b.text(f(0.12, NODE), "still point", pos="right", size="small", gap=3)
    b.caption = "mode 2"
