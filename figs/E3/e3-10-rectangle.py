"""E3, Chapter 10, fig:dif-rectangle. The far pattern of a rectangular hole.

(a) A rectangular hole a_x = 0.20 mm wide and a_y = 0.10 mm high in an opaque plate, with its dimensions (drawn at
10 units per mm).

(b) Its far pattern on a wall at L = 2.0 m in light of 650 nm, from eq:dif-rectangle with small angles:
I / I0 = sinc^2(beta_x) sinc^2(beta_y), beta_x = pi a_x X / (lambda L), beta_y = pi a_y Y / (lambda L), for X and Y
from -40 to 40 mm. It is shaded on a logarithmic scale from 1e-4 (black) to 1 (white) in 16 equal steps of log I
(logshade of _e3_10b), in cells 0.5 mm wide and 1 mm high (the pattern is twice as coarse up and down), each cell
shaded by I at its centre; cells of one row and one shade are merged, and the black ground is one rectangle. The
zeros lie at X = m lambda L / a_x = 6.5 m mm and Y = 13 m mm, so the central spot is 2 lambda L / a_x = 13.0 mm wide
and 2 lambda L / a_y = 26.0 mm high (asserted), marked by dimensions above and to the right of the picture.
"""

import math

import numpy as np

from _e3_10b import W, logshade, sinc2
from phb.figlib import figure, style
from phb.figlib import physics as ph

LAM, L = 650e-6, 2000.0     # mm
AX, AY = 0.20, 0.10         # mm
WX, WY = 2 * LAM * L / AX, 2 * LAM * L / AY
assert round(WX, 1) == 13.0 and round(WY, 1) == 26.0
XM = 40.0
NX, NY = 160, 80

ALT = ("Two panels. (a) A rectangular hole in an opaque plate, 0.20 millimetres wide and 0.10 millimetres high. "
       "(b) Its far pattern on a wall 2.0 metres away in red light of 650 nanometres, shaded on a logarithmic scale, "
       "X and Y from minus 40 to 40 millimetres: a grid of spots, brightest along the two axes, with a central spot "
       "13 millimetres wide and 26 millimetres high. The spots are twice as far apart up and down as across, so the "
       "pattern is turned a right angle from the shape of the hole.")


def pattern(f):
    xs = -XM + (np.arange(NX) + 0.5) * 2 * XM / NX
    ys = -XM + (np.arange(NY) + 0.5) * 2 * XM / NY
    fx = sinc2(math.pi * AX * xs / (LAM * L))
    fy = sinc2(math.pi * AY * ys / (LAM * L))
    dx, dy = 2 * XM / NX, 2 * XM / NY
    f.c.polygon([f(-XM, -XM), f(XM, -XM), f(XM, XM), f(-XM, XM)], fill="#000000", color=None)
    n = 0
    for j, y in enumerate(ys):
        runs = []
        for i in range(NX):
            col = logshade(float(fx[i] * fy[j]))
            if runs and runs[-1][2] == col:
                runs[-1][1] = i
            else:
                runs.append([i, i, col])
        for i0, i1, col in runs:
            if col == "#000000":
                continue
            # each cell reaches a quarter cell into the next one up and to the right, which is drawn later, so
            # that no seam of the black ground shows between the cells
            x0, x1 = xs[i0] - dx / 2, min(XM, xs[i1] + 0.75 * dx)
            y0, y1 = y - dy / 2, min(XM, y + 0.75 * dy)
            f.c.polygon([f(x0, y0), f(x1, y0), f(x1, y1), f(x0, y1)], fill=col, color=None)
            n += 1
    return n


@figure("e3-10-rectangle", size=(W(1.0), 2.5), panels=2, ratios=(1.0, 1.15), share=False, alt=ALT)
def rectangle(a, b):
    # (a) the hole, 10 units per mm
    hx, hy = 10 * AX / 2, 10 * AY / 2
    a.region([(-1.5, -1.25), (2.9, -1.25), (2.9, 1.25), (-1.5, 1.25)], color="muted", k=0.6, edge="ink",
             width=style.CTRL)
    a.path([(-hx, -hy), (hx, -hy), (hx, hy), (-hx, hy)], color="ink", width=style.CTRL, fill="white", closed=True)
    ph.dimension(a, (hx, -hy - 0.2), (-hx, -hy - 0.2), r"0.20\ \mathrm{mm}", ext=False, color="ink")
    ph.dimension(a, (hx + 0.2, hy), (hx + 0.2, -hy), r"0.10\ \mathrm{mm}", ext=False, color="ink")
    a.caption = "the hole"
    # (b) the pattern
    f = ph.Frame(b, (-XM, XM), (-XM, XM), box=(0, 0, 3.0, 3.0))
    pattern(f)
    f.axes("X", "Y", "mm", "mm", xticks=[-40, -20, 0, 20, 40], yticks=[-40, -20, 0, 20, 40],
           grid=False, over=0.12)
    yt, xr = XM + 4.5, XM + 4.5
    for x in (-WX / 2, WX / 2):
        b.segment(f(x, XM), f(x, yt + 1.5), color="ink", width=style.CONSTR, dash="dotted")
    for y in (-WY / 2, WY / 2):
        b.segment(f(XM, y), f(xr + 1.5, y), color="ink", width=style.CONSTR, dash="dotted")
    ph.dimension(b, f(-WX / 2, yt), f(WX / 2, yt), r"13\ \mathrm{mm}", ext=False, color="ink")
    ph.dimension(b, f(xr, WY / 2), f(xr, -WY / 2), r"26\ \mathrm{mm}", ext=False, color="ink")
    b.caption = "the far pattern"
