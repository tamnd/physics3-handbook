"""B1, front matter, fig:b1-effects. The twelve everyday effects of the milestone, one small drawing for each chapter.

The drawings are not to scale. Each cell has the number of its chapter and the effect that the lab of the chapter
measures, as the list of the twelve labs in the front matter names it.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, tint

EFFECTS = ["1 A curving kick", "2 The height of a jump", "3 A cold ball", "4 The heat of the body",
           "5 A bicycle leans", "6 An egg cooks", "7 Water boils", "8 Water climbs",
           "9 A string sings", "10 The rainbow", "11 The cloud base", "12 A crumple zone"]
assert len(EFFECTS) == 12 and all(e.split()[0] == str(i) for i, e in enumerate(EFFECTS, 1))

CW, CH, COLS = 4.0, 3.2, 4

ALT = ("Twelve small drawings in a grid of four columns and three rows, each with the number of a chapter and a short "
       "name. 1: seen from above, a ball goes around a wall on a curved path to a goal, beside a dashed straight line. "
       "2: a stick figure standing on the ground and the same figure higher, with an arrow up. 3: a ball that bounces "
       "on the ground in arcs that get lower. 4: a stick figure with wavy arrows that go out from the body. 5: a "
       "bicycle and its rider seen from the front, leaning by an angle from the vertical. 6: an egg cut in half in a "
       "pot of water, with a cooked outer ring around a raw centre. 7: a pot of water with bubbles beside a mountain. "
       "8: a narrow tube and a wide tube in a dish of water; the water stands higher in the narrow tube. 9: a string "
       "between two posts, with its first and second shapes of vibration. 10: two arcs of a double rainbow above the "
       "ground. 11: a cloud with a flat base, and an arrow from the ground up to the base. 12: a car that hits a wall, "
       "with its front folded in a zigzag.")


def stick(c, x, y, s=1.0, **kw):
    """A stick figure with its feet at (x, y) and the height 1.6 s."""
    c.circle((x, y + 1.42 * s), 0.18 * s, **kw)
    c.path([(x, y + 1.24 * s), (x, y + 0.62 * s)], **kw)
    c.path([(x - 0.3 * s, y), (x, y + 0.62 * s), (x + 0.3 * s, y)], **kw)
    c.path([(x - 0.38 * s, y + 0.85 * s), (x, y + 1.1 * s), (x + 0.38 * s, y + 0.85 * s)], **kw)


def cell(k):
    """The lower left corner of the drawing area of chapter k, above its label."""
    i = k - 1
    return np.array([(i % COLS) * CW, (2 - i // COLS) * CH + 0.55])


def kick(c, o):
    goal = o + (3.4, 2.2)
    ball = o + (0.4, 0.2)
    c.path([ball, goal], color="ink", dash="dashed", width=0.6)
    c.path([o + (1.2, 0.95), o + (2.0, 1.05)], color="ink", width=2.2)          # the wall, seen from above
    t = np.linspace(0, 1, 40)
    pts = [ball + (goal - ball) * s + np.array([-1.6, 1.6]) * 0.45 * s * (1 - s) * 2 for s in t]
    c.path(pts, color="accent", width=1.0, arrow="->")
    c.point(ball, r=2.6)
    c.path([goal + (-0.25, 0.1), goal + (0.25, -0.1)], color="ink", width=1.6)


def jump(c, o):
    c.path([o + (0.2, 0.2), o + (3.4, 0.2)], color="ink", width=0.6)
    stick(c, o[0] + 1.0, o[1] + 0.2, s=1.0, color="muted", dash="dashed", width=0.6)
    stick(c, o[0] + 2.4, o[1] + 0.75, s=1.0, color="ink", width=0.8)
    c.arrow(o + (3.15, 0.35), o + (3.15, 1.2), color="accent", width=0.9)


def bounce(c, o):
    c.path([o + (0.1, 0.2), o + (3.7, 0.2)], color="ink", width=0.6)
    x, h = 0.3, 2.0
    for w in (1.4, 1.0, 0.75):
        t = np.linspace(0, 1, 30)
        pts = [o + (x + w * s, 0.2 + h * 4 * s * (1 - s)) for s in t]
        c.path(pts, color="accent", width=0.9)
        x, h = x + w, h * 0.55
    c.circle(o + (0.3, 0.38), 0.18, color="ink", fill="white", width=0.7)


def body(c, o):
    stick(c, o[0] + 1.8, o[1] + 0.2, s=1.2, color="ink", width=0.8)
    for a in (20, 160, 200, 340):
        d = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
        p0 = o + (1.8, 1.2) + 0.7 * d
        pts = [p0 + d * s * 0.7 + np.array([-d[1], d[0]]) * 0.08 * math.sin(s * 3 * math.pi) for s in np.linspace(0, 1, 25)]
        c.path(pts, color="accent", width=0.8, arrow="->")


def bicycle(c, o):
    c.path([o + (0.3, 0.2), o + (3.5, 0.2)], color="ink", width=0.6)
    base = o + (1.9, 0.2)
    phi = math.radians(28)
    u = np.array([math.sin(phi), math.cos(phi)])
    c.path([base, base + np.array([0, 2.1])], color="muted", dash="dashed", width=0.5)
    c.path([base, base + 1.25 * u], color="ink", width=2.4)                       # the wheel, seen edge on
    c.path([base + 1.25 * u, base + 1.85 * u], color="ink", width=1.0)             # the body of the rider
    c.circle(base + 2.05 * u, 0.17, color="ink", width=0.8)
    c.path([base + 1.5 * u - 0.45 * np.array([u[1], -u[0]]), base + 1.5 * u + 0.45 * np.array([u[1], -u[0]])],
           color="ink", width=0.9)                                                  # the handlebar
    c.arc(base, 0.75, 90 - 28, 90, color="accent", width=0.8)
    c.label(base + 1.1 * np.array([math.sin(phi / 2), math.cos(phi / 2)]), r"\phi", pos="center", color="accent")


def egg(c, o):
    c.path([o + (0.4, 2.0), o + (0.4, 0.2), o + (3.4, 0.2), o + (3.4, 2.0)], color="ink", width=0.8)
    c.region([o + (0.4, 0.2), o + (3.4, 0.2), o + (3.4, 1.6), o + (0.4, 1.6)], color="muted", k=0.85)
    ctr = o + (1.9, 0.95)
    for r, col, fill in ((0.62, "ink", "white"), (0.44, "accent", tint("accent", 0.6)), (0.3, "ink", "white")):
        pts = [ctr + (r * 1.0 * math.cos(t), r * 1.25 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 80)]
        c.path(pts, color=col, width=0.7, closed=True, fill=fill)


def boil(c, o):
    c.path([o + (1.6, 0.2), o + (2.7, 2.3), o + (3.8, 0.2)], color="ink", width=0.8)
    c.path([o + (0.2, 1.4), o + (0.2, 0.2), o + (1.4, 0.2), o + (1.4, 1.4)], color="ink", width=0.8)
    c.region([o + (0.2, 0.2), o + (1.4, 0.2), o + (1.4, 1.15), o + (0.2, 1.15)], color="muted", k=0.85)
    for x, y, r in ((0.5, 0.5, 0.08), (0.8, 0.75, 0.1), (1.1, 0.45, 0.07), (0.65, 0.98, 0.07), (1.05, 0.9, 0.09)):
        c.circle(o + (x, y), r, color="accent", width=0.6)


def capillary(c, o):
    c.region([o + (0.4, 0.2), o + (3.4, 0.2), o + (3.4, 0.7), o + (0.4, 0.7)], color="muted", k=0.85)
    c.path([o + (0.4, 0.9), o + (0.4, 0.2), o + (3.4, 0.2), o + (3.4, 0.9)], color="ink", width=0.8)
    for x0, w, h in ((1.1, 0.14, 2.2), (2.2, 0.5, 0.95)):
        c.region([o + (x0, 0.35), o + (x0 + w, 0.35), o + (x0 + w, h), o + (x0, h)], color="accent", k=0.4)
        c.path([o + (x0, 0.35), o + (x0, 2.45)], color="ink", width=0.7)
        c.path([o + (x0 + w, 0.35), o + (x0 + w, 2.45)], color="ink", width=0.7)


def string(c, o):
    a, b = o + (0.4, 1.2), o + (3.4, 1.2)
    for p in (a, b):
        c.path([p + (0, -0.7), p + (0, 0.7)], color="ink", width=1.4)
    xs = np.linspace(0, 1, 60)
    c.path([a + ((b - a)[0] * s, 0.55 * math.sin(math.pi * s)) for s in xs], color="accent", width=0.9)
    c.path([a + ((b - a)[0] * s, -0.55 * math.sin(math.pi * s)) for s in xs], color="accent", width=0.9)
    c.path([a + ((b - a)[0] * s, 0.35 * math.sin(2 * math.pi * s)) for s in xs], color="ink", width=0.7, dash="dashed")


def rainbow(c, o):
    c.path([o + (0.1, 0.2), o + (3.7, 0.2)], color="ink", width=0.6)
    ctr = o + (1.9, 0.2)
    c.arc(ctr, 1.45, 0, 180, color="accent", width=1.6)
    c.arc(ctr, 1.95, 0, 180, color="accent", width=0.8, dash="dashed")


def cloud(c, o):
    c.path([o + (0.2, 0.2), o + (3.6, 0.2)], color="ink", width=0.6)
    base = 1.75
    for x, y, r in ((1.3, base + 0.25, 0.33), (1.8, base + 0.45, 0.45), (2.4, base + 0.3, 0.35), (2.85, base + 0.18, 0.22)):
        c.arc(o + (x, y), r, 0, 180, color="ink", width=0.7)
    c.path([o + (0.97, base + 0.25), o + (0.97, base), o + (3.07, base), o + (3.07, base + 0.18)], color="ink",
           width=0.7)
    c.arrow(o + (2.0, 0.25), o + (2.0, base - 0.05), color="accent", width=0.8, both=True)


def crash(c, o):
    c.path([o + (0.1, 0.2), o + (3.6, 0.2)], color="ink", width=0.6)
    c.path([o + (3.35, 0.2), o + (3.35, 2.2)], color="ink", width=2.2)                   # the wall
    c.path([o + (0.3, 0.45), o + (0.3, 1.0), o + (0.9, 1.0), o + (1.2, 1.5), o + (2.0, 1.5), o + (2.3, 1.0)],
           color="ink", width=0.8)
    c.path([o + (0.3, 0.45), o + (2.3, 0.45)], color="ink", width=0.8)
    zig = [o + (2.3, 1.0), o + (2.55, 0.9), o + (2.4, 0.8), o + (2.75, 0.7), o + (2.6, 0.6), o + (3.3, 0.5),
           o + (2.95, 0.45), o + (2.3, 0.45)]
    c.path(zig, color="accent", width=0.9)
    for x in (0.75, 2.0):
        c.circle(o + (x, 0.42), 0.2, color="ink", fill="white", width=0.8)


DRAW = [kick, jump, bounce, body, bicycle, egg, boil, capillary, string, rainbow, cloud, crash]


@figure("b1-front-effects", size=(FULL, 3.4), alt=ALT)
def effects(c):
    for k, (draw, name) in enumerate(zip(DRAW, EFFECTS), 1):
        o = cell(k)
        draw(c, o)
        c.text(o + (CW / 2 - 0.1, -0.3), name)
