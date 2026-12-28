"""Q2, Chapter 6, exr:cmt-cube. Four patterns of amplitudes on the eight corners of a cube.
"""

import itertools

from phb.figlib import FULL, figure, style

CORNERS = list(itertools.product((-1, 1), repeat=3))     # right, up, back
PATTERN = [("a", lambda x, y, z: 1), ("b", lambda x, y, z: -x), ("c", lambda x, y, z: (y - x) // 2),
           ("d", lambda x, y, z: -x * y * z)]
ENERGY = {"a": -3, "b": -1, "c": -1, "d": 3}
for n, f in PATTERN:
    for x, y, z in CORNERS:
        assert -(f(-x, y, z) + f(x, -y, z) + f(x, y, -z)) == ENERGY[n] * f(x, y, z)
ALT = ("Four cubes with signs at the eight corners. a: eight plus signs. b: plus at the four left corners and minus at the four "
       "right ones. c: plus at the two upper left corners, minus at the two lower right corners, and zero at the other four. "
       "d: plus and minus change along every edge, with plus at the lower left front corner.")


def at(x, y, z):
    return x + 0.38 * z, y + 0.30 * z


@figure("q2-06-ex-cube", size=(FULL, 1.75), panels=4, share=True, alt=ALT)
def cube(*canvases):
    for c, (_, f) in zip(canvases, PATTERN):
        for p, q in itertools.combinations(CORNERS, 2):
            if sum(a != b for a, b in zip(p, q)) == 1:
                back = min(p[2], q[2]) == 1 or p[2] != q[2]
                hidden = (-1, -1, 1) in (p, q)
                c.segment(at(*p), at(*q), color="muted" if back else "ink", width=style.CTRL if hidden else style.AXIS,
                          dash="dashed" if hidden else "solid")
        for p in sorted(CORNERS, key=lambda s: -s[2]):
            v, m = f(*p), at(*p)
            c.circle(m, 0.27, color="ink", width=style.AXIS, fill="white")
            c.label(m, {1: "+", -1: "-", 0: "0"}[v], pos="center", size="footnotesize", color="accent" if v > 0 else "ink")
        c.view(-1.75, 1.75, -1.65, 1.65)
