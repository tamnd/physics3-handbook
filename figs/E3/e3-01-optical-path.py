"""E3, Chapter 1, fig:lit-optical-path. Two short pulses, one through air and one through a glass plate.

The plate is 1.0 mm of glass with n = 1.517 (N-BK7, yellow light). The plate takes n L / c = 5.06 ps against L / c =
3.34 ps for air, so the lower pulse comes 1.72 ps later, which is 0.517 mm of path in air, or 795 wavelengths of 650 nm
(asserted). The drawing is to scale along the beams: the plate is 2 units long and the lag is 1.03 units. The pulses are
drawn as a few cycles under a Gaussian envelope, far shorter than real pulses of these lengths.
"""

import numpy as np

from _e3_01 import C
from phb.figlib import FULL, figure, style

N_G, L = 1.517, 1.0e-3
assert round(N_G * L / C * 1e12, 2) == 5.06 and round(L / C * 1e12, 2) == 3.34
assert round((N_G - 1) * L / C * 1e12, 2) == 1.72 and round((N_G - 1) * L / 650e-9) == 795
K = 2.0                                       # drawing units per mm
LAG = (N_G - 1) * 1.0 * K
YU, YD = 1.0, -0.6


def pulse(c, x, y, color="accent", dash="solid"):
    xs = np.linspace(x - 0.45, x + 0.45, 200)
    ys = y + 0.32 * np.exp(-((xs - x) / 0.18) ** 2) * np.cos(2 * np.pi * (xs - x) / 0.15)
    c.path(np.stack([xs, ys], 1), color=color, width=style.CURVE, dash=dash)


ALT = ("Two horizontal beams, one above the other. In the lower one sits a glass plate 1.0 millimetre long, with n "
       "equal to 1.517. Two short pulses, drawn faint, start together at the left. Later, the upper pulse, which went "
       "through air, is near the right end; the lower pulse, which went through the plate, is behind it by 0.517 "
       "millimetres, a delay of 1.72 picoseconds.")


@figure("e3-01-optical-path", size=(FULL * 0.9, 1.6), alt=ALT)
def optical_path(c):
    c.view(-0.8, 7.6, -1.6, 1.9)
    for y in (YU, YD):
        c.segment((-0.6, y), (7.3, y), color="muted", width=style.CONSTR)
    c.polygon([(1.8, YD - 0.5), (1.8 + K, YD - 0.5), (1.8 + K, YD + 0.5), (1.8, YD + 0.5)], fill="light",
              color="ink", width=style.VECTOR)
    c.label((1.8 + K / 2, YD + 0.5), r"n = 1.517", pos="above")
    c.text((1.8 + K / 2, YD - 0.5), "glass, 1.0 mm", pos="below")
    c.text((1.8 + K / 2, YU), "air", pos="above")
    for y in (YU, YD):
        pulse(c, 0.0, y, color="muted")
    c.label((0.0, YD - 0.4), r"t = 0", pos="below")
    xe = 6.4
    pulse(c, xe, YU)
    pulse(c, xe - LAG, YD)
    c.segment((xe, YU - 0.4), (xe, YD - 0.45), color="muted", width=style.CONSTR, dash="dashed")
    c.segment((xe - LAG, YD + 0.4), (xe - LAG, YD - 0.45), color="muted", width=style.CONSTR, dash="dashed")
    c.brace((xe, YD - 0.5), (xe - LAG, YD - 0.5), r"1.72\ \mathrm{ps}")
