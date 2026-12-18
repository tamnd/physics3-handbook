"""E1, Chapter 2, fig:efl-crt. The deflection plates of a cathode-ray tube, to scale, with the numbers of
ex:efl-crt: electrons of 2.56 keV (v0 = 3.0e7 m/s) pass plates 2.0 cm long with E = 2.0e4 N/C between them and hit
a screen 20 cm beyond the plates. Inside the plates the beam bends on a parabola and leaves 0.78 mm higher, at the
angle theta with tan(theta) = 0.078; on the screen it is 16.4 mm above the axis. Extended back, the straight beam
meets the axis at the middle of the plates. Lengths in millimetres, the same scale across and up."""

import math

import numpy as np

from phb.figlib import FULL, figure

ALT = ("A side view to scale of the end of a cathode-ray tube. On the left an electron gun sends a beam to the right "
       "along the axis. The beam passes between two short horizontal plates, 2 cm long, the upper one positive. It "
       "bends up a little inside the plates and then goes on in a straight line to a vertical screen 20 cm away, "
       "where it hits a spot 16.4 mm above the axis. A dashed line continues the straight part of the beam back to "
       "the middle of the plates.")

E = 2.0e4          # N/C
V0 = 3.0e7         # m/s
QM = 1.602176634e-19 / 9.1093837139e-31
L = 20.0           # mm, plates
D = 200.0          # mm, plates to screen
GAP = 4.0          # mm between the plates
A = QM * E * 1e3   # mm/s^2


def y(x):
    """Height in mm of the beam at x mm from the entry of the plates."""
    t = x / (V0 * 1e3)
    return 0.5 * A * t * t


@figure("e1-02-crt", size=(FULL, 1.25), alt=ALT)
def crt(c):
    yl = y(L)
    tan = A * (L / (V0 * 1e3)) / (V0 * 1e3)
    ys = yl + D * tan
    assert abs(yl - 0.782) < 0.002 and abs(tan - 0.0782) < 0.0005 and abs(ys - 16.4) < 0.05
    c.view(-48, 232, -12, 26)
    c.rounded_rect(-46, -5, -22, 5, 1.5, color="ink", width=0.8, fill="white")
    c.text((-34, -5), "electron gun", pos="below", gap=3)
    c.segment((-22, 0), (0, 0), color="accent", width=1.2)
    c.segment((0, GAP / 2 + 0.6), (L, GAP / 2 + 0.6), color="accent", width=2.4)
    c.segment((0, -GAP / 2 - 0.6), (L, -GAP / 2 - 0.6), color="ink", width=2.4)
    c.label((L / 2, GAP / 2 + 0.6), "+", pos="above", gap=2, color="accent")
    c.label((L / 2, -GAP / 2 - 0.6), "-", pos="below", gap=2)
    xs = np.linspace(0, L, 60)
    c.curve(np.stack([xs, y(xs)], axis=1))
    c.curve([(L, yl), (L + D, ys)])
    c.helper((L / 2, 0), (L, yl))
    c.helper((L, 0), (L + D, 0))
    c.segment((L + D, -10), (L + D, 24), color="ink", width=2.0)
    c.text((L + D, -10), "screen", pos="below", gap=3)
    c.point((L + D, ys), color="accent", r=2.2)
    c.brace((L + D + 2, 0), (L + D + 2, ys), r"16.4\ \mathrm{mm}")
    c.brace((L, -GAP / 2 - 4.5), (0, -GAP / 2 - 4.5), r"l = 2.0\ \mathrm{cm}")
    c.brace((L + D, -6.5), (L, -6.5), r"D = 20\ \mathrm{cm}")
    c.arrow((-12, 9), (-12, 3.5), color="muted", width=0.6)
    c.text((-12, 9), "beam", pos="above", gap=1)
