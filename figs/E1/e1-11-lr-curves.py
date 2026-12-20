"""E1, Chapter 11, fig:lac-lr-curves. (a) The rise of the current, I = I_f (1 - exp(-t/tau)), after the switch of
fig:lac-lr-circuit goes to position 1. The tangent at t = 0 reaches I_f at t = tau. The dots: 63.2 percent at tau and
90 percent at tau ln 10 = 2.30 tau. (b) The fall, I = I_0 exp(-t/tau), after the switch goes to position 2, with its
tangent and 36.8 percent at tau."""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T90 = math.log(10)
assert round(1 - math.exp(-1), 3) == 0.632 and round(T90, 2) == 2.30 and round(math.exp(-1), 3) == 0.368

ALT = ("Two graphs against t over tau from 0 to 5. In the first, the current over its final value rises from 0 and "
       "bends over toward 1. A dashed tangent from the origin reaches 1 at t equal to tau. Dots mark 0.632 at tau and "
       "0.9 at 2.30 tau. In the second, the current over its first value falls from 1 toward 0, with a dashed tangent "
       "that reaches 0 at tau and a dot at 0.368.")


@figure("e1-11-lr-curves", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def lr_curves(a, b):
    f = ph.Frame(a, (0, 5), (0, 1.1), box=(0, 0, 3.0, 2.2))
    f.axes("t/\\tau", "I/I_\\mathrm{f}", xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 0.5, 1])
    a.segment(f(0, 1), f(5, 1), color="muted", width=style.CONSTR, dash="dashed")
    a.segment(f(0, 0), f(1.0, 1.0), color="ink", width=style.CTRL, dash="dashed")
    f.curve(lambda t: 1 - math.exp(-t), color="accent")
    f.point(1, 1 - math.exp(-1), "0.632", pos="below right", r=2.2)
    f.point(T90, 0.9, "0.900", pos="below right", r=2.2)
    a.caption = "the switch in position 1"

    g = ph.Frame(b, (0, 5), (0, 1.1), box=(0, 0, 3.0, 2.2))
    g.axes("t/\\tau", "I/I_0", xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 0.5, 1])
    b.segment(g(0, 1), g(1.0, 0), color="ink", width=style.CTRL, dash="dashed")
    g.curve(lambda t: math.exp(-t), color="accent")
    g.point(1, math.exp(-1), "0.368", pos="above right", r=2.2)
    b.caption = "the switch in position 2"
