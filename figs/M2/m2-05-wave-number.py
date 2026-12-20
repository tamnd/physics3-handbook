"""M2, Chapter 5, fig:chn-wave-number. Mode 3 of a chain of ten masses at one instant: dots at u_j = sin(3 j pi/11)
and the curve sin kx with k = 3 pi/L, L = 11a. One wavelength lambda = 2L/3 is marked (from x = 0 to 22a/3), and the
phase kx grows by ka = 3 pi/11 from one block to the next."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A sine curve between two walls 11 spacings apart, with three half waves, and ten dots on it, one for each "
       "block. A double arrow above the curve marks one wavelength, lambda equals 2 L over 3, from the left wall to "
       "the second crossing. Below the axis, the spacing a between two blocks is marked, where the phase k x grows "
       "by k a.")

N = 10
L = N + 1
K = 3 * math.pi / L


@figure("m2-05-wave-number", size=(FULL, 2.0), alt=ALT)
def wave_number(c):
    c.view(-0.6, L + 0.6, -1.75, 1.75)
    c.path([(0, 0), (L, 0)], color="muted", width=style.CONSTR, dash="dotted")
    for x in (0, L):
        c.path([(x, -0.7), (x, 0.7)], color="ink", width=style.AXIS)
    xs = np.linspace(0, L, 241)
    c.curve(list(zip(xs, np.sin(K * xs))), color="accent", width=style.VECTOR)
    for j in range(1, N + 1):
        c.point((j, math.sin(K * j)), r=2.2)
    c.label((L * 0.84, math.sin(K * L * 0.84)), r"\sin kx", pos="below left", color="accent")
    lam = 2 * L / 3
    c.arrow((0, 1.35), (lam, 1.35), both=True, color="ink", width=style.CTRL)
    c.label((lam / 2, 1.35), r"\lambda = 2L/3", pos="above")
    for x in (0, lam):
        c.path([(x, 0.1), (x, 1.45)], color="muted", width=style.CONSTR)
    ph.dimension(c, (5, -1.4), (6, -1.4), r"a")
    c.text((6.15, -1.4), "the phase $kx$ grows by $ka$", pos="right")
    c.label((L, -0.7), "L", pos="below")
    c.label((0, -0.7), "0", pos="below")
