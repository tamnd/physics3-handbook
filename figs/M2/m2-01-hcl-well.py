"""M2, Chapter 1, fig:sho-hcl-well. The well of the molecule HCl (ex:sho-hcl) and its parabola.

The well is drawn as a Morse curve U = De (1 - exp(-a (r - re)))^2, measured from its bottom, with the depth
De = 4.62 eV and the separation re = 0.1275 nm at the bottom [@huber1979]. Its width a is chosen so that the curvature
at the bottom, 2 De a^2, is k = 516 N/m, the value of the example. The parabola is (1/2) k (r - re)^2. At each energy
the Morse well is wider than the parabola: steeper on the inside, and much softer on the outside.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

EV = 1.602176634e-19   # J
DE = 4.62              # eV
RE = 0.12746           # nm
K = 516.0              # N/m
A = math.sqrt(K / (2 * DE * EV)) * 1e-9    # 1/nm
KH = 0.5 * K / EV * 1e-18                  # eV/nm^2, half the curvature
assert abs(A - 18.676) < 0.01
assert abs(2 * DE * EV * (A * 1e9) ** 2 - 516) < 0.5

UMAX = 6.0
ALT = ("A graph of the potential energy in electronvolts, from 0 to 6, against the separation of the two atoms in "
       "nanometres, from 0.07 to 0.30. The Morse curve has its bottom at zero near 0.13 nanometres. On the left it "
       "rises steeply; on the right it rises more slowly and levels off toward 4.6 electronvolts. A dashed parabola "
       "touches it at the bottom and agrees with it near there, but higher up it is narrower than the Morse curve, "
       "above all on the right.")


def morse(r):
    return DE * (1 - math.exp(-A * (r - RE))) ** 2


def parabola(r):
    return KH * (r - RE) ** 2


def below(f, r0, r1):
    rs = np.linspace(r0, r1, 600)
    us = np.array([f(r) for r in rs])
    keep = us <= UMAX
    return rs[keep], us[keep]


@figure("m2-01-hcl-well", size=(FULL, 2.4), alt=ALT)
def well(c):
    f = ph.Frame(c, (0.07, 0.30), (0, UMAX), box=(0, 0, 5.0, 2.4))
    f.axes("r", "U", xunit="nm", yunit="eV", xticks=[0.1, 0.15, 0.2, 0.25, 0.3], yticks=[0, 2, 4, 6])
    f.curve(below(morse, 0.07, 0.30), color="ink")
    f.curve(below(parabola, 0.07, 0.30), color="ink", width=style.VECTOR, dash="dashed")
    c.text(f(0.30, morse(0.30)), "Morse", pos="above left", gap=3)
    c.text(f(0.178, parabola(0.178)), "parabola", pos="right", gap=4)
