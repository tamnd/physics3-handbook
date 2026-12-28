"""E3, Chapter 11, fig:fop-mesh. A mesh as a convolution, and its pattern in the focal plane of a lens, computed.

All six panels are drawn at one scale of the drawing (share=True).

Top row, the masks, at one scale (one unit of the drawing = 0.1 mm), over a square 0.4 mm wide (four periods):
(a) one square hole A = 0.07 mm wide, white in a grey plate; (b) a square grid of spikes D = 0.10 mm apart, drawn as
ink dots; (c) the mesh, their convolution, a grey plate with square holes A wide on the grid of (b).

Bottom row, the patterns in the focal plane of a lens of F = 200 mm in light of LAM = 650 nm, for X and Y from -6 to
6 mm, all on one logarithmic scale from 1e-4 (black) to 1 (white) in 16 equal steps of log I (logshade of _e3_10b),
noted "log scale" at the top left of (f), where (d) names its Y axis (only (d) names Y; each frame names X under
it):
(d) the pattern of one hole, sinc^2(pi A X / (LAM F)) sinc^2(pi A Y / (LAM F)), in cells 0.1 mm square, each shaded by
    I at its centre. Its first zeros lie LAM F / A = 1.857 mm from the centre (asserted), marked by an arrow right of
    the frame from Y = 0 to the first dark line, labelled 1.86 (mm).
(e) the pattern of the grid of spikes, a square grid of dots LAM F / D = 1.30 mm apart (asserted), all equal (white),
    for |X|, |Y| up to 5.2 mm. A real mesh is wide but finite, so each dot is drawn with a small width: a Gaussian
    profile with SIGMA = 0.1 mm, drawn by soft_dot of _e3_11 (helper A's), as in e3-11-opening.
(f) their product, the pattern of the mesh: the dots of (e), each with the peak of the pattern of (d) at its centre.
    The dots (3, 3), (4, 4) and their like fall below 1e-4 and stay black.
"""

import math

import numpy as np

from _e3_11 import soft_dot
from _e3_11b import W, logshade, sinc, shade_grid
from phb.figlib import figure, style
from phb.figlib import physics as ph

LAM, F = 650e-6, 200.0            # mm
A, D = 0.07, 0.10                 # mm
ZERO = LAM * F / A
STEP = LAM * F / D
assert round(ZERO, 3) == 1.857 and round(ZERO, 2) == 1.86
assert round(STEP, 2) == 1.30
LO = 1e-4
XM = 6.0
NC = 120
SIGMA = 0.1                       # mm, the width of a dot
KS = range(-4, 5)
TK = [-6, -3, 0, 3, 6]
BOX = (0.0, 0.0, 3.4, 3.4)


def env(x, y):
    return sinc(math.pi * A * np.asarray(x) / (LAM * F)) ** 2 * sinc(math.pi * A * np.asarray(y) / (LAM * F)) ** 2


ALT = ("Six panels in two rows. Top row, three masks at one scale, each a square 0.4 millimetres wide: (a) one "
       "square hole 0.07 millimetres wide in a grey plate; (b) a square grid of 16 dots, the spikes, 0.10 millimetres "
       "apart; (c) the mesh, a grey plate with 16 square holes on that grid. Bottom row, the pattern of each in the "
       "focal plane of a lens of 200 millimetres in red light of 650 nanometres, X and Y from minus 6 to 6 "
       "millimetres, shaded on a logarithmic scale: (d) the pattern of one hole, a bright square centre with dark "
       "lines 1.86 millimetres from it and fainter spots along the two axes; (e) a square grid of equal bright dots "
       "1.3 millimetres apart; (f) the pattern of the mesh, the same grid of dots, bright at the centre and fading "
       "outwards as the pattern of one hole.")


def mask(c, holes, plate=True):
    """A square 0.4 mm wide (4 units), grey with white square holes (centres in units), or white."""
    sq = [(-2, -2), (2, -2), (2, 2), (-2, 2)]
    if plate:
        c.region(sq, color="muted", k=0.6)
    c.path(sq, color="ink", width=style.CONSTR, closed=True)
    h = 10 * A / 2
    for x, y in holes:
        c.polygon([(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)], fill="white", color="ink",
                  width=style.CONSTR)


def plane(c):
    return ph.Frame(c, (-XM, XM), (-XM, XM), box=BOX)


def axes(c, f, yname=True):
    f.axes("", "Y" if yname else "", "", "mm", xticks=TK, yticks=TK, grid=False, over=(0.15, 0.45))
    c.label(f(0, -XM) + (0, -0.42), ph.quantity("X", "mm"), pos="below", gap=1)


@figure("e3-11-mesh", size=(W(1.0), 3.6), panels=6, cols=3, share=True, alt=ALT)
def mesh(a, b, c, d, e, g):
    grid = [(x, y) for x in (-1.5, -0.5, 0.5, 1.5) for y in (-1.5, -0.5, 0.5, 1.5)]
    # ------------------------------------------------------------------------------------- the masks
    mask(a, [(0.0, 0.0)])
    a.caption = "one hole"
    mask(b, [], plate=False)
    for p in grid:
        b.point(p, r=1.8)
    b.caption = "spikes"
    mask(c, grid)
    c.caption = "the mesh"
    # ------------------------------------------------------------------------------------- (d) one hole
    xs = -XM + (np.arange(NC) + 0.5) * 2 * XM / NC
    fd = plane(d)
    shade_grid(d, fd, xs, xs, env(xs[None, :], xs[:, None]), lambda v: logshade(v, LO))
    axes(d, fd)
    xd = XM + 1.0
    d.path([fd(xd, 0), fd(xd, ZERO)], color="ink", width=style.CONSTR, arrow="<->")
    for y in (0, ZERO):
        d.segment(fd(XM, y), fd(xd + 0.4, y), color="ink", width=style.CONSTR)
    d.label(fd(xd, ZERO / 2), "1.86", pos="right", gap=1.5)
    d.caption = "one hole"
    # ------------------------------------------------------------------------------------- (e) the grid of dots
    fe = plane(e)
    e.polygon([fe(-XM, -XM), fe(XM, -XM), fe(XM, XM), fe(-XM, XM)], fill="#000000", color=None)
    for i in KS:
        for j in KS:
            soft_dot(fe, i * STEP, j * STEP, 1.0, SIGMA, LO)
    axes(e, fe, yname=False)
    e.caption = "the grid"
    # ------------------------------------------------------------------------------------- (f) the mesh
    ff = plane(g)
    g.polygon([ff(-XM, -XM), ff(XM, -XM), ff(XM, XM), ff(-XM, XM)], fill="#000000", color=None)
    for i in KS:
        for j in KS:
            soft_dot(ff, i * STEP, j * STEP, float(env(i * STEP, j * STEP)), SIGMA, LO)
    axes(g, ff, yname=False)
    g.text(ff(-XM, XM) + (0.0, 0.45), "log scale", pos="right", gap=4)
    g.caption = "the mesh"
