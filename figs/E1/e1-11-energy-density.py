"""E1, Chapter 11, fig:lac-energy-density. (a) A long solenoid: its field B is uniform inside, of cross-section A and
length l, and close to zero outside, so its energy L I^2 / 2 fills the volume A l with the energy per volume
B^2 / (2 mu0). (b) Energies per volume on a log scale: the magnetic field of the Earth (50 uT), the electric field at
which dry air breaks down (3 MV/m [@purcell2013]), a magnetic field of 1 T, and the 3 T of an MRI magnet."""

import math

import numpy as np
from _e1_11 import EB, EPS0, MU0, wire_cut

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ROWS = [("Earth, 50 $\\mu$T", 50e-6 ** 2 / (2 * MU0), True), ("air breaks down", 0.5 * EPS0 * EB ** 2, False),
        ("magnet, 1 T", 1 / (2 * MU0), True), ("MRI, 3 T", 9 / (2 * MU0), True)]
VALS = [v for _, v, _ in ROWS]
assert [f"{v:.3g}" for v in VALS] == ["0.000995", "39.8", "3.98e+05", "3.58e+06"]
assert round(VALS[2] / VALS[1], -2) == 10000

ALT = ("Two panels. The first shows a long coil cut along its axis, with a uniform field inside drawn as straight "
       "arrows and a shaded volume of cross-section A and length l. The second is a bar chart of energy per volume on "
       "a log scale from 10 to the minus 4 to 10 to the 7 joules per cubic metre. The Earth's magnetic field has about "
       "0.001, the electric field at which air breaks down about 40, a magnetic field of 1 tesla about 400 thousand, "
       "and an MRI magnet of 3 tesla about 3.6 million.")


@figure("e1-11-energy-density", size=(FULL, 2.3), panels=2, share=False, ratios=(1, 1.35), alt=ALT)
def energy_density(a, b):
    R, H = 0.6, 1.6
    a.region([(-H, -R), (H, -R), (H, R), (-H, R)], color="accent", k=0.85)
    for y in (-0.3, 0.0, 0.3):
        a.segment((-H + 0.1, y), (H - 0.1, y), color="accent", width=style.VECTOR)
        a.arrow((0.6, y), (0.75, y), color="accent")
    for z in np.linspace(-H, H, 13):
        wire_cut(a, (z, R), out=True, r=0.08)
        wire_cut(a, (z, -R), out=False, r=0.08)
    a.label((-0.9, 0.3), r"\mathbf{B}", pos="above", color="accent")
    ph.dimension(a, (-H, -R - 0.5), (H, -R - 0.5), r"\ell")
    a.label((H + 0.1, 0), "A", pos="right")
    a.caption = "a long solenoid"

    lo, hi = -4, 7
    f = ph.Frame(b, (lo, hi), (0, len(ROWS)), box=(0, 0, 3.0, 2.0))
    for k, (name, v, mag) in enumerate(ROWS):
        y0 = len(ROWS) - k - 0.8
        b.region([f(lo, y0), f(math.log10(v), y0), f(math.log10(v), y0 + 0.6), f(lo, y0 + 0.6)],
                 color="accent" if mag else "muted", k=0.45 if mag else 0.55)
        b.text(f(lo, y0 + 0.3), name, pos="left", size="small")
    b.segment(f(lo, 0), f(hi, 0), color="ink", width=style.AXIS)
    for e in range(lo, hi + 1, 2):
        b.tick(f(e, 0), (0, 1))
        b.label(f(e, 0), f"10^{{{e}}}", pos="below", size="footnotesize", tick=True)
    b.text(f((lo + hi) / 2, -0.75), "energy per volume (J/m$^3$)", pos="below", size="small")
    b.caption = "energy per volume"
