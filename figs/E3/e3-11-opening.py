"""E3, Chapter 11, fig:fop-opening. A mesh in red laser light, its focal plane, and its image through a slot.

lambda = 650 nm, a lens of f = 200 mm, a mesh of crossed wires with the period d = 0.10 mm and open squares
a = 0.07 mm wide (wires 0.03 mm).

(a) Four by four periods of the mesh, in units of d: open squares light on a dark ground, each square from 0.15 d
to 0.85 d of its period, with the period "0.10 mm" marked above and a square "0.07 mm" below.

(b) The focal plane, X and Y from -6 to 6 mm. The mesh is a grid of open squares, so its transform is the grid of
dots at X, Y = lambda f m/d, lambda f n/d (lambda f/d = 1.30 mm, asserted) under the envelope of one square,
    I(m, n) / I(0, 0) = sinc^2(pi a m/d) sinc^2(pi a n/d),
whose first zero lies at lambda f/a = 1.857 mm (asserted): the dots of m = 1, 2, 3, 4 have 0.1353, 0.0468, 0.0022
and 0.0045 of the middle one along each axis. Each dot is a Gaussian spot, I(m, n) exp(-r^2/(2 sigma^2)). The beam
of radius w = 5 mm would make spots of the 1/e^2 radius lambda f/(pi w) = 8.3 micrometres, too small to see here;
they are drawn with sigma = 0.06 mm (the 1/e^2 radius 0.12 mm), about 15 times larger. The shading is logarithmic,
from 1e-4 (black) to 1 (white) in the 16 steps of logshade (_e3_11), with the spots drawn as discs at the radii
where the profile crosses the steps (soft_dot); the dots of m, n = -4..4 lie in the window, and those under 1e-4
stay black. Two dashed white lines at Y = +-0.45 mm mark the slot that passes the middle row.

(c) The image when only the middle row passes, computed: the mesh sampled on 400 x 400 points (100 per period,
4 periods each way), its 2D FFT, all of the row f_y = 0 kept and the rest set to zero, and the inverse FFT. The
field is then the mean of t over y, 0.7 in the open columns and 0 under the vertical wires, the same on every row
(asserted to 1e-12), so the irradiance is 0.49 in vertical bands 0.07 mm wide, 0.10 mm apart, and 0 between
them. It is drawn white where the irradiance is above half its top and black elsewhere, over the same 4 periods
as (a).
"""

import math

import numpy as np

from _e3_11 import LAM_MM, W, logshade, sinc2, soft_dot  # noqa: F401
from phb.figlib import figure, style
from phb.figlib import physics as ph

F, D, A = 200.0, 0.10, 0.07       # mm
SPACING, ZERO = LAM_MM * F / D, LAM_MM * F / A
assert round(SPACING, 2) == 1.30 and round(ZERO, 3) == 1.857
W_BEAM = 5.0
assert round(LAM_MM * F / (math.pi * W_BEAM) * 1e3, 1) == 8.3
SIG = 0.06
XM = 6.0
MS = range(-4, 5)
assert max(MS) * SPACING < XM < (max(MS) + 1) * SPACING
ENV = {m: float(sinc2(math.pi * A * m / D)) for m in MS}
assert [round(ENV[m], 4) for m in range(5)] == [1.0, 0.1353, 0.0468, 0.0022, 0.0045]
YS = 0.45
NP, PER = 4, 100
O0, O1 = (D - A) / 2 / D, (D + A) / 2 / D      # an open square, in units of d within its period

ALT = ("Three square panels. (a) Four by four periods of a mesh of crossed wires: white open squares on a dark "
       "ground, the period marked 0.10 mm and a square 0.07 mm. (b) The focal plane of a lens of 200 mm in red "
       "laser light of 650 nm, X and Y from minus 6 to 6 mm, shaded on a logarithmic scale: on black, a square grid "
       "of small round dots 1.3 mm apart, the middle one brightest and the others fainter outwards along the two "
       "axes. Two dashed lines close above and below the middle row mark a slot. (c) The image when only that row "
       "gets through: white vertical bands, 0.07 mm wide and 0.10 mm apart, on black, with no horizontal lines.")


def mesh_t():
    x = (np.arange(NP * PER) + 0.5) / PER
    fr = x - np.floor(x)
    t1 = ((fr > O0) & (fr < O1)).astype(float)
    return x, np.outer(t1, t1)


def row_image():
    x, t = mesh_t()
    spec = np.fft.fft2(t)
    keep = np.zeros_like(spec)
    keep[0, :] = spec[0, :]
    irr = np.abs(np.fft.ifft2(keep)) ** 2
    assert np.max(np.abs(irr - irr[0][None, :])) < 1e-12
    fr = x - np.floor(x)
    opn = (fr > O0) & (fr < O1)
    assert np.max(np.abs(irr[0][opn] - 0.49)) < 1e-12 and np.max(irr[0][~opn]) < 1e-12
    return x, irr[0] / irr[0].max()


def bands(prof, x):
    on = prof > 0.5
    out, i = [], 0
    while i < len(on):
        if on[i]:
            j = i
            while j + 1 < len(on) and on[j + 1]:
                j += 1
            out.append((x[i] - 0.5 / PER, x[j] + 0.5 / PER))
            i = j + 1
        else:
            i += 1
    return out


def ground(c):
    c.polygon([(0, 0), (NP, 0), (NP, NP), (0, NP)], fill="#000000", color=None)


@figure("e3-11-opening", size=(W(1.0), 2.15), panels=3, ratios=(1.0, 1.45, 1.0), share=False, alt=ALT)
def opening(a, b, c):
    # (a) the mesh, in units of d
    ground(a)
    for i in range(NP):
        for j in range(NP):
            a.polygon([(i + O0, j + O0), (i + O1, j + O0), (i + O1, j + O1), (i + O0, j + O1)], fill="white",
                      color=None)
    yt, yb = NP + 0.3, -0.3
    for x in (1 + O0, 2 + O0):
        a.segment((x, NP), (x, yt + 0.12), color="ink", width=style.CONSTR)
    for x in (1 + O0, 1 + O1):
        a.segment((x, 0), (x, yb - 0.12), color="ink", width=style.CONSTR)
    ph.dimension(a, (1 + O0, yt), (2 + O0, yt), r"0.10\ \mathrm{mm}", ext=False, color="ink")
    ph.dimension(a, (1 + O1, yb), (1 + O0, yb), r"0.07\ \mathrm{mm}", ext=False, color="ink")
    a.caption = "the mesh"
    # (b) the focal plane
    f = ph.Frame(b, (-XM, XM), (-XM, XM), box=(0, 0, 3.0, 3.0))
    b.polygon([f(-XM, -XM), f(XM, -XM), f(XM, XM), f(-XM, XM)], fill="#000000", color=None)
    for m in MS:
        for n in MS:
            soft_dot(f, m * SPACING, n * SPACING, ENV[m] * ENV[n], SIG)
    for y in (-YS, YS):
        b.path([f(-XM, y), f(XM, y)], color="white", width=style.CTRL, dash="dashed")
    f.axes("X", "Y", "mm", "mm", xticks=[-6, -3, 0, 3, 6], yticks=[-6, -3, 0, 3, 6], grid=False, over=0.12)
    b.text(f(XM, XM), "log scale", pos="above left", gap=3)
    b.caption = "the focal plane"
    # (c) the image through the slot
    x, prof = row_image()
    ground(c)
    for x0, x1 in bands(prof, x):
        c.polygon([(x0, 0), (x1, 0), (x1, NP), (x0, NP)], fill="white", color=None)
    c.view(-0.05, NP + 0.05, yb - 0.45, yt + 0.45)
    a.view(-0.05, NP + 0.05, yb - 0.45, yt + 0.45)
    c.caption = "the image"
