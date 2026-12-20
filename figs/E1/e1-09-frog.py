"""E1, Chapter 9, fig:mmt-frog. A model of the magnet that floated a frog (Berry and Geim 1997): a thin solenoid of
radius 3 cm and length 12 cm with 16 T at its centre (the real magnet is a thick Bitter coil, so the numbers are of
the right size only). (a) B on the axis against the height z above the centre. (b) -B dB/dz against z. Water
(chi_m = -9.0e-6) floats where -B dB/dz = mu_0 rho g/|chi_m| = 1.37e3 T^2/m (dashed). The level is crossed twice;
the frog floats at the upper crossing, z = 7.1 cm, B = 5.6 T (assert), where the push falls off with height, so a
frog that rises is pushed less and comes back."""

import math

import numpy as np
from _e1_03 import Frame

from phb.figlib import FULL, figure, style

A, L, B0 = 0.03, 0.06, 16.0
MU0, RHO, G, CHI = 4e-7 * math.pi, 1000.0, 9.81, 9.0e-6
LEVEL = MU0 * RHO * G / CHI
assert abs(LEVEL - 1.37e3) < 0.01e3


def f(z):
    return (L - z) / np.sqrt((L - z) ** 2 + A * A) + (L + z) / np.sqrt((L + z) ** 2 + A * A)


Z = np.linspace(0, 0.15, 3001)
B = B0 * f(Z) / f(0.0)
P = -B * np.gradient(B, Z)
up = [i for i in range(1, len(Z)) if P[i - 1] > LEVEL >= P[i]]
ZF, BF = Z[up[0]], B[up[0]]
assert len(up) == 1 and abs(ZF - 0.071) < 0.001 and abs(BF - 5.6) < 0.05

ALT = ("(a) The field on the axis of a model coil, 16 tesla at the centre, falling to about 1 tesla at 15 "
       "centimetres above it. (b) The product of the field and its fall with height, which rises from zero at the "
       "centre to a peak near the top end of the coil and then falls. A dashed horizontal line marks the level at "
       "which the magnetic push on water equals its weight. A dot marks where the curve crosses the line on its "
       "falling side, at about 7 centimetres: there the frog floats.")


@figure("e1-09-frog", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def frog(a, b):
    zc = Z * 100
    fa = Frame(a, (0, 15), (0, 16), (0, 0, 2.4, 1.6))
    fa.axes(r"z\ (\mathrm{cm})", r"B\ (\mathrm{T})", xticks=(0, 5, 10, 15), yticks=(0, 4, 8, 12, 16))
    fa.curve(zc, B, color="accent")
    fa.vline(L * 100, color="muted", dash="dashed")
    a.text(fa(L * 100, 14), "end of coil", pos="right")
    fa.mark(ZF * 100, BF, color="ink")
    a.caption = "the field"

    fb = Frame(b, (0, 15), (0, 3), (0, 0, 2.4, 1.6))
    fb.axes(r"z\ (\mathrm{cm})", r"-B\,\mathrm{d}B/\mathrm{d}z\ (10^3\,\mathrm{T^2/m})", xticks=(0, 5, 10, 15),
            yticks=(0, 1, 2, 3))
    fb.curve(zc, P / 1e3, color="accent")
    fb.hline(LEVEL / 1e3, color="ink", width=style.CTRL, dash="dashed")
    b.text(fb(15, LEVEL / 1e3), "water floats", pos="above left")
    fb.mark(ZF * 100, LEVEL / 1e3, color="ink")
    b.text(fb(ZF * 100, LEVEL / 1e3), "frog", pos="below left")
    b.caption = "the push on water"
