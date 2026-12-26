"""E3, Chapter 8, fig:coh-speckle. A simulated model of speckle, not measured data.

The model: a rough round spot of diameter D is a disc of cells on a square grid of N x N cells, each lit cell sending
a wave of amplitude 1 and a random phase, uniform in [0, 2 pi) (numpy default_rng with a fixed seed). The field far
away (the Fraunhofer limit, a screen at the distance z) is the discrete Fourier transform of the grid, and the
irradiance is |E|^2. One cell of the transform is lambda z / (N a) on the screen, a the size of a cell of the spot,
so the grains, of size lambda z / D (eq:coh-speckle), are N / (D / a) cells of the transform wide.

- (a) N = 256 and a spot D = 32 cells across, so the grains are 256 / 32 = 8 cells wide (asserted). The picture shows
  a square of 64 x 64 cells of the screen, bright for much light: the grey is linear in I / Ibar up to 3, and white
  above 3, in 10 steps (cells with the same step on one row are drawn as one strip; black is the background). The
  bar under the picture is 8 cells long, the grain size lambda z / D.
- (b) A larger run for the statistics: N = 1024 and D = 512 cells (grains 2 cells wide), 1024^2 points of the
  screen. The mean irradiance is the number M of lit cells, by Parseval's theorem (asserted to 1e-9), so that the
  mean of I / Ibar is 1. The histogram of I / Ibar in bins of 0.25 from 0 to 5, as the share of the points per unit
  of I / Ibar, against the density e^{-I/Ibar} of fully developed speckle; the bins of the histogram are drawn as
  bars, the curve in the accent. The first 8 bins (I / Ibar up to 2) agree with the mean of e^{-I/Ibar} over each
  bin to 2 percent (asserted; the seed gives under 1 percent).
"""

import math

import numpy as np

from _e3_07 import W
from phb.figlib import figure, style
from phb.figlib import physics as ph


def speckle(n, d, seed):
    """The irradiance |E|^2 of the far field of a disc of d cells across on an n x n grid of random phases, and the
    number of lit cells."""
    rng = np.random.default_rng(seed)
    y, x = np.mgrid[0:n, 0:n] - (n - 1) / 2
    disc = x ** 2 + y ** 2 <= (d / 2) ** 2
    e = np.zeros((n, n), complex)
    e[disc] = np.exp(2j * math.pi * rng.random(int(disc.sum())))
    return np.abs(np.fft.fft2(e)) ** 2, int(disc.sum())


# ---------------------------------------------------------------------------------------------- (a) the picture
N_IMG, D_IMG, SHOW = 256, 32, 64
GRAIN = N_IMG / D_IMG                       # cells of the screen per grain
I_IMG, M_IMG = speckle(N_IMG, D_IMG, 1)
U_IMG = I_IMG / I_IMG.mean()
STEPS, TOP = 10, 3.0
SIDE = 1.85                                 # the drawn side of the picture
CELL = SIDE / SHOW
LAP = 0.002                                 # the strips overlap a little, so that no hairline shows between them

# ---------------------------------------------------------------------------------------------- (b) the statistics
I_ST, M_ST = speckle(1024, 512, 2)
U_ST = I_ST / I_ST.mean()
EDGES = np.arange(0.0, 5.0 + 1e-9, 0.25)
COUNTS, _ = np.histogram(U_ST, EDGES)
DENS = COUNTS / U_ST.size / 0.25
EXPECT = (np.exp(-EDGES[:-1]) - np.exp(-EDGES[1:])) / 0.25

# ---------------------------------------------------------------------------------------------- checks
assert GRAIN == 8.0
assert abs(I_IMG.mean() / M_IMG - 1) < 1e-9 and abs(I_ST.mean() / M_ST - 1) < 1e-9
assert abs(U_ST.mean() - 1) < 1e-12
assert np.all(np.abs(DENS[:8] / EXPECT[:8] - 1) < 0.02), DENS[:8] / EXPECT[:8] - 1
assert U_ST.max() > 5

ALT = ("Two panels of a simulated model of speckle. (a) A square picture of the irradiance on a screen lit from a "
       "rough round spot: a random pattern of bright grains of many sizes and brightnesses on a dark ground, with "
       "dark gaps between them. A bar under the picture shows the grain size lambda z over D; the grains are about "
       "that wide. (b) A histogram of the share of the points of the screen against their irradiance over the mean, "
       "from 0 to 5, with the curve e to the minus I over I bar. The bars follow the curve: the share is largest for "
       "the darkest points and falls by a factor e for each step of 1 in I over I bar, so a few points are three or "
       "four times brighter than the mean.")


@figure("e3-08-speckle", size=(W(1.0), 2.45), panels=2, share=True, ratios=(1.0, 1.55), alt=ALT)
def speckle_fig(a, b):
    # ------------------------------------------------------------------------------------- (a) the picture
    a.path([(0, 0), (SIDE, 0), (SIDE, SIDE), (0, SIDE)], color=None, closed=True, fill="#000000", layer=1)
    steps = np.floor(np.clip(U_IMG[:SHOW, :SHOW] / TOP, 0.0, 1.0) * STEPS + 0.5).astype(int)
    for j in range(SHOW):
        row = steps[j]
        i = 0
        while i < SHOW:
            k = i
            while k + 1 < SHOW and row[k + 1] == row[i]:
                k += 1
            if row[i] > 0:
                v = round(255 * row[i] / STEPS)
                x0, x1 = CELL * i - LAP, CELL * (k + 1) + LAP
                y0, y1 = CELL * j - LAP, CELL * (j + 1) + LAP
                a.path([(max(x0, 0), max(y0, 0)), (min(x1, SIDE), max(y0, 0)), (min(x1, SIDE), min(y1, SIDE)),
                        (max(x0, 0), min(y1, SIDE))], color=None, closed=True, fill=f"#{v:02X}{v:02X}{v:02X}",
                       layer=1)
            i = k + 1
    a.path([(0, 0), (SIDE, 0), (SIDE, SIDE), (0, SIDE)], color="ink", width=style.CTRL, closed=True)
    yb, wb = -0.16, GRAIN * CELL
    a.segment((0, yb), (wb, yb), color="ink", width=style.VECTOR)
    for x in (0, wb):
        a.segment((x, yb - 0.05), (x, yb + 0.05), color="ink", width=style.CTRL)
    a.label((wb, yb), r"\lambda z/D", pos="right", gap=3)
    a.caption = "the irradiance"
    # ------------------------------------------------------------------------------------- (b) the histogram
    f = ph.Frame(b, (0, 5), (0, 1.05), box=(0, 0, 2.9, SIDE))
    f.axes(r"I/\bar I", "", xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 0.5, 1], grid=False)
    for lo, hi, h in zip(EDGES[:-1], EDGES[1:], DENS):
        b.path([f(lo, 0), f(hi, 0), f(hi, h), f(lo, h)], color="ink", width=style.CONSTR, closed=True,
               fill="muted!30")
    xs = np.linspace(0, 5, 251)
    f.curve((xs, np.exp(-xs)), color="accent", width=style.CURVE)
    b.label(f(1.2, math.exp(-1.2)), r"e^{-I/\bar I}", pos="above right", color="accent", gap=6)
    b.text(f(0, 1.05) + (0, 0.25), "share", pos="above", gap=2)
    b.caption = "the share of the points"
