"""E1, Chapter 12, fig:mxw-exr-dielectric. A film capacitor (side view, gap drawn wide) joined to the mains, an
alternating source drawn as a circle with a wave. In the film two arrows side by side: eps0 dE/dt (ink, length 1)
and dP/dt (accent, length 1 - 1/kappa over 1/kappa = 1.2 for kappa = 2.2), at one instant while the voltage grows."""

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("A capacitor with a shaded plastic film between its plates, joined in a loop to an alternating source drawn "
       "as a circle with a wave. A current I flows in the wires. In the film two arrows point from the left plate "
       "to the right plate: a shorter one in ink for epsilon nought times the rate of change of E, and a slightly "
       "longer one in the accent for the rate of change of P.")

KAPPA = 2.2


@figure("e1-12-exr-dielectric", size=(WIDE * 0.75, 2.0), alt=ALT)
def exr_dielectric(c):
    c.view(-0.4, 3.6, -1.9, 1.3)
    c.region([(1.25, -0.8), (2.15, -0.8), (2.15, 0.8), (1.25, 0.8)], color="muted", k=0.85)
    c.segment((1.2, -0.85), (1.2, 0.85), color="accent", width=2.2)
    c.segment((2.2, -0.85), (2.2, 0.85), color="ink", width=2.2)
    ph.wire(c, [(1.2, 0), (0.0, 0), (0.0, -1.3), (1.5, -1.3)])
    ph.wire(c, [(1.9, -1.3), (3.4, -1.3), (3.4, 0), (2.2, 0)])
    c.circle((1.7, -1.3), 0.2, color="ink", width=style.VECTOR, fill="white")
    t = np.linspace(-1, 1, 41)
    c.curve(np.stack([1.7 + 0.12 * t, -1.3 + 0.08 * np.sin(np.pi * t)], axis=1), color="ink", width=style.CTRL)
    c.text((1.7, -1.5), "230 V, 50 Hz", pos="below", size="footnotesize")
    ph.current(c, (0.0, -1.3), (0.0, 0), label="I", side=1, length=0.4)
    L = 0.42
    c.arrow((1.7 - L / 2, 0.35), (1.7 + L / 2, 0.35), color="ink")
    Lp = L * (1 - 1 / KAPPA) * KAPPA
    c.arrow((1.7 - Lp / 2, -0.35), (1.7 + Lp / 2, -0.35), color="accent")
    c.label((1.7, 0.35), r"\varepsilon_0\,\partial\mathbf{E}/\partial t", pos="above", size="footnotesize")
    c.label((1.7, -0.35), r"\partial\mathbf{P}/\partial t", pos="below", color="accent", size="footnotesize")
