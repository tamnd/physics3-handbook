"""E1, Chapter 7, fig:mag-mass-spectrometer. Neon ions in a mass spectrometer, to scale (ex:mag-isotope).

The ions come down through a velocity selector with E = 5.0e4 V/m and B = 0.50 T, so v = 1.0e5 m/s, and enter the
region of B = 0.50 T into the page, below the plate y = 0, moving down. On a positive ion with v = -v y and
B = -B z the force is q v B (y x z) = +x: it bends to the right and lands on the plate at x = 2r = 2 m v/(e B).
Lengths in cm.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from _e1_07 import E_CHARGE, M_U, crosses

V = 5.0e4 / 0.50
D20 = 100 * 2 * 19.992 * M_U * V / (E_CHARGE * 0.50)
D22 = 100 * 2 * 21.991 * M_U * V / (E_CHARGE * 0.50)
assert round(D20, 2) == 8.29 and round(D22, 2) == 9.12
assert np.cross([0, -1.0, 0], [0, 0, -1.0])[0] > 0      # moving down in B into the page: the force is +x

ALT = ("A mass spectrometer drawn to scale. Ions come down through a velocity selector, two vertical plates with "
       "crossed fields, and through a slit in a horizontal plate. Below the plate a field B into the page, shown by "
       "crosses, bends them on half circles to the right. The ions of neon-20 land on the plate at 8.29 cm from the "
       "slit, and the ions of neon-22 at 9.12 cm.")


@figure("e1-07-mass-spectrometer", size=(FULL * 0.9, 2.5), alt=ALT)
def spectrometer(c):
    crosses(c, -0.5, 10.5, -6.5, -0.5, step=1.0, size=0.12,
            skip=lambda x, y: any(abs(np.hypot(x - d / 2, y) - d / 2) < 0.35 for d in (D20, D22))
            or (y < -4.9 and 1.5 < x < 7.5))
    c.path([(-1.0, 0), (-0.15, 0)], color="ink", width=2.0)
    c.path([(0.15, 0), (11.0, 0)], color="ink", width=2.0)
    # the velocity selector above the slit
    for x, s in ((-0.6, "-"), (0.6, "+")):
        c.path([(x, 0.8), (x, 4.0)], color="ink", width=1.6)
        c.label((x, 2.4), s, pos="left" if x < 0 else "right", size="footnotesize", gap=2, tick=True)
    c.text((0.8, 3.4), "velocity selector", pos="right", size="small")
    c.path([(0, 4.6), (0, 0)], color="ink", width=style.VECTOR, arrow="->")
    for d, name, dash in ((D20, "neon-20", "solid"), (D22, "neon-22", "dashed")):
        t = np.linspace(np.pi, 2 * np.pi, 100)
        pts = np.stack([d / 2 + d / 2 * np.cos(t), d / 2 * np.sin(t)], axis=1)
        c.curve(pts, color="ink", width=style.VECTOR, dash=dash)
        c.point((d, 0), r=2.2, color="accent")
    c.text((D20, 0.15), "neon-20", pos="above left", size="small")
    c.text((D22, 0.15), "neon-22", pos="above right", size="small")
    c.label((D20 / 2, -D22 / 2 - 0.1), r"2r = 8.29\ \mathrm{cm}", pos="below",
            size="small")
    c.label((10.6, -0.6), r"\mathbf{B}", pos="right", color="accent")
