"""F4, Chapter 13, fig:var-loop. A loop of thread 20 cm long on a soap film, before and after the film inside breaks.

Drawn in centimetres. (a) A wire ring of radius 5.6 cm filled with film (tint), and a slack loop of thread on it:
r(t) = c (1 + 0.22 sin 3t + 0.12 cos 5t) about (-0.3, 0.2), with c chosen so that its length is 20.0 cm.
(b) After the film inside the loop breaks: the loop is a circle of radius 20/(2 pi) = 3.18 cm, the film is only
outside it, and eight arrows mark the outward pull of the film, 2 gamma on each unit of length.
(c) Shapes of perimeter 20 cm: a square of side 5 cm (25.0 cm^2), a regular hexagon of side 3.33 cm (28.9 cm^2)
and a circle of radius 3.18 cm (31.8 cm^2).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint

L, RING = 20.0, 5.6
RL = L / (2 * math.pi)
T = np.linspace(0, 2 * math.pi, 721)


def slack(c):
    r = c * (1 + 0.22 * np.sin(3 * T) + 0.12 * np.cos(5 * T))
    return np.stack([-0.3 + r * np.cos(T), 0.2 + r * np.sin(T)], axis=1)


def perimeter(p):
    return float(np.sum(np.hypot(*np.diff(p, axis=0).T)))


lo, hi = 0.5, 5.0
for _ in range(100):
    mid = 0.5 * (lo + hi)
    lo, hi = (mid, hi) if perimeter(slack(mid)) < L else (lo, mid)
LOOP = slack(0.5 * (lo + hi))
HEX = L / 6
AREAS = (25.0, 1.5 * math.sqrt(3) * HEX ** 2, L * L / (4 * math.pi))
assert abs(perimeter(LOOP) - L) < 1e-6 and round(RL, 2) == 3.18
assert [round(a, 1) for a in AREAS] == [25.0, 28.9, 31.8]
assert float(np.max(np.hypot(LOOP[:, 0], LOOP[:, 1]))) < RING - 0.3

ALT = ("(a) A wire ring filled with a soap film, with a slack, wavy loop of thread lying on the film. (b) The "
       "same ring after the film inside the loop is broken: the loop is pulled into a circle of radius 3.18 "
       "centimetres, film only outside it, and eight short arrows on the thread point outward, the pull of the "
       "film. (c) A square, a regular hexagon and a circle, each with a perimeter of 20 centimetres, with their "
       "areas 25, 28.9 and 31.8 square centimetres.")


def ring(c, hole=None):
    c.circle((0, 0), RING, color=None, fill=tint("accent", 0.88))
    if hole is not None:
        c.circle((0, 0), hole, color=None, fill="white")
    c.circle((0, 0), RING, color="ink", width=style.CURVE)


@figure("f4-13-loop", size=(FULL, 2.0), panels=3, ratios=(1.0, 1.0, 1.9), share=False, alt=ALT)
def loop(a, b, c):
    ring(a)
    a.path(LOOP, color="ink", width=style.VECTOR, closed=True)
    a.caption = "before"

    ring(b, RL)
    b.circle((0, 0), RL, color="ink", width=style.VECTOR)
    for k in range(8):
        u = np.array([math.cos(k * math.pi / 4 + 0.39), math.sin(k * math.pi / 4 + 0.39)])
        b.arrow(RL * u, (RL + 1.3) * u, color="ink", width=style.VECTOR)
    b.label((RL + 1.3) * np.array([math.cos(0.39), math.sin(0.39)]), "2\\gamma", pos=22, gap=2)
    b.path([(0, 0), (-RL, 0)], color="ink", width=style.CTRL)
    b.point((0, 0), r=1.4)
    b.label((-RL / 2, 0), "3.18\\,\\mathrm{cm}", pos="above", gap=2, size="small")
    b.caption = "after"

    gap = 1.6
    x0 = 0.0
    c.path([(x0, -2.5), (x0 + 5, -2.5), (x0 + 5, 2.5), (x0, 2.5)], color="ink", width=style.VECTOR, closed=True,
           fill=tint("ink", 0.9))
    x1 = x0 + 5 + gap + HEX
    hexagon = [(x1 + HEX * math.cos(k * math.pi / 3), HEX * math.sin(k * math.pi / 3)) for k in range(6)]
    c.path(hexagon, color="ink", width=style.VECTOR, closed=True, fill=tint("ink", 0.9))
    x2 = x1 + HEX + gap + RL
    c.circle((x2, 0), RL, color="ink", width=style.VECTOR, fill=tint("ink", 0.9))
    for x, ar in zip((x0 + 2.5, x1, x2), AREAS):
        c.label((x, -RL), f"{ar:.1f}\\,\\mathrm{{cm^2}}" if ar != 25.0 else "25\\,\\mathrm{cm^2}", pos="below",
                gap=4)
    c.caption = "the same 20 cm"
