"""M1, Chapter 9, fig:kepler-areas-teaser. The orbit of comet Halley to scale (JPL SBDB solution 75, as in Chapter
12: e = 0.96794, q = 0.5749 au), with twelve sectors swept in equal times. The positions solve Kepler's equation
M = E - e sin E at M = 2 pi k / 12. The program checks that the sectors have equal areas and that the speed ratio
at the apsides is Q / q = 61.4."""

import math

from phb.figlib import FULL, figure, style

from _m1_09 import HALLEY_E as E, HALLEY_Q as Q

A = Q / (1 - E)
B = A * math.sqrt(1 - E * E)
QQ = A * (1 + E)
assert abs(QQ - 35.3) < 0.1 and round(QQ / Q, 1) == 61.4


def kepler(m):
    x = math.pi if E > 0.8 else m
    for _ in range(60):
        x -= (x - E * math.sin(x) - m) / (1 - E * math.cos(x))
    return x


def pos(ea):
    """The position relative to the Sun at the focus, perihelion on the +x axis."""
    return (A * (math.cos(ea) - E), B * math.sin(ea))


def sector(e0, e1, n=80):
    pts = [(0.0, 0.0)] + [pos(e0 + (e1 - e0) * k / n) for k in range(n + 1)]
    s = 0.0
    for p, q in zip(pts, pts[1:] + pts[:1]):
        s += p[0] * q[1] - p[1] * q[0]
    return pts, abs(s) / 2


EA = [kepler(2 * math.pi * k / 12) for k in range(12)] + [2 * math.pi]
AREAS = [sector(e0, e1)[1] for e0, e1 in zip(EA, EA[1:])]
assert max(AREAS) / min(AREAS) - 1 < 2e-3

ALT = ("A long thin ellipse, about four times longer than it is wide, with the Sun near its right end. Lines from "
       "the Sun to twelve points on the ellipse cut it into twelve sectors, shaded in turn. Far from the Sun, at the "
       "left end, the sectors are long and thin; near the Sun the points are far apart and the sectors are short "
       "and wide. The distances 0.575 au and 35.3 au are marked.")


@figure("m1-09-kepler-areas-teaser", size=(FULL, 1.9), alt=ALT)
def teaser(c):
    s = 0.25          # drawing units per au
    for k, (e0, e1) in enumerate(zip(EA, EA[1:])):
        pts, _ = sector(e0, e1)
        c.region([(x * s, y * s) for x, y in pts], color="accent", k=0.55 if k % 2 == 0 else 0.8)
    c.curve([(pos(2 * math.pi * k / 400)[0] * s, pos(2 * math.pi * k / 400)[1] * s) for k in range(401)],
            color="accent", width=style.CTRL)
    for e0 in EA[:-1]:
        x, y = pos(e0)
        c.segment((0, 0), (x * s, y * s), color="ink", width=style.CONSTR)
        c.point((x * s, y * s), r=1.6)
    c.point((0, 0), r=3.0, color="ink")
    c.text((Q * s + 0.03, 0.03), "Sun", pos="above right")
    y0 = -B * s - 0.35
    c.arrow((-QQ * s, y0), (0, y0), both=True, color="muted", width=style.CTRL)
    c.label((-QQ * s / 2, y0), r"r_\mathrm{a} = 35.3\ \mathrm{au}", pos="below", color="mutedtext")
    c.label((Q * s + 0.03, -0.03), r"r_\mathrm{p} = 0.575\ \mathrm{au}", pos="below right", color="mutedtext")
