"""Q2, Chapter 9, fig:spn-paths. The two parts of a neutron wave at the last slab, and the shares of the two detectors.
"""

import cmath
import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_09 import near  # noqa: E402

def share(alpha):
    """The first detector: the square of half of the sum of 1 and the turned part, the mean of spin up and spin down."""
    h = 0.5j * math.radians(alpha)
    return (abs(1 + cmath.exp(-h)) ** 2 + abs(1 + cmath.exp(h)) ** 2) / 8


assert all(near(share(k), (1 + math.cos(math.radians(k) / 2)) / 2, 9) for k in range(0, 721, 30))
assert near(share(360), 0, 9) and near(share(720), 1, 9) and near(share(120), 0.75, 9)
ALT = ("Picture a: four sums of two hands, drawn tip to tail. At 0 degrees both hands point to the right, and the sum is two "
       "hands long. At 180 degrees the red hand points down, and the sum is a slanted arrow. At 360 degrees the red hand points "
       "back to the left, and nothing is left. At 720 degrees it is as at 0. Picture b: the share of detector 1 falls "
       "from 1 at 0 degrees to 0 at 360 and is back at 1 at 720. The share of detector 2 does the opposite.")


@figure("q2-09-paths", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def paths(a, b):
    for i, k in enumerate((0, 180, 360, 720)):
        x, y = 2.9 * (i % 2), -1.75 * (i // 2)
        z = cmath.exp(-0.5j * math.radians(k))
        lift = 0.09 if abs(z.imag) < 0.5 else 0
        tip = (x + 1 + z.real, y + z.imag)
        a.arrow((x, y + lift), (x + 1, y + lift), color="ink", width=style.CURVE)
        a.arrow((x + 1, y - (lift if k == 360 else -lift)), (tip[0], tip[1] - (lift if k == 360 else -lift)), color="accent",
                width=style.CURVE)
        if abs(1 + z) > 0.1:
            a.arrow((x, y - lift), (tip[0], tip[1] - lift), color="ink", width=style.VECTOR, dash="dashed")
        a.label((x + 1, y + 0.18), rf"{k}^\circ", pos="above", size="footnotesize", gap=3)
    a.view(-0.2, 5.1, -2.1, 0.7)
    g = ph.Frame(b, (0, 720), (0, 1), box=(0, 0, 4.4, 2.9))
    g.axes(r"\alpha", "P", "deg", "", xticks=[0, 180, 360, 540, 720], yticks=[0, 0.5, 1], over=(0.12, 0.1))
    g.curve(share, n=160, color="accent")
    g.curve(lambda k: 1 - share(k), n=160, color="ink")
    b.label(g(120, share(120)), "P_1", pos="above right", size="footnotesize", gap=2, color="accent")
    b.label(g(290, 1 - share(290)), "P_2", pos="above left", size="footnotesize", gap=2)
    a.caption, b.caption = "two parts and their sum", "two detectors"
