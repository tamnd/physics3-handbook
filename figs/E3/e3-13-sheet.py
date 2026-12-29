"""E3, Chapter 13, fig:lim-sheet. Why a thin sheet of material delays light (der:lim-sheet).

(a) A sketch at one moment, in the units of the drawing: a thin upright sheet (tinted as glass) at z = 0, from y = -1
to 1. The driving wave, E_0 cos(2 pi z), a thick curve of amplitude 0.6 from z = -2.2 to 2.2 with an arrow to the
right. The waves that the sheet sends both ways, of amplitude 0.2, thin, from z = 0 to -2.2 and from 0 to 2.2, a
quarter period behind the driving wave at the sheet; arrows show that they leave the sheet. Labels E_0 and E_s, z axis.
(b) The phasors just beyond the sheet, with waves as e^{i omega t} (a lag turns a phasor clockwise): the incoming
E_0 of length 1 along the real axis; the field of the sheet E_s, a quarter turn behind, drawn down from the tip of
E_0 with the length 0.25 (ten times its true length 0.025 for the drawing); their sum from the origin to (1, -0.25),
which lags E_0 by the small angle omega chi Delta z/(2c), marked. Asserted: with E_s ten times shorter the angle is
1.43 degrees, close to its tangent 0.025 rad (0.025 rad = 1.43 degrees).
"""

import math

import numpy as np

from _e3_02 import glass
from _e3_13 import W
from phb.figlib import figure, style

ES = 0.25          # the length of E_s as drawn
TRUE = ES / 10
assert round(math.degrees(math.atan(TRUE)), 2) == 1.43 and round(math.degrees(TRUE), 2) == 1.43
ZS = np.linspace(-2.2, 2.2, 441)
ZL = np.linspace(-2.2, 0.0, 221)
ZR = np.linspace(0.0, 2.2, 221)

ALT = ("Two parts. (a) A thin upright sheet of material. A wave comes from the left and goes on through the sheet. "
       "The sheet sends weaker waves both ways, to the left and to the right, drawn thin. (b) A phasor diagram just "
       "beyond the sheet. The incoming field E 0 points along the real axis. The field of the sheet, E s, starts at "
       "its tip and points straight down, a quarter turn behind, drawn ten times longer than it is. Their sum goes "
       "from the origin to the tip of E s, a little below the real axis, and the small angle between the sum and "
       "E 0 is marked omega chi delta z over 2 c.")


@figure("e3-13-sheet", size=(W(0.95), 1.7), panels=2, share=False, ratios=(1.6, 1.0), alt=ALT)
def sheet(a, b):
    # (a) the sheet and the waves
    glass(a, [(-0.06, -1.0), (0.06, -1.0), (0.06, 1.0), (-0.06, 1.0)])
    a.polygon([(-0.06, -1.0), (0.06, -1.0), (0.06, 1.0), (-0.06, 1.0)], color="ink", width=style.CTRL)
    a.path(np.stack([ZS, 0.6 * np.cos(2 * np.pi * ZS)], axis=1), color="accent", width=style.CURVE)
    # the waves of the sheet: a quarter period behind at z = 0, travelling away from it
    a.path(np.stack([ZR, -0.2 * np.sin(2 * np.pi * ZR)], axis=1), color="ink", width=style.CTRL)
    a.path(np.stack([ZL, 0.2 * np.sin(2 * np.pi * ZL)], axis=1), color="ink", width=style.CTRL)
    a.arrow((-2.2, 0.85), (-1.4, 0.85), color="accent", width=style.VECTOR, label=r"\tilde{E}_0", pos="above",
            at=0.5)
    a.arrow((0.5, -0.85), (1.3, -0.85), color="ink", width=style.CTRL, label=r"\tilde{E}_\mathrm{s}", pos="below",
            at=0.5)
    a.arrow((-0.5, -0.85), (-1.3, -0.85), color="ink", width=style.CTRL, label=r"\tilde{E}_\mathrm{s}",
            pos="below", at=0.5)
    a.arrow((-2.3, -1.45), (2.5, -1.45), color="ink", width=style.AXIS, label="z", pos="right")
    a.text((0.0, 1.0), "sheet", pos="above", gap=2)
    # (b) the phasors
    b.arrow((-0.15, 0.0), (1.35, 0.0), color="ink", width=style.AXIS, label=r"\mathrm{Re}", pos="right")
    b.arrow((0.0, -0.45), (0.0, 0.4), color="ink", width=style.AXIS, label=r"\mathrm{Im}", pos="above")
    b.arrow((0.0, 0.0), (1.0, 0.0), color="accent", width=style.VECTOR, label=r"\tilde{E}_0", pos="above", at=0.6)
    b.arrow((1.0, 0.0), (1.0, -ES), color="ink", width=style.VECTOR, label=r"\tilde{E}_\mathrm{s}", pos="right",
            at=0.6)
    b.arrow((0.0, 0.0), (1.0, -ES), color="accent", width=style.CURVE)
    b.arc((0.0, 0.0), 0.55, -math.degrees(math.atan(ES)), 0.0, color="ink", width=style.CTRL)
    b.label((0.62, -0.2), r"\omega\chi\Delta z/(2c)", pos="below", gap=1)
