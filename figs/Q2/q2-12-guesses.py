"""Q2, Chapter 12, fig:vwk-guesses. A parabola, a tent and a bell as guesses for the ground state of a box.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_12 import near  # noqa: E402

N = 2000
GUESS = ((lambda x: x * (1 - x), "1.013", "a parabola"), (lambda x: min(x, 1 - x), "1.216", "a tent"), (lambda x: (x * (1 - x)) ** 2, "1.216", "a bell"))


def size(u):
    return math.sqrt(sum(u((i + 0.5) / N) ** 2 for i in range(N)) / N)


for _u, _e, _ in GUESS:
    _k = sum((_u((i + 1) / N) - _u(i / N)) ** 2 for i in range(N)) * N / size(_u) ** 2 / math.pi ** 2
    assert near(_k, float(_e), 6e-4), (_k, _e)
ALT = ("Three plots of a wave function over a box from wall to wall. The black curve in each is the exact arch with the height 1.41. Picture a: a "
       "red parabola lies almost on it. Picture b: a red tent with straight sides and a sharp top at 1.73. Picture c: a red bell "
       "that starts flat at both walls and reaches 1.57 in the middle. The energies are 1.013, 1.216 and 1.216.")


@figure("q2-12-guesses", size=(FULL, 2.2), panels=3, share=True, alt=ALT)
def guesses(*cs):
    for c, (u, e, name) in zip(cs, GUESS):
        f, s = ph.Frame(c, (0, 1), (0, 2), box=(0, 0, 3.2, 3.0)), size(u)
        f.axes("x/L", r"\phi\sqrt{L}", "", "", xticks=(0, 0.5, 1), yticks=(0, 1, 2), over=(0.3, 0.2), grid=False)
        c.path(f.fn(lambda x: math.sqrt(2) * math.sin(math.pi * x)), color="ink", width=style.CURVE)
        c.curve([f(i / 100, u(i / 100) / s) for i in range(101)])
        c.label(f(0.5, 0.42), rf"{e}\,E_1", pos="center", color="accent")
        c.caption = name
