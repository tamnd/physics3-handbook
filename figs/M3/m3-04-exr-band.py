"""M3, Chapter 4, fig:noe-exr-band. The hoop of @exr:noe-friction-band: radius 0.12 m, turned at 10 rad/s, with
friction mu = 0.1. The force per unit mass along the wire towards the bottom, f = g sin(theta) - R Omega^2
sin(theta) cos(theta), and plus and minus mu times the press of the wire per unit mass, g cos(theta) + R Omega^2
sin^2(theta). The bead can rest from 0 to 48 degrees, where f lies between them."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

G, R, W, MU = 9.81, 0.12, 10.0, 0.1
TH = np.linspace(0.0, 90.0, 361)
S, C = np.sin(np.radians(TH)), np.cos(np.radians(TH))
F = G * S - R * W * W * S * C
N = MU * (G * C + R * W * W * S * S)
HOLD = TH[np.abs(F) <= N]
assert HOLD.min() == 0 and abs(HOLD.max() - 48) < 0.5 and np.all(np.diff(HOLD) < 0.3)
assert abs(TH[np.argmin(np.abs(F[1:])) + 1] - 35.3) < 0.3
TOP = float(HOLD.max())
ALT = ("A graph against the angle on the hoop from 0 to 90 degrees. The force per unit mass along the wire starts at "
       "zero, dips below zero to about minus 0.5 near 20 degrees, crosses zero at 35 degrees and rises to 3.5 at 60 "
       "degrees. Two grey curves, mirror images, mark plus and minus the most friction can give, about 1 near the "
       "bottom and 1.3 near 48 degrees. The ink curve lies between them from 0 to 48 degrees, which is shaded.")


@figure("m3-04-exr-band", size=(FULL * 0.7, 2.3), alt=ALT)
def band(a):
    f = ph.Frame(a, (0, 90), (-3, 6), box=(0, 0, 3.0, 2.0))
    f.axes(r"\theta", "", xunit=r"^\circ", xticks=[0, 30, 60, 90], yticks=[-3, 0, 3, 6])
    a.segment(f(0, 0), f(90, 0), color="ink", width=style.CTRL)
    a.region([f(0, -3), f(TOP, -3), f(TOP, 6), f(0, 6)], color="series2")
    f.curve((TH, N), color="muted", width=style.VECTOR)
    f.curve((TH, -N), color="muted", width=style.VECTOR)
    f.curve((TH[TH <= 62], F[TH <= 62]), color="ink", width=style.CURVE)
    a.label(f(60, F[TH <= 60][-1]), r"f\ (\mathrm{N/kg})", pos="right", gap=3)
    a.label(f(88, N[-1]), r"\mu N/m", pos="above left", gap=2, color="mutedtext")
    a.label(f(TOP, 6), r"48^\circ", pos="above", gap=2)
