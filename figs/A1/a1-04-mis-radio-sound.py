"""A1, Chapter 4, fig:tel-mis-radio-sound. Sound and radio are different kinds of wave (mis:tel-radio-sound). (a) Sound
is a wave of pressure in a medium: the air is squeezed and stretched along the direction of travel, and the wave moves
at 343 m/s in air at 20 degrees Celsius (sec:stw-air-columns). With no air there is no sound. (b) A radio wave is an
electromagnetic wave: an electric field across the direction of travel, with a magnetic field at right angles to it
(not drawn), that crosses empty space at c (sec:emw-spectrum). A radio telescope measures this field; a loudspeaker
plays sound only when a receiver turns the signal into it (fraknoi2022, Section 6.4). Not to scale.
"""

import math

import numpy as np

from _a1_04 import not_to_scale
from phb.figlib import WIDE, figure, style

N, LAM, LEN = 34, 1.0, 3.0
XS = np.linspace(0, LEN, 200)
# the air: parcels at rest at equal spacing, moved along x by a sine, so they bunch up at the compressions
REST = np.linspace(0.05, LEN - 0.05, N)
MOVED = REST + 0.11 * np.sin(2 * math.pi * REST / LAM)

ALT = ("Two panels, not to scale. (a) Sound: rows of dots that stand for the air, bunched together in some places "
       "and spread out in others, with an arrow along the row that shows the wave moving at 343 metres a second in "
       "air. (b) Radio: no dots, an empty space, and a wavy line of the electric field E that goes up and down "
       "across the direction of travel, with an arrow that shows the wave moving at the speed of light c.")


@figure("a1-04-mis-radio-sound", size=(WIDE, 1.7), panels=2, alt=ALT)
def mis_radio_sound(a, b):
    for y in (0.07, 0.27, 0.47):
        for x in MOVED:
            a.point((x, y - 0.27), r=1.1, color="ink")
    a.arrow((0.0, 0.55), (LEN, 0.55), color="accent", width=style.VECTOR)
    a.label((LEN / 2, 0.55), r"343\,\mathrm{m/s}", pos="above", gap=3)
    a.text((LEN / 2, -0.45), "air squeezed and stretched", pos="below", gap=2)
    not_to_scale(a, (LEN / 2, -0.85), pos="below")
    a.caption = "sound: a wave in the air"

    b.path(np.stack([XS, 0.3 * np.sin(2 * math.pi * XS / LAM)], axis=1), color="ink",
           width=style.CURVE)
    for x in np.arange(0.25, LEN, 0.5):
        b.arrow((x, 0.0), (x, 0.3 * math.sin(2 * math.pi * x / LAM)), color="muted", width=style.CONSTR)
    b.path([(0.0, 0.0), (LEN, 0.0)], color="muted", width=style.CONSTR, dash="dotted")
    b.label((0.0, 0.3), "E", pos="left", gap=3)
    b.arrow((0.0, 0.55), (LEN, 0.55), color="accent", width=style.VECTOR)
    b.label((LEN / 2, 0.55), "c", pos="above", gap=3)
    b.text((LEN / 2, -0.45), "empty space", pos="below", gap=2)
    not_to_scale(b, (LEN / 2, -0.85), pos="below")
    b.caption = "radio: an electromagnetic wave"
