"""Q1, Chapter 6, fig:rth-thomson-atom. An alpha particle crosses Thomson's atom of gold, a scheme. The positive
sphere pushes the particle away from its centre with a constant force across its line (eq:rth-thomson-force), so the
path inside is a parabola and the particle leaves turned upwards, away from the centre. The angle is drawn as 8
degrees, many times larger than the 0.0082 degrees of ex:rth-thomson-largest."""

import math
import random

from phb.figlib import WIDE, figure, style

ALT = ("A large shaded circle labelled positive charge plus Ze, with small dots labelled electrons spread inside it. "
       "A straight horizontal arrow labelled alpha particle comes in from the left, crosses the circle above its "
       "centre, and leaves on the right almost in the same line. A dotted line continues the first direction on the "
       "right, and the leaving arrow lies a little above it, turned away from the centre. The small angle between "
       "them is labelled theta.")

RS, Y0, TH = 1.6, 0.7, math.radians(8.0)      # the radius of the sphere, the height of the line, the drawn angle
L = math.sqrt(RS ** 2 - Y0 ** 2)               # half the chord


def dots(n: int = 22, seed: int = 6):
    """Points spread inside the sphere, kept apart from each other and from the path."""
    rnd, out = random.Random(seed), []
    while len(out) < n:
        x, y = rnd.uniform(-RS, RS), rnd.uniform(-RS, RS)
        if (math.hypot(x, y) < RS - 0.15 and abs(y - Y0) > 0.18
                and not (abs(x - 0.35) < 1.1 and abs(y + 0.55) < 0.25)
                and all(math.hypot(x - a, y - b) > 0.42 for a, b in out)):
            out.append((x, y))
    return out


@figure("q1-06-thomson-atom", size=(WIDE, 2.4), alt=ALT)
def thomson_atom(c):
    c.circle((0, 0), RS, color="accent", width=style.VECTOR, fill=None)
    c.region([(RS * math.cos(a), RS * math.sin(a)) for a in [2 * math.pi * i / 120 for i in range(120)]],
             color="accent", k=0.85)
    for p in dots():
        c.point(p, color="ink", r=1.4)
    c.text((0.35, -0.55), r"positive charge $+Ze$", pos="center")
    e = min(dots(), key=lambda q: (q[0] - 1.3) ** 2 + (q[1] + 1.1) ** 2)
    c.segment((1.75, -1.45), (e[0], e[1]), color="muted", width=style.CONSTR)
    c.text((1.75, -1.45), "electrons", pos="right", gap=2)
    # the path: straight, a parabola inside, then straight at the angle TH
    pts = [(-3.4, Y0), (-L, Y0)]
    for i in range(1, 41):
        x = -L + 2 * L * i / 40
        pts.append((x, Y0 + (x + L) ** 2 * math.tan(TH) / (4 * L)))
    ex = pts[-1]
    end = (3.4, ex[1] + (3.4 - ex[0]) * math.tan(TH))
    c.path(pts, color="ink", width=style.CURVE)
    c.arrow(ex, end, color="ink", width=style.CURVE)
    c.arrow((-3.4, Y0), (-2.5, Y0), color="ink", width=style.CURVE)
    c.text((-3.0, Y0), "alpha particle", pos="above", gap=4)
    c.segment(ex, (3.4, ex[1]), color="ink", width=style.CTRL, dash="dotted")
    c.angle(ex, (3.4, ex[1]), end, r=45)
    c.label((ex[0] + 1.05, ex[1]), r"\theta", pos="below", gap=3)
