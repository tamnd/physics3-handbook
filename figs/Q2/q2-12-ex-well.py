"""Q2, Chapter 12, fig:vwk-ex-well. Three guesses with a flat roof for the ground state of a box.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_12b import near  # noqa: E402

WS = (0.10, 0.25, 0.50)


def energy(w):
    return 2 / (w * (1 - 4 * w / 3)) / math.pi ** 2


assert all(near(energy(w), e, 5e-4) for w, e in zip(WS, (2.338, 1.216, 1.216), strict=True)) and near(energy(3 / 8), 1.0808, 1e-4)
ALT = ("Three pictures of a guess between the walls of a box. The first one rises steeply within a tenth of the box, is flat, and falls steeply at the other wall. "
       "The second one rises over a quarter of the box and has a shorter roof. The third one is a tent with its tip in the middle. The "
       "tent is the highest.")


@figure("q2-12-ex-well", size=(0.9 * FULL, 1.7), panels=3, share=True, alt=ALT)
def well(*cs):
    for c, w in zip(cs, WS, strict=True):
        h = 1 / math.sqrt(1 - 4 * w / 3)
        f = ph.Frame(c, (0, 1), (0, 1.9), box=(0, 0, 2.8, 2.1))
        f.axes("x/L", r"\phi\sqrt{L}", xticks=(0, 0.5, 1), yticks=(0, 1), over=(0.15, 0.1))
        c.segment(f(1, 0), f(1, 1.9), color="ink", width=style.AXIS)
        pts = [f(0, 0), f(w, h), f(1 - w, h), f(1, 0)] if w < 0.5 else [f(0, 0), f(0.5, h), f(1, 0)]
        c.region(pts, color="accent", k=0.85)
        c.path(pts, color="accent", width=style.CURVE)
        c.label(f(0.5, 0.45), f"w = {w:.2f}", pos="center")
