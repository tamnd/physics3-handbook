"""E3, Chapter 11, fig:fop-lowpass. An iris in the Fourier plane of a 4f system, and the image, computed.

f_1 = f_2 = 200 mm, lambda = 650 nm, and the mask is the mesh of the opening (period d = 0.10 mm, open squares
0.07 mm wide; MESH_D, MESH_A of _e3_11). Three columns, each with the Fourier plane at the top and the image below.

Top: the Fourier plane, X and Y from -4.2 to 4.2 mm (ticks at -4, 0, 4, so that the dots at 3.9 mm fit), the dots of
the mesh at X, Y = lambda f m/d, lambda f n/d with the irradiance mesh_env(m) mesh_env(n) (mesh_dots of _e3_11), on
the logarithmic scale of logshade, each a soft spot with sigma = 0.08 mm (far larger than the true spot, as in
e3-11-opening). The nearest dots lie at lambda f/d = 1.3 mm and the diagonal ones at 1.84 mm (asserted). An iris of
diameter D passes the frequencies up to f_c = D/(2 lambda f) (eq:fop-lowpass): 11.5 mm^-1 for D = 3.0 mm and 7.7 mm^-1
for D = 2.0 mm (asserted). The card around the iris is drawn grey over the dots (CARD at CARD_OPACITY), with the edge
of the iris in the accent colour: (a) no iris; (b) D = 3.0 mm, which passes the middle dot and the four nearest
(asserted: 5 dots); (c) D = 2.0 mm, which passes the middle dot only (asserted).

Bottom: the image, 4 x 4 periods (0.40 mm square), computed: the mesh sampled with 50 samples a period (mesh_t),
its 2D FFT, the frequencies with f_r <= f_c kept, and the inverse FFT (filtered of _e3_11). With f_1 = f_2 the image
is t(-x, -y), the same as t for this mesh. Each image is shaded on a linear grey scale (linshade) in units of its
own top: (a) the mesh itself (asserted equal to t, to 1e-12); (b) a soft grid with the period of the mesh (asserted:
the same after a shift of one period, top 1.47 and bottom below 1e-5 of the irradiance 1 of an open square); (c)
evenly lit (asserted: the same everywhere to 1e-12, at 0.49^2 = 0.24 of an open square), so it is drawn as one even
white square. Each image has a thin frame, and the period 0.10 mm is marked under (a). The samples lie at x = k d/50
and are drawn half a sample on, which the periodic mesh does not notice.
"""

import math

import numpy as np

from _e3_11 import (CARD, CARD_OPACITY, LAM_MM, MESH_D, W, filtered, linshade, mesh_dots, mesh_t,  # noqa: F401
                    shade_grid)
from phb.figlib import figure, style
from phb.figlib import physics as ph

F = 200.0
SP = LAM_MM * F / MESH_D
assert round(SP, 1) == 1.3 and round(math.sqrt(2) * SP, 2) == 1.84
IRIS = (None, 3.0, 2.0)
FC = {D: D / (2 * LAM_MM * F) for D in IRIS if D}
assert round(FC[3.0], 1) == 11.5 and round(FC[2.0], 1) == 7.7
assert 1 / MESH_D < FC[3.0] < math.sqrt(2) / MESH_D and FC[2.0] < 1 / MESH_D
XM, SIG = 4.2, 0.08
NP, PER = 4, 50
STEP = MESH_D / PER
BOX, GAP = 2.4, 1.05
IY0 = BOX + GAP                   # the bottom of the Fourier plane, drawing units

ALT = ("Three columns, each with a Fourier plane at the top and an image below. The Fourier plane, X and Y from "
       "minus 4.2 to 4.2 mm, shaded on a logarithmic scale, shows on black a square grid of small dots 1.3 mm apart, "
       "brightest in the middle. The image shows 4 by 4 periods of the mesh, 0.40 mm across. (a) No iris: all the "
       "dots, and the image is the sharp mesh, white open squares on black. (b) A round iris 3.0 mm across, the card "
       "outside it grey, passes the middle dot and the four nearest dots: the image is a soft grid of light patches "
       "with the same period. (c) An iris 2.0 mm across passes only the middle dot: the image is evenly lit, a plain "
       "white square in a thin frame.")


def image(D):
    _, t = mesh_t(NP, PER)
    keep = (lambda fx, fy: np.ones_like(fx)) if D is None else \
        (lambda fx, fy: (np.hypot(fx, fy) <= FC[D]).astype(float))
    irr = np.abs(filtered(t, STEP, keep)) ** 2
    if D is None:
        assert np.max(np.abs(irr - t)) < 1e-12
    elif D == 3.0:
        assert np.max(np.abs(irr - np.roll(irr, PER, axis=1))) < 1e-9 and np.ptp(irr) > 1.0
        assert round(float(irr.max()), 2) == 1.47 and float(irr.min()) < 1e-5
    else:
        assert np.ptp(irr) < 1e-12 and round(float(irr.mean()), 2) == 0.24
    return irr / irr.max()


def passed(D):
    return [(m, n) for m in range(-3, 4) for n in range(-3, 4) if D is None or math.hypot(m, n) * SP <= D / 2]


assert len(passed(3.0)) == 5 and passed(2.0) == [(0, 0)]


def card(c, f, r):
    """The card around an iris of radius r: the square of the window with a round hole, as one path that runs
    round the square one way and round the hole the other way."""
    hole = [(r * math.cos(-a), r * math.sin(-a)) for a in np.linspace(0, 2 * math.pi, 121)]
    pts = [(XM, 0.0), (XM, XM), (-XM, XM), (-XM, -XM), (XM, -XM), (XM, 0.0)] + hole
    c.polygon([f(x, y) for x, y in pts], fill=CARD, color=None, opacity=CARD_OPACITY)
    c.circle(f(0.0, 0.0), r * (f(1.0, 0.0)[0] - f(0.0, 0.0)[0]), color="accent", width=style.CTRL)


def column(c, D, first):
    fp = ph.Frame(c, (-XM, XM), (-XM, XM), box=(0.0, IY0, BOX, IY0 + BOX))
    drawn = mesh_dots(fp, XM, SP, SIG)
    assert len(drawn) == 49
    if D is not None:
        card(c, fp, D / 2)
    for t in (-4, 0, 4):
        c.tick(fp(t, -XM), (0, 1))
        c.label(fp(t, -XM), f"{t}", pos="below", size="footnotesize", gap=2.6, tick=True)
        c.tick(fp(-XM, t), (1, 0))
        c.label(fp(-XM, t), f"{t}", pos="left", size="footnotesize", gap=2.6, tick=True)
    c.label((BOX / 2, IY0 - 0.42), r"X\;(\mathrm{mm})", pos="below", gap=2)
    c.label((-0.33, IY0 + BOX + 0.32), "Y", pos="center", gap=0)
    fi = ph.Frame(c, (0.0, NP * MESH_D), (0.0, NP * MESH_D), box=(0.0, 0.0, BOX, BOX))
    irr = image(D)
    xs = (np.arange(NP * PER) + 0.5) * STEP
    if D == 3.0:                              # the soft grid, on cells of two by two samples
        irr = irr.reshape(NP * PER // 2, 2, NP * PER // 2, 2).mean(axis=(1, 3))
        xs = xs.reshape(-1, 2).mean(axis=1)
    shade_grid(fi, xs, xs, irr, linshade)
    c.path([(0, 0), (BOX, 0), (BOX, BOX), (0, BOX)], color="ink", width=style.CONSTR, closed=True)
    if first:
        c.text((BOX, IY0 + BOX), "log scale", pos="above left", gap=2)
        ph.dimension(c, fi(MESH_D * 2.15, 0.0) + np.array([0.0, -0.22]), fi(MESH_D * 1.15, 0.0) +
                     np.array([0.0, -0.22]), r"0.10\ \mathrm{mm}", ext=False, color="ink")
    c.view(-0.62, BOX + 0.12, -0.75, IY0 + BOX + 0.5)


@figure("e3-11-lowpass", size=(W(1.0), 3.5), panels=3, share=False, alt=ALT)
def lowpass(a, b, c):
    for cv, D, cap in ((a, None, "no iris"), (b, 3.0, "iris 3.0 mm"), (c, 2.0, "iris 2.0 mm")):
        column(cv, D, cv is a)
        cv.caption = cap
