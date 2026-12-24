"""A1, Chapter 12, fig:bbg-balloon. The balloon picture of expansion: dots drawn on a balloon, before and after it
is blown up to twice the radius. The dots keep their size while the distances between them double, as galaxies
held together by their own gravity do not grow while the space between groups of galaxies does.

The dots are random points on the front half of a sphere (seed 1929, the year of Hubble's law), drawn in
projection; after, every position is twice as far from the centre of the drawing, and each dot has the same size
in points. The notes list what the picture gets wrong: the two-dimensional surface stands for the whole of space,
and the inside and the outside of the balloon stand for nothing (carroll2007, section 29.1). The program checks
that the positions double and that the marked pair goes from d to 2d.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style, tint

RNG = np.random.default_rng(1929)
R1, R2 = 1.0, 2.0
C1, C2 = np.array([0.0, 0.55]), np.array([4.3, 0.0])
DOT = 1.6                                       # pt, the same before and after
N = 14


def front(n: int) -> np.ndarray:
    """n points on the front half of the unit sphere, kept away from the rim, in projection."""
    v = RNG.normal(size=(40 * n, 3))
    v /= np.linalg.norm(v, axis=1)[:, None]
    v = v[v[:, 2] > 0.35]
    out = [v[0]]
    for p in v[1:]:
        if min(np.linalg.norm(p[:2] - q[:2]) for q in out) > 0.3:
            out.append(p)
        if len(out) == n:
            break
    return np.array(out)[:, :2]


DOTS = front(N)
PAIR = (0, 1)
BEFORE, AFTER = C1 + R1 * DOTS, C2 + R2 * DOTS
D1 = np.linalg.norm(BEFORE[PAIR[0]] - BEFORE[PAIR[1]])
D2 = np.linalg.norm(AFTER[PAIR[0]] - AFTER[PAIR[1]])
assert len(DOTS) == N and np.allclose(AFTER - C2, (R2 / R1) * (BEFORE - C1)) and math.isclose(D2, 2 * D1)

ALT = ("Two balloons with dots on them. Left, before: a small balloon with 14 dots, two of them joined by a short "
       "line marked d. Right, after: the balloon blown up to twice the size, with the same 14 dots in the same "
       "pattern, each dot as small as before, and the same two dots now 2d apart. Notes under the small balloon: "
       "what the picture gets wrong: the surface is the whole of space; there is no inside or outside.")


def balloon(c, ctr, r, dots, label: str, pos: str):
    t = np.linspace(0, 2 * math.pi, 181)
    c.path(np.stack([ctr[0] + r * np.cos(t), ctr[1] + r * np.sin(t)], axis=1), color="ink", width=style.VECTOR,
           closed=True, fill=tint("accent", 0.9))
    k = ctr + (0, -r)
    c.path([k, k + (-0.08 * r, -0.12 * r), k + (0.08 * r, -0.12 * r)], color="ink", width=style.CTRL, closed=True,
           fill="ink")
    c.path([k + (0, -0.12 * r), k + (0.1, -0.12 * r - 0.25), k + (-0.05, -0.12 * r - 0.5)], color="ink",
           width=style.CTRL, smooth=True)
    for p in dots:
        c.point(p, color="ink", r=DOT)
    p, q = dots[PAIR[0]], dots[PAIR[1]]
    c.path([p, q], color="accent", width=style.VECTOR)
    c.label((p + q) / 2, label, pos=pos, gap=3, color="accent")


@figure("a1-12-balloon", size=(WIDE, 3.0), alt=ALT)
def balloon_fig(c):
    balloon(c, C1, R1, BEFORE, "d", "right")
    balloon(c, C2, R2, AFTER, "2d", "above right")
    c.text(C1 + (0, R1 + 0.08), "before", pos="above", gap=2)
    c.text(C2 + (0, R2 + 0.08), "after", pos="above", gap=2)
    x, y = C1[0] - 1.25, -1.45
    for i, (s, col) in enumerate((("what the picture gets wrong:", "accent"),
                                  ("the surface is the whole of space", "ink"),
                                  ("there is no inside or outside", "ink"))):
        c.text((x, y - 0.36 * i), s, pos="right", gap=0, color=col)
