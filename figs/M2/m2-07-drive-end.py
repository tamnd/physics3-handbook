"""M2, Chapter 7, fig:trw-drive-end. Driving a long string at its end.

(a) A light ring on a smooth pole holds the end of a long string; a hand moves the ring up and down with the
velocity w(t), and the wave y = f(t - x/v) runs away to +x. To keep the ring moving, the hand pushes with the
force F = Z w along y (eq:trw-impedance). (b) The force against the velocity at the end: a straight line through the
origin with the slope Z, the same law as a dashpot. The string takes the work away instead of turning it into heat.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("(a) A vertical pole on the left with a small ring on it, the end of a long string. The hand is making "
       "a pulse: the string near the ring is high and slopes down to the right. An arrow on the ring shows the "
       "force of the hand, up, and a second arrow shows the velocity of the ring, up. (b) A graph of the force "
       "against the velocity of the end: a straight line through the origin with the slope Z.")


@figure("m2-07-drive-end", size=(FULL, 1.9), panels=2, ratios=(1.4, 1.0), share=False, alt=ALT)
def drive(a, b):
    a.segment((0, -0.7), (0, 0.9), color="ink", width=1.6)
    xs = np.linspace(0, 3.2, 300)
    ys = 0.5 * np.exp(-((xs + 0.25) / 0.6) ** 2)
    a.path(list(zip(xs, ys)), color="ink", width=1.4)
    y0 = float(ys[0])
    a.circle((0, y0), 0.06, color="ink", width=0.8)
    ph.force(a, (-0.12, y0), (0, 0.55), "F")
    a.arrow((0.14, y0 + 0.04), (0.14, y0 + 0.4), color="ink")
    a.label((0.14, y0 + 0.3), "w", pos="right")
    a.arrow((1.3, 0.45), (1.8, 0.45))
    a.label((1.8, 0.45), "v", pos="right")
    a.caption = "the end driven by a hand"
    f = ph.Frame(b, (-1, 1), (-1, 1), box=(0, 0, 1.8, 1.6))
    f.axes("w", "F", xticks=[], yticks=[], xat=0, yat=0, grid=False)
    f.curve((np.array([-1, 1]), np.array([-0.85, 0.85])), color="accent", label="\\text{slope } Z", at=0.9,
            pos="below right")
    b.caption = "force against velocity"
