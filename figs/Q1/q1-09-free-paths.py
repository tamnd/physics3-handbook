"""Q1, Chapter 9, fig:frh-free-paths. Free paths in a gas. (a) A sketch of an electron that crosses a gas: dots are
atoms at random places in a strip, and the straight steps of the path end where the electron hits an atom; a step
does not depend on the steps before it. The atoms and the path come from a fixed sequence of numbers (Python's
random.Random(9)), so the picture is the same at every run. (b) The share of the electrons that travel at least x
without a collision, exp(-x/l) (eq:frh-survival), with the mean free path l marked: the share there is 1/e = 0.368.
The program checks 0.368 and the share 0.018 at x = 4 l of the text.
"""

import math
import random

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels. Panel a: a strip with many small grey dots, the atoms, and a zigzag path of straight steps of "
       "different lengths from the left edge to the right edge; each step ends on a dot. Panel b: a falling curve "
       "of the share of electrons that go at least the distance x without a collision, from 1 at x equal to 0 down "
       "towards 0, against x in units of the mean free path from 0 to 5. A dashed line marks x equal to 1 mean "
       "free path, where the curve has fallen to 0.37.")

assert f"{math.exp(-1):.3f}" == "0.368" and f"{math.exp(-4):.3f}" == "0.018"
RNG = random.Random(9)
ATOMS = [(RNG.uniform(0.1, 4.9), RNG.uniform(0.1, 2.3)) for _ in range(70)]


def walk():
    """A path from the left edge: each step ends on a random atom that lies ahead and within reach."""
    p, pts = (0.0, 1.2), [(0.0, 1.2)]
    used = set()
    while p[0] < 4.6 and len(pts) < 14:
        near = [i for i, (x, y) in enumerate(ATOMS)
                if i not in used and x > p[0] - 0.15 and 0.35 < math.dist(p, (x, y)) < 1.1]
        if not near:
            break
        best = RNG.choice(near)
        used.add(best)
        p = ATOMS[best]
        pts.append(p)
    return pts


PATH = walk()
assert len(PATH) >= 6


@figure("q1-09-free-paths", size=(FULL, 2.4), panels=2, ratios=(1.1, 1), share=False, alt=ALT)
def free_paths(a, b):
    a.polygon([(0, 0), (5.0, 0), (5.0, 2.4), (0, 2.4)], color="muted", width=style.CTRL)
    for x, y in ATOMS:
        a.point((x, y), color="muted", r=1.6)
    a.path(PATH, color="ink", width=style.VECTOR)
    a.point(PATH[0], color="ink", r=2.2)
    a.text((0.0, 1.2), "electron", pos="left", size="footnotesize", gap=4)
    a.caption = "path through a gas"
    g = ph.Frame(b, (0, 5), (0, 1), box=(0, 0, 4.4, 2.4))
    g.axes("x/\\ell", "", xticks=range(6), yticks=[0, 0.5, 1], grid=False)
    b.text(g(0, 1) + (0.15, 0.25), "share with no collision", pos="right", size="footnotesize")
    g.curve(lambda x: math.exp(-x), 0, 5, color="series1", width=style.CURVE)
    b.segment(g(1, 0), g(1, math.exp(-1)), color="muted", width=style.CTRL, dash="dashed")
    b.segment(g(0, math.exp(-1)), g(1, math.exp(-1)), color="muted", width=style.CTRL, dash="dashed")
    b.label(g(1, math.exp(-1)), r"1/e", pos="above right", size="footnotesize", gap=2)
    b.caption = "flight without a collision"
