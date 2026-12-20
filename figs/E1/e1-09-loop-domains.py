"""E1, Chapter 9, fig:mmt-loop-domains. The hysteresis loop of fig:mmt-hysteresis (the same model, B = B_s
tanh((H +- H_c)/h) with h = H_c/2), with four points on the branch traced as H falls, and a sketch of the domains of a
square crystal at each point. 1: positive saturation, one domain along +x. 2: the remanence at H = 0, the walls stuck
away from the centre, so the domain along +x is the largest. 3: the coercive field -H_c, where B = 0, four equal
domains. 4: negative saturation, one domain along -x. The sign of the net magnetization of each sketch, the sum of the
domain areas times their unit vectors, matches the sign of B at its point (asserts). The sketches are not a
simulation of the walls."""

import numpy as np

from phb.figlib import FULL, figure, style, tint

BS, HC = 1.0, 1.0
HW = HC / 2
HMAX = 4.0


def hi(h):
    return BS * np.tanh((h + HC) / HW)


def lo(h):
    return BS * np.tanh((h - HC) / HW)


H = np.linspace(-HMAX, HMAX, 401)
# the four points on the falling branch
PTS = [HMAX, 0.0, -HC, -HMAX]
DIRS = [(1, 0), (0, 1), (-1, 0), (0, -1)]
# the state of each sketch: a uniform direction, or the point where the four walls meet
STATES = [("one", 1), ("walls", (0.5, 0.84)), ("walls", (0.5, 0.5)), ("one", -1)]


def domains(cx, cy):
    p = (cx, cy)
    return [([(0, 0), (1, 0), p], DIRS[0]), ([(1, 0), (1, 1), p], DIRS[1]), ([(1, 1), (0, 1), p], DIRS[2]),
            ([(0, 1), (0, 0), p], DIRS[3])]


def area(poly):
    x = np.array([q[0] for q in poly])
    y = np.array([q[1] for q in poly])
    return 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))


def net_x(state):
    kind, v = state
    if kind == "one":
        return float(v)
    return float(sum(area(poly) * d[0] for poly, d in domains(*v)))


for h, st in zip(PTS, STATES):
    b, m = float(hi(h)), net_x(st)
    assert (abs(b) < 1e-9 and abs(m) < 1e-9) or (b * m > 0 and abs(b) > 0.5), (h, b, m)

ALT = ("Left: a hysteresis loop of B against H, traced against the clock, with four numbered points on its upper "
       "branch: 1 at the upper right tip, 2 where the loop crosses the B axis, 3 where it crosses the H axis on "
       "the left, and 4 at the lower left tip. Right: four small squares, the domains at each point. 1: one "
       "domain, all arrows to the right. 2: four domains, the one with its arrow to the right is the largest. 3: "
       "four equal domains with arrows that run round the square. 4: one domain, all arrows to the left.")

K, KB = 0.62, 1.35
SQ = 0.78
# the lower left corner of each sketch, in a two by two grid to the right of the loop
CORNERS = [(3.4, 0.35), (4.75, 0.35), (3.4, -1.25), (4.75, -1.25)]


def p(h, b):
    return (h * K, b * KB)


def sketch(c, corner, state, n):
    ox, oy = corner

    def t(q):
        return (ox + SQ * q[0], oy + SQ * q[1])

    c.polygon([t(q) for q in [(0, 0), (1, 0), (1, 1), (0, 1)]], fill=tint("muted", 0.88), color="ink",
              width=style.CTRL)
    c.label(t((0.5, 1.0)), str(n), pos="above", gap=2)
    kind, v = state
    L = 0.12
    if kind == "one":
        for y in (0.25, 0.5, 0.75):
            c.arrow(t((0.5 - 0.22 * v, y)), t((0.5 + 0.22 * v, y)), color="accent", width=style.VECTOR)
        return
    for poly, d in domains(*v):
        c.path([t(q) for q in poly], color="ink", width=style.GRID)
        g = (sum(q[0] for q in poly) / 3, sum(q[1] for q in poly) / 3)
        c.arrow(t((g[0] - L * d[0], g[1] - L * d[1])), t((g[0] + L * d[0], g[1] + L * d[1])), color="accent",
                width=style.VECTOR)


@figure("e1-09-loop-domains", size=(FULL, 2.5), alt=ALT)
def loop_domains(c):
    c.view(-2.9, 5.7, -1.7, 1.75)
    c.path([p(-HMAX - 0.3, 0), p(HMAX + 0.3, 0)], color="ink", width=style.AXIS, arrow="->")
    c.path([p(0, -1.15), p(0, 1.2)], color="ink", width=style.AXIS, arrow="->")
    c.label(p(HMAX + 0.3, 0), "H", pos="right", gap=2)
    c.label(p(0, 1.2), "B", pos="above", gap=2)
    c.curve([p(h, b) for h, b in zip(H, hi(H))], color="accent", width=style.CURVE)
    c.curve([p(h, b) for h, b in zip(H, lo(H))], color="accent", width=style.CURVE)
    for h0, f, s in ((-0.4, hi, -1), (0.4, lo, 1)):
        a, b = p(h0 + 0.12 * s, f(h0 + 0.12 * s)), p(h0 - 0.12 * s, f(h0 - 0.12 * s))
        c.arrow(b, a, color="accent", width=style.VECTOR)
    for n, (h, pos) in enumerate(zip(PTS, ["above", "above left", "left", "below"]), start=1):
        c.point(p(h, float(hi(h))), color="ink", r=2.0)
        c.label(p(h, float(hi(h))), str(n), pos=pos, gap=3)
    for n, (corner, st) in enumerate(zip(CORNERS, STATES), start=1):
        sketch(c, corner, st, n)
