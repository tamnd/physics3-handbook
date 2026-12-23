"""F4, Chapter 8, fig:stl-pendulum. Three bodies 80 cm long that swing from a hook.

(a) Their shapes at the end of a swing, each drawn with the same swing at the lower end: a bob on a light thread and a
stiff rod (dashed), both straight, and the chain in its first mode, chain(1, u) of _f4_08 (accent). (b) Their periods:
2 pi sqrt(L/g) = 1.794 s for the bob, 2 pi sqrt(2L/(3g)) = 1.465 s for the rod, 1/f1 = 1.492 s for the chain
(asserted).
"""

import math

import numpy as np
from _f4_08 import F_CH, G, L_CH, chain

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

U = np.linspace(0, 1, 401)
T = [2 * math.pi * math.sqrt(L_CH / G), 2 * math.pi * math.sqrt(2 * L_CH / (3 * G)), 1 / F_CH[0]]
assert [round(t, 3) for t in T] == [1.794, 1.465, 1.492]
SW = 0.45

ALT = ("(a) Three bodies hanging from hooks, each pulled aside by the same amount at its lower end: a ball on a "
       "thin straight thread marked bob, a dashed straight rod marked rod, and a highlighted chain marked chain, "
       "which bends most near its lower end. (b) Bars for their periods: 1.794 seconds for the bob, 1.465 for the "
       "rod and 1.492 for the chain.")


@figure("f4-08-pendulum", size=(FULL, 2.0), panels=2, ratios=(2.2, 1.8), share=False, alt=ALT)
def pendulum(a, b):
    for i, word in enumerate(("bob", "rod", "chain")):
        x0 = 0.8 * i
        ph.ceiling(a, x0 - 0.2, x0 + 0.2, 1.6)
        a.path([(x0, 0), (x0, 1.6)], color="muted", width=style.CTRL, dash="dotted")
        if i == 0:
            a.path([(x0, 1.6), (x0 + SW, 0.08)], color="ink", width=style.CTRL)
            ph.ball(a, (x0 + SW, 0.0), r=0.08)
        elif i == 1:
            a.path([(x0, 1.6), (x0 + SW, 0.0)], color="ink", width=2.0, dash="dashed")
        else:
            a.curve([(x0 + SW * float(chain(1, u)), 1.6 * u) for u in U], color="accent", width=style.CURVE)
        a.text((x0 + 0.2, -0.12), word, pos="below", size="small", gap=2)
    a.caption = "the shapes"

    g = ph.Frame(b, (0.4, 3.6), (0, 2.0), box=(0, 0, 1.7, 1.5))
    g.axes("", "T", "", "s", xticks=[], yticks=[0, 0.5, 1, 1.5, 2], grid=False)
    for i, (t, word) in enumerate(zip(T, ("bob", "rod", "chain")), 1):
        color = "accent" if i == 3 else "muted"
        b.polygon([g(i - 0.3, 0), g(i + 0.3, 0), g(i + 0.3, t), g(i - 0.3, t)], fill=color, color=color,
                  width=style.CTRL)
        b.label(g(i, t), f"{t:.3f}", pos="above", size="small", gap=2)
        b.text(g(i, 0), word, pos="below", size="small", gap=3)
    b.caption = "the periods"
