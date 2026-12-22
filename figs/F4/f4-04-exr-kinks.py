"""F4, Chapter 4, fig:dlt-exr-kinks. Functions with a kink or a jump, and their derivatives (exr:dlt-kinks).

(a) |x| (ink), its derivative 2 Theta(x) - 1 (accent) and its second derivative 2 delta(x), an arrow of height 2 at
0 (accent), against x from -2 to 2. (b) Theta(x) e^(-x) (ink) and its derivative (accent), -e^(-x) for x > 0 and an
arrow of height 1 at 0 for the delta of the jump. A centred difference of |x| away from 0 agrees with the sign
(asserted), and the integral of -e^(-x) over x > 0 is -1 to 1e-6 (asserted), so the delta of weight 1 makes the
integral of the derivative zero.
"""

import numpy as np
from _f4_04 import running

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

XL = np.linspace(-2, -0.01, 400)
XR = np.linspace(0.01, 2, 400)
for xs in (XL, XR):
    assert np.max(abs(np.gradient(abs(xs), xs) - np.sign(xs))) < 1e-9
XP = np.linspace(0, 30, 300001)
assert abs(running(XP, -np.exp(-XP))[-1] + 1) < 1e-6

ALT = ("(a) Against x from minus 2 to 2: a V-shaped graph of the absolute value, a coloured step that jumps from "
       "minus 1 to 1 at 0, and a coloured arrow of height 2 standing at 0. (b) A graph that is 0 for negative x, "
       "jumps to 1 at 0 and falls away; its derivative, a coloured curve that is minus the falling curve, and an "
       "arrow of height 1 at 0.")


@figure("f4-04-exr-kinks", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def exr_kinks(a, b):
    f = ph.Frame(a, (-2, 2), (-1.3, 2.3), box=(0, 0, 2.3, 1.6))
    f.axes("x", "", xticks=[-2, -1, 0, 1, 2], yticks=[-1, 0, 1, 2], grid=False, xat=-1.3)
    a.path([f(-2, 0.0), f(2, 0.0)], color="muted", width=style.GRID)
    f.curve((np.array([-2.0, 0.0, 2.0]), np.array([2.0, 0.0, 2.0])), color="ink", width=style.CURVE)
    f.curve((np.array([-2.0, 0.0]), np.array([-1.0, -1.0])), color="accent", width=style.CURVE)
    f.curve((np.array([0.0, 2.0]), np.array([1.0, 1.0])), color="accent", width=style.CURVE)
    a.arrow(f(0.0, 0.0), f(0.0, 2.0), color="accent", width=style.VECTOR)
    a.label(f(-1.4, 1.4), "|x|", pos="left", size="small")
    a.label(f(0.0, 2.0), "2\\delta(x)", pos="right", size="small")
    a.caption = "the kink $|x|$"

    g = ph.Frame(b, (-2, 2), (-1.3, 1.3), box=(0, 0, 2.3, 1.6))
    g.axes("x", "", xticks=[-2, -1, 0, 1, 2], yticks=[-1, 0, 1], grid=False, xat=-1.3)
    b.path([g(-2, 0.0), g(2, 0.0)], color="muted", width=style.GRID)
    g.curve((np.array([-2.0, 0.0]), np.array([0.0, 0.0])), color="ink", width=style.CURVE)
    g.curve((XR, np.exp(-XR)), color="ink", width=style.CURVE)
    g.curve((XR, -np.exp(-XR)), color="accent", width=style.CURVE)
    b.arrow(g(0.0, 0.0), g(0.0, 1.0), color="accent", width=style.VECTOR)
    b.label(g(0.6, np.exp(-0.6)), "\\Theta(x)\\,e^{-x}", pos="above right", size="small")
    b.label(g(0.0, 1.0), "\\delta(x)", pos="left", size="small")
    b.caption = "the jump of $\\Theta(x)\\,e^{-x}$"
