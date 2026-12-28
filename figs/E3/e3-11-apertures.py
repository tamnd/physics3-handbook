"""E3, Chapter 11, fig:fop-apertures. Four openings and their far patterns, computed, on a logarithmic scale.

Each column: at the top the opening, white on black, in a box 0.25 mm across (6.4 drawing units per mm; the box
is marked "0.25 mm" in (a)); below it |T|^2 / |T(0, 0)|^2 against f_x and f_y from -40 to 40 mm^-1, from the
transforms of _e3_11 at the centres of 96 x 96 cells (0.833 mm^-1 wide, so that no cell centre falls on an axis),
shaded on a logarithmic scale from 1e-4 (black) to 1 (white) in the 16 steps of logshade (shade_grid). The four
panels have one window, so they are drawn to one scale; the ticks -40, 0, 40 are marked on each.

(a) A square 0.10 mm wide: sinc^2(pi a f_x) sinc^2(pi a f_y), the first zeros at f_x = 1/a = 10 mm^-1 (asserted).
(b) A round hole 0.10 mm across: the Airy pattern airy(pi D f_r), the first dark ring at f_r = 1.2197/D =
    12.2 mm^-1 (asserted).
(c) An equilateral triangle with sides of 0.10 mm, a side at the bottom: the exact transform of a polygon, the
    sum over its three edges (polygon_T). Its pattern has six arms, each at right angles to a side, and is the same
    after a half turn, I(-f) = I(f), though the triangle is not (asserted on the cells, to 1e-9 of the top), but
    not after a quarter turn (asserted).
(d) Two round holes 0.05 mm across with their centres 0.15 mm apart along x: the Airy pattern of one hole times the
    fringes of the pair, airy(pi D f_r) cos^2(pi s f_x), the fringes 1/s = 6.67 mm^-1 apart (asserted) and the
    first dark ring of one hole at 24.4 mm^-1.
"""

import math

import numpy as np

from _e3_11 import AIRY_ZERO, W, airy, circle_T, polygon_T, shade_grid, slit_T, triangle
from phb.figlib import figure
from phb.figlib import physics as ph

FM, NC = 40.0, 96
FS = -FM + (np.arange(NC) + 0.5) * 2 * FM / NC
BOX = 2.4                     # the side of a pattern, drawing units
GAP = 0.75
OB = 1.6                      # the side of the box of an opening, for 0.25 mm
K = OB / 0.25                 # drawing units per mm
OY0 = BOX + GAP               # the bottom of the box of an opening
OX0 = (BOX - OB) / 2
S, D, D2, SEP = 0.10, 0.10, 0.05, 0.15
assert abs(slit_T(1 / S, S)) < 1e-15 and round(1 / S) == 10
assert round(AIRY_ZERO / D, 1) == 12.2 and abs(circle_T(AIRY_ZERO / D, D)) < 1e-6
assert round(1 / SEP, 2) == 6.67

ALT = ("Four columns. In each, at the top, a small opening drawn white on black in a box 0.25 mm across, and below "
       "it its far pattern, shaded on a logarithmic scale against f x and f y from minus 40 to 40 per mm. (a) A "
       "square 0.10 mm wide: a bright centre with two arms of spots along the two axes. (b) A round hole 0.10 mm "
       "across: a bright disc inside faint rings. (c) An equilateral triangle with sides of 0.10 mm: a bright "
       "centre with six arms like a star, the same after a half turn. (d) Two round holes 0.05 mm across, side by "
       "side, 0.15 mm apart: a wider disc and rings, crossed by upright dark fringes.")


def pattern(kind):
    fx, fy = np.meshgrid(FS, FS)
    fr = np.hypot(fx, fy)
    if kind == "square":
        return (slit_T(fx, S) * slit_T(fy, S) / S ** 2) ** 2
    if kind == "round":
        return airy(math.pi * D * fr)
    if kind == "triangle":
        t = polygon_T(fx, fy, triangle(S))
        v = np.abs(t) ** 2 / (math.sqrt(3) / 4 * S * S) ** 2
        assert np.max(np.abs(v - v[::-1, ::-1])) < 1e-9
        assert np.max(np.abs(v - v.T)) > 1e-3          # not the same after a quarter turn
        return v
    return airy(math.pi * D2 * fr) * np.cos(math.pi * SEP * fx) ** 2


def opening(c, kind):
    x0, y0 = OX0, OY0
    c.polygon([(x0, y0), (x0 + OB, y0), (x0 + OB, y0 + OB), (x0, y0 + OB)], fill="#000000", color=None)
    cx, cy = x0 + OB / 2, y0 + OB / 2
    if kind == "square":
        h = K * S / 2
        c.polygon([(cx - h, cy - h), (cx + h, cy - h), (cx + h, cy + h), (cx - h, cy + h)], fill="white", color=None)
    elif kind == "round":
        c.circle((cx, cy), K * D / 2, fill="white", color=None)
    elif kind == "triangle":
        c.polygon([(cx + K * x, cy + K * y) for x, y in triangle(S)], fill="white", color=None)
    else:
        for sx in (-SEP / 2, SEP / 2):
            c.circle((cx + K * sx, cy), K * D2 / 2, fill="white", color=None)


def panel(c, kind, first):
    f = ph.Frame(c, (-FM, FM), (-FM, FM), box=(0.0, 0.0, BOX, BOX))
    shade_grid(f, FS, FS, pattern(kind))
    for t in (-40, 0, 40):
        c.tick(f(t, -FM), (0, 1))
        c.label(f(t, -FM), f"{t}", pos="below", size="footnotesize", gap=2.6, tick=True)
        c.tick(f(-FM, t), (1, 0))
        c.label(f(-FM, t), f"{t}", pos="left", size="footnotesize", gap=2.6, tick=True)
    c.label((BOX / 2, -0.42), r"f_x\ (\mathrm{mm^{-1}})", pos="below", gap=2)
    c.label((-0.33, BOX + 0.32), r"f_y", pos="center", gap=0)
    opening(c, kind)
    if first:
        ph.dimension(c, (OX0, OY0 + OB + 0.2), (OX0 + OB, OY0 + OB + 0.2), r"0.25\ \mathrm{mm}", ext=False,
                     color="ink")
        c.text((BOX, BOX), "log scale", pos="above left", gap=2)
    c.view(-0.62, BOX + 0.12, -1.05, OY0 + OB + 0.95)


@figure("e3-11-apertures", size=(W(1.0), 2.9), panels=4, share=False, alt=ALT)
def apertures(a, b, c, d):
    for cv, kind, cap in ((a, "square", "square"), (b, "round", "round hole"), (c, "triangle", "triangle"),
                          (d, "two", "two holes")):
        panel(cv, kind, cv is a)
        cv.caption = cap
