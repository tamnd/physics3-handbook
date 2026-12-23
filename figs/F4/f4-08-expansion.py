"""F4, Chapter 8, fig:stl-expansion. The straight tilt of the chain, f = 1 - u, as a sum of the modes of the chain.

tilt_sum of _f4_08 with the weights C_TILT = 1.10802, -0.13978, ... The height u = x/L up the page. (a) f (accent)
and the sums of one mode (dashed) and two modes (dotted). (b) The errors f - sum for one, two and three modes; at the
lower end they are -0.108, 0.032 and -0.014 (asserted). Mode 2 starts at 0.126 of mode 1 (asserted).
"""

import numpy as np
from _f4_08 import C_TILT, tilt_sum

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

U = np.linspace(0, 1, 801)
ERR = [1 - U - tilt_sum(U, k) for k in (1, 2, 3)]
assert [round(float(e[0]), 3) for e in ERR] == [-0.108, 0.032, -0.014]
assert all(abs(float(e[0])) == max(abs(e)) for e in ERR)
assert round(abs(C_TILT[1] / C_TILT[0]), 3) == 0.126

ALT = ("(a) The straight tilted chain, highlighted, from 1 at the lower end to 0 at the hook, with the height up the "
       "page. The dashed sum of one mode bulges a little past it at the bottom, to 1.108, and the dotted sum of two "
       "modes lies almost on it. (b) The errors of the sums of one, two and three modes, against the height: each "
       "is largest at the lower end, 0.108, 0.032 and 0.014, and wiggles about zero higher up, with one, two and "
       "three wiggles.")


@figure("f4-08-expansion", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def expansion(a, b):
    f = ph.Frame(a, (-0.1, 1.2), (0, 1), box=(0, 0, 1.6, 1.6))
    f.axes("f", "x/L", "", "", xticks=[0, 0.5, 1], yticks=[0, 0.5, 1], grid=False, yat=-0.1)
    f.curve((tilt_sum(U, 1), U), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((tilt_sum(U, 2), U), color="ink", width=style.VECTOR, dash="dotted")
    f.curve((1 - U, U), color="accent", width=style.CURVE)
    a.label(f(float(tilt_sum(0.0, 1)), 0.0), "1.108", pos="above right", size="small", gap=3)
    a.caption = "the sums"

    g = ph.Frame(b, (-0.15, 0.13), (0, 1), box=(0, 0, 1.6, 1.6))
    g.axes("f - \\textstyle\\sum", "x/L", "", "", xticks=[-0.1, 0, 0.1], yticks=[0, 0.5, 1], grid=False,
           yat=-0.15)
    b.path([g(0, 0), g(0, 1)], color="muted", width=style.CTRL, dash="dotted")
    for k, (e, dash) in enumerate(zip(ERR, ("dashed", "dotted", "solid")), 1):
        g.curve((e, U), color="ink", width=style.VECTOR, dash=dash)
        b.label(g(float(e[0]), 0), f"{k}", pos="above left" if e[0] < 0 else "above right", size="small", gap=3)
    b.caption = "the errors"
