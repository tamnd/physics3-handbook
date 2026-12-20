"""M2, Chapter 10, fig:dsp-chain-model. (a) The chain of beads of Chapter 5: beads of mass m, a distance a apart,
joined by links of spring constant kappa. (b) A travelling wave on a beaded cord with lambda = 4a, k a = pi/2, at
one time: each bead moves across the cord, and the sine curve through the beads is the wave. (c) The shortest wave,
k = pi/a, lambda = 2a: neighbouring beads move in opposite directions."""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

ALT = ("Top: a row of beads of mass m, a distance a apart, joined by springs of spring constant kappa. Middle: the "
       "beads displaced across the row in a wave of wavelength 4 a; a sine curve passes through them. Bottom: the "
       "shortest wave, of wavelength 2 a, in which each bead is displaced opposite to its neighbours.")

R = 0.13
N = 9


def beads(c, y0, disp, k):
    xs = np.arange(N) * 1.0
    ys = y0 + disp * np.sin(k * xs + 0.0)
    if k:
        xx = np.linspace(-0.3, N - 0.7, 300)
        c.path([(x, y0 + disp * np.sin(k * x)) for x in xx], color="mutedtext", width=style.CONSTR, dash="dashed")
    c.path([(x, y) for x, y in zip(xs, ys)], color="ink", width=style.CTRL)
    for x, y in zip(xs, ys):
        ph.ball(c, (x, y), r=R, fill="accent", k=0.45)
    c.path([(-0.5, y0), (N - 0.5, y0)], color="mutedtext", width=style.CONSTR, dash="dotted")


@figure("m2-10-chain-model", size=(FULL, 2.9), alt=ALT)
def chain_model(c):
    # (a) masses and springs
    y = 3.5
    for i in range(N):
        if i < N - 1:
            ph.spring(c, (i + R, y), (i + 1 - R, y), coils=5, width=0.18, lead=0.08)
        ph.ball(c, (i, y), r=R, fill="accent", k=0.45)
    c.label((0, y), "m", pos="below", gap=6)
    c.label((1.5, y + 0.12), "\\kappa", pos="above", gap=4)
    ph.dimension(c, (3, y - 0.45), (4, y - 0.45), label="a")
    c.text((N + 0.1, y), "(a) at rest", pos="right")
    # (b) lambda = 4 a
    beads(c, 1.9, 0.42, math.pi / 2)
    c.text((N + 0.1, 1.9), "(b) $\\lambda = 4a$", pos="right")
    # (c) k = pi/a: alternate beads
    xs = np.arange(N) * 1.0
    ys = 0.35 + 0.32 * np.cos(math.pi * xs)
    c.path([(x, yy) for x, yy in zip(xs, ys)], color="ink", width=style.CTRL)
    for x, yy in zip(xs, ys):
        ph.ball(c, (x, yy), r=R, fill="accent", k=0.45)
    c.path([(-0.5, 0.35), (N - 0.5, 0.35)], color="mutedtext", width=style.CONSTR, dash="dotted")
    c.text((N + 0.1, 0.35), "(c) $\\lambda = 2a$", pos="right")
