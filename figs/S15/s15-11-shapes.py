"""S15, Chapter 11, fig:moi-shapes (02, beside tbl:moi-shapes). Six small drawings in two rows, each with its axis
as a dashed line and its name and moment of inertia under it: a thin ring and a solid disc, seen at a slant with the
axis upright through the centre; a solid sphere and a thin hollow sphere (a shell cut to show it is empty), with
the axis upright through the centre; a thin rod with the axis across it through its middle, and through one end.
The ring, the disc and the spheres show the radius r; the rods show the length L.
"""

import math

import numpy as np
from _s15_11a import RATIO, ROD_END, ROD_MID

from phb.figlib import figure, style
from phb.figlib import physics as ph
from phb.figlib.tikz import tint

R = 0.4                                       # the radius of the round bodies in the drawing
B = 0.38                                      # the squash of a circle seen at a slant
HALF = 0.62                                   # half the length of a rod
DX, DY = 1.72, 1.8                            # the grid
NAME, FORM = 0.7, 0.97                        # the two lines under each drawing, below its centre

FORMULA = {"ring": r"I = m r^2", "disc": r"I = \frac{1}{2} m r^2", "sphere": r"I = \frac{2}{5} m r^2",
           "hollow sphere": r"I = \frac{2}{3} m r^2", "mid": r"I = \frac{1}{12} m L^2", "end": r"I = \frac{1}{3} m L^2"}
assert RATIO == {"ring": 1.0, "disc": 0.5, "sphere": 0.4, "hollow sphere": 2 / 3} and ROD_MID == 1 / 12
assert ROD_END == 1 / 3

ALT = ("Six small drawings in two rows of three, each with a dashed line for its axis and two lines of words under "
       "it. Top row: a thin ring seen at a slant, with the axis upright through its centre, a radius marked r, and "
       "the words thin ring, I = m r^2; a solid disc seen at a slant, with the axis upright through its centre, a "
       "radius marked r, and the words solid disc, I = 1/2 m r^2; a grey solid sphere with the axis upright through "
       "its centre, a radius marked r, and the words solid sphere, I = 2/5 m r^2. Bottom row: a thin hollow sphere, "
       "a grey shell with a white inside, with the axis upright through its centre, a radius marked r, and the "
       "words hollow sphere, I = 2/3 m r^2; a thin rod of length L with the axis across it through its middle, and "
       "the words rod about its middle, I = 1/12 m L^2; the same rod with the axis across it through its left end, "
       "and the words rod about one end, I = 1/3 m L^2.")


def ellipse(p, a, b, t0=0.0, t1=360.0, n=73):
    t = np.radians(np.linspace(t0, t1, n))
    return [(p[0] + a * math.cos(s), p[1] + b * math.sin(s)) for s in t]


def axis(c, p, h):
    c.path([(p[0], p[1] - h), (p[0], p[1] + h)], color="ink", width=style.CTRL, dash="dashed")


def radius(c, p, q):
    c.segment(p, q, color="ink", width=style.CTRL)
    c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), "r", pos="above", gap=1.2)


def words(c, p, name, key):
    c.text((p[0], p[1] - NAME), name, pos="center")
    c.label((p[0], p[1] - FORM), FORMULA[key], pos="center")


def ring(c, p):
    k = 0.86
    band = ellipse(p, R, B * R) + ellipse(p, k * R, k * B * R)[::-1]
    c.path(band, color=None, closed=True, fill=tint("muted", 0.5))
    c.path(ellipse(p, R, B * R), color="ink", width=style.CURVE, closed=True)
    c.path(ellipse(p, k * R, k * B * R), color="ink", width=style.CTRL, closed=True)
    axis(c, p, 0.5)
    radius(c, p, (p[0] + k * R, p[1]))
    words(c, p, "thin ring", "ring")


def disc(c, p):
    h = 0.07
    top, bot = (p[0], p[1] + h), (p[0], p[1] - h)
    side = ellipse(bot, R, B * R, 180, 360) + ellipse(top, R, B * R, 360, 180)
    c.path(side, color="ink", width=style.CURVE, closed=True, fill=tint("muted", 0.5))
    c.path(ellipse(top, R, B * R), color="ink", width=style.CURVE, closed=True, fill=tint("muted", 0.75))
    axis(c, p, 0.5)
    radius(c, top, (p[0] + R, p[1] + h))
    words(c, p, "solid disc", "disc")


def sphere(c, p):
    ph.ball(c, p, R, fill="muted", k=0.5)
    c.path(ellipse(p, R, B * R, 180, 360), color="ink", width=style.CTRL)
    axis(c, p, 0.55)
    radius(c, p, (p[0] + R, p[1]))
    words(c, p, "solid sphere", "sphere")


def shell(c, p):
    k = 0.88
    a = np.radians(np.linspace(0, 360, 97))
    out = [(p[0] + R * math.cos(t), p[1] + R * math.sin(t)) for t in a]
    inn = [(p[0] + k * R * math.cos(t), p[1] + k * R * math.sin(t)) for t in a[::-1]]
    c.path(out + inn, color=None, closed=True, fill=tint("muted", 0.4))
    c.circle(p, R, color="ink", width=style.CURVE)
    c.circle(p, k * R, color="ink", width=style.CTRL, fill="white")
    axis(c, p, 0.55)
    radius(c, p, (p[0] + R, p[1]))
    words(c, p, "hollow sphere", "hollow sphere")


def rod(c, p, at, name, key):
    x0, x1 = p[0] - HALF, p[0] + HALF
    c.rounded_rect(x0, p[1] - 0.035, x1, p[1] + 0.035, 0.02, color="ink", width=style.VECTOR,
                   fill=tint("muted", 0.5))
    axis(c, (at, p[1]), 0.17)
    ph.dimension(c, (x0, p[1] + 0.04), (x1, p[1] + 0.04), "L", offset=0.2)
    words(c, p, name, key)


@figure("s15-11-shapes", size=(4.5, 3.0), alt=ALT)
def shapes(c):
    ring(c, (0.0, DY))
    disc(c, (DX, DY))
    sphere(c, (2 * DX, DY))
    shell(c, (0.0, 0.0))
    rod(c, (DX, 0.0), DX, "rod about its middle", "mid")
    rod(c, (2 * DX, 0.0), 2 * DX - HALF, "rod about one end", "end")
