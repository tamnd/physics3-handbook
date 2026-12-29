"""E4, Chapter 3, fig:fim-bound-current. The bound current of a slab whose magnetization grows across its direction.

The slab lies in the page, magnetized out of it, M = M(x) z with M growing from left to right, x to the right, y up
and z out of the page. Units of the drawing, not to scale. The grey of the slab gets darker to the right with M.
(a) The slab as rows of small square loops of current, 0.8 on a side, in three columns. A loop with its moment out of
the page runs counterclockwise (asserted: the moment I a (x x y) of a loop run counterclockwise is along +z). The
current of a loop is proportional to M at its column, I, 2I and 3I from left to right, and its line is drawn with a
width proportional to it (0.4, 0.8 and 1.2 pt); the marks out of the page at the centres grow with M too. Where two
columns touch, the right side of the left loop carries I_k up and the left side of the right loop carries I_(k+1)
down, so a net current I_(k+1) - I_k = I flows down each boundary (accent arrows): the volume current, the same at
each boundary, as J_b = curl M = -(dM/dx) y is the same everywhere when M grows at a steady rate (asserted with the
curl of M = x z taken by finite differences). The top and bottom sides of loops one above the other carry the same
current in opposite directions and cancel.
(b) The whole slab, 2.4 wide, from x = 0 where M = 0 to x = 2.4, running on above and below (dotted edges), with M
proportional to x (the marks out of the page grow to the right). The volume current J_b (accent arrows, all of the
same length) runs down. On the right edge, where the normal n is +x, the surface current K_b = M x n = M (z x x) =
M y runs up (asserted). On the left edge M = 0 and no current flows. Per unit height, the current down through the
volume, the integral of dM/dx from 0 to 2.4, is M(2.4), the current up the right edge, so the total through any
horizontal cut is zero (asserted).
"""

import numpy as np

from _e4_03c import head
from phb.figlib import FULL, figure, style, tint

Z = np.array([0.0, 0.0, 1.0])
assert np.allclose(np.cross([1.0, 0, 0], [0, 1.0, 0]), Z)          # a loop run counterclockwise has m along +z
assert np.allclose(np.cross(Z, [1.0, 0, 0]), [0, 1.0, 0])          # K_b = M x n is up on the right edge


def m_of(x):
    return x


# curl M for M = m_of(x) z: (dMz/dy, -dMz/dx, 0), by central differences
for x in (0.3, 1.2, 2.1):
    e = 1e-6
    jy = -(m_of(x + e) - m_of(x - e)) / (2 * e)
    assert abs(jy + 1) < 1e-6
WSLAB = 2.4
assert abs(np.trapezoid([1.0] * 101, np.linspace(0, WSLAB, 101)) - m_of(WSLAB)) < 1e-12     # down = up

SIDE, GAP = 0.8, 0.3
COLS = [1, 2, 3]
STEP = SIDE + GAP
assert all(COLS[k + 1] - COLS[k] == 1 for k in range(len(COLS) - 1))      # the same net current at each boundary


def shade(c, x0, x1, y0, y1, m0, m1, n=12):
    """Vertical strips from x0 to x1, darker where M (from m0 to m1, as a share of the largest) is larger."""
    xs = np.linspace(x0, x1, n + 1)
    for i in range(n):
        m = m0 + (m1 - m0) * (i + 0.5) / n
        c.polygon([(xs[i], y0), (xs[i + 1], y0), (xs[i + 1], y1), (xs[i], y1)],
                  fill=tint("muted", 0.95 - 0.3 * m), color=None, layer=0)


def dot_out(c, p, r, color="ink"):
    c.circle(p, r, color=color, width=style.CTRL, fill="white")
    c.circle(p, max(0.012, r * 0.28), color=None, fill=color)


def loop(c, x0, y0, width):
    x1, y1 = x0 + SIDE, y0 + SIDE
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=width, closed=True)
    xm, ym = (x0 + x1) / 2, (y0 + y1) / 2
    for p, d in (((xm, y0), (1, 0)), ((x1, ym), (0, 1)), ((xm, y1), (-1, 0)), ((x0, ym), (0, -1))):
        head(c, p, d, size=0.06, width=width)


ALT = ("Two drawings of a grey slab, magnetized out of the page, whose grey gets darker from left to right. (a) "
       "Three columns of small square loops of current, three loops in each column, all running counterclockwise, "
       "with a dot in a circle at the centre of each for the moment out of the page. The loops of the left column "
       "are drawn with thin lines and marked I, those of the middle column with thicker lines, marked 2I, and those "
       "of the right column thickest, marked 3I; the dots grow from left to right. In the gap between two columns "
       "the right side of the left loop carries current up and the left side of the right loop carries more current "
       "down, and a long accent arrow points down the gap: the net current, the volume current J b = curl M. (b) A "
       "vertical strip of the slab whose edges run on, dotted, above and below the drawing, its left edge marked M = "
       "0, with dots out of the page that grow from left to right. Accent arrows of equal length point down all "
       "across its inside, marked J b. A long accent arrow points up along the right edge, marked K b = M cross n, "
       "with a short arrow n pointing out of the right edge. No arrow runs along the left edge.")


@figure("e4-03-bound-current", size=(FULL, 2.6), panels=2, alt=ALT)
def bound_current(a, b):
    # (a) the loops
    nrow = 3
    x0, y0 = -1.5 * STEP + GAP / 2, -1.5 * STEP + GAP / 2
    a.view(x0 - 0.4, x0 + 3 * STEP + 0.1, y0 - 0.75, y0 + nrow * STEP + 0.25)
    shade(a, x0 - 0.4, x0 + 3 * STEP + 0.1, y0 - 0.75, y0 + nrow * STEP + 0.25, 0.1, 0.9)
    for j, k in enumerate(COLS):
        xl = x0 + j * STEP
        for i in range(nrow):
            yl = y0 + i * STEP
            loop(a, xl, yl, 0.4 * k)
            dot_out(a, (xl + SIDE / 2, yl + SIDE / 2), 0.04 + 0.025 * k)
        a.label((xl + SIDE / 2, y0 + nrow * STEP - GAP), "I" if k == 1 else f"{k}I", pos="above", gap=2)
    for j in range(len(COLS) - 1):
        xg = x0 + j * STEP + SIDE + GAP / 2
        a.arrow((xg, y0 + nrow * STEP - GAP + 0.05), (xg, y0 - 0.2), color="accent", width=style.CURVE)
    a.label((x0 + 1.5 * STEP - GAP / 2, y0 - 0.2), "\\mathbf{J}_\\mathrm{b} = \\nabla\\times\\mathbf{M}",
            pos="below", color="accent", gap=3, halo=True)
    a.caption = "loops of current"

    # (b) the slab
    yb = 1.55
    b.view(-0.75, WSLAB + 1.25, -yb, yb)
    ys = 1.3                                      # the slab runs on: dotted edges beyond the shaded part
    shade(b, 0, WSLAB, -ys, ys, 0.0, 1.0)
    for x in (0, WSLAB):
        b.segment((x, -ys), (x, ys), color="ink", width=style.VECTOR)
        for s in (-1, 1):
            b.segment((x, s * ys), (x, s * yb), color="ink", width=style.VECTOR, dash="dotted")
    for x in (0.3, 0.9, 1.5, 2.1):
        for y in (-1.05, 0.0, 1.05):
            dot_out(b, (x, y), 0.03 + 0.05 * m_of(x) / m_of(WSLAB))
    for x in (0.6, 1.2, 1.8):
        for y in (0.525, -0.525):
            b.arrow((x, y + 0.3), (x, y - 0.3), color="accent", width=style.CURVE)
    b.label((0.6, -0.525), "\\mathbf{J}_\\mathrm{b}", pos="left", color="accent", gap=3, halo=True)
    b.arrow((WSLAB + 0.1, -1.1), (WSLAB + 0.1, 1.1), color="accent", width=style.CURVE)
    b.label((WSLAB + 0.1, 0.55), "\\mathbf{K}_\\mathrm{b}", pos="right", color="accent", gap=3)
    b.label((WSLAB + 0.1, 0.15), "= \\mathbf{M}\\times\\hat{\\mathbf{n}}", pos="right", color="accent", gap=3)
    b.arrow((WSLAB, -0.55), (WSLAB + 0.5, -0.55), color="ink", width=style.VECTOR)
    b.label((WSLAB + 0.5, -0.55), "\\hat{\\mathbf{n}}", pos="below", gap=2)
    b.label((0, 0.5), "\\mathbf{M} = 0", pos="left", gap=3)
    b.caption = "the whole slab"
