"""A1, Chapter 13, fig:exo-velocity-curve. The radial velocity of a star with one planet on a circular orbit,
eq:exo-velocity-curve, over two periods: v = gamma + K sin(2 pi (t - t0) / P).

The curve is drawn in the units of the quantities, with t0 = 0: the time in units of P from 0 to 2, the velocity
in units of K about gamma. The moving figure exo-wobble draws the same curve for the mass and the orbit the reader
sets.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A graph of the radial velocity of a star against time, over two periods. A dashed level line marks the "
       "velocity gamma of the centre of mass. The curve is a sine that starts on that line at the time t0, rises "
       "to gamma plus K, falls to gamma minus K and comes back after one period P, then repeats. A brace marks the "
       "half swing K, and a double arrow marks the period P between two upward crossings of the dashed line.")


@figure("a1-13-velocity-curve", size=(FULL, 2.3), aspect="auto", alt=ALT)
def velocity_curve(c):
    f = ph.Frame(c, (0.0, 2.1), (-1.4, 1.6), box=(0, 0, 10.0, 3.6))
    f.axes("t", r"v_\mathrm{r}", "", "", xticks=[0, 0.5, 1, 1.5, 2],
           xticklabels=[r"t_0", r"t_0 + P/2", r"t_0 + P", r"t_0 + 3P/2", r"t_0 + 2P"],
           yticks=[-1, 0, 1], yticklabels=[r"\gamma - K", r"\gamma", r"\gamma + K"], grid=False)
    c.path([f(0, 0), f(2.1, 0)], color="muted", width=style.CONSTR, dash="dashed")
    f.curve(lambda t: math.sin(2 * math.pi * t), 0, 2.0, color="accent", n=400)
    c.brace(f(0.25, 1.0), f(0.25, 0.0), label="K")
    c.path([f(1.0, 1.32), f(2.0, 1.32)], color="ink", width=style.CTRL, arrow="<->")
    c.label(f(1.5, 1.32), "P", pos="above")
    for x in (1.0, 2.0):
        c.path([f(x, 0), f(x, 1.4)], color="muted", width=style.CONSTR, dash="dotted")
    c.text(f(2.1, 0), "centre of mass", pos="above left", size="footnotesize")
