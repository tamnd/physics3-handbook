"""F4, Chapter 3, fig:ftr-opening. A hair in a laser beam and the row of spots on the wall.

(a) A red laser pointer, a hair across its beam (dot, the hair seen end on) and the wall at L = 2.5 m, with the row
of spots on the side of the wall that faces the laser; the middle spot is the beam itself. (b) The light on the wall
for a strip of width d = 80 um in light of lambda = 650 nm, the pattern of a single slit, I/I_0 = sinc^2(pi d
y/(lambda L)) (accent), against the place y on the wall from -70 mm to 70 mm. The dark spots (dots) fall at the
steps lambda L/d = 20.3125 mm, 20.3 mm to three figures (asserted), on both sides of the centre. By Babinet's
principle a hair of the same width gives the same pattern away from the centre.
"""

import math

import numpy as np
from _f4_03 import sinc

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

D, LAM, L = 80e-6, 650e-9, 2.5
STEP = 1e3 * LAM * L / D               # mm
assert abs(STEP - 20.3125) < 1e-9 and round(STEP, 1) == 20.3
Y = np.linspace(-70, 70, 1401)
I = sinc(math.pi * D * Y * 1e-3 / (LAM * L)) ** 2
ZEROS = [k * STEP for k in (-3, -2, -1, 1, 2, 3)]
assert max(sinc(np.array([math.pi * D * z * 1e-3 / (LAM * L) for z in ZEROS])) ** 2) < 1e-25

ALT = ("(a) A sketch from the side: a laser pointer on the left sends a coloured beam to the right, past a dot that "
       "marks a hair, to a wall at the distance L of 2.5 metres; on the wall a row of short marks shows the spots. "
       "(b) A graph of the light on the wall against the place from minus 70 to 70 millimetres. A tall central peak "
       "of height 1 is flanked by smaller and smaller side peaks, with the dark places, marked by dots, about 20 "
       "millimetres apart on both sides.")


@figure("f4-03-opening", size=(FULL, 1.9), panels=2, ratios=(1.0, 1.25), share=False, alt=ALT)
def opening(a, b):
    a.view(-0.2, 4.4, -1.15, 1.25)
    a.region([(0.0, -0.18), (0.9, -0.18), (0.9, 0.18), (0.0, 0.18)], color="muted", k=0.8, edge="ink")
    a.text((0.45, -0.42), "laser")
    a.path([(0.9, 0.0), (3.9, 0.0)], color="accent", width=style.CURVE)
    a.point((1.5, 0.0), r=2.2)
    a.text((1.5, 0.42), "hair")
    a.path([(3.9, -1.0), (3.9, 1.0)], color="ink", width=style.CURVE)
    a.text((3.9, 1.15), "wall")
    for k in range(-3, 4):
        h = 0.11 if k == 0 else 0.06
        a.path([(3.82, 0.27 * k - h), (3.82, 0.27 * k + h)], color="accent", width=style.CURVE)
    a.brace((3.9, -0.75), (1.5, -0.75), "L = 2.5\\,\\mathrm{m}")
    a.caption = "the set-up"

    f = ph.Frame(b, (-70, 70), (0, 1.05), box=(0, 0, 2.95, 1.75))
    f.axes("y", "I/I_0", "mm", "", xticks=[-60, -40, -20, 0, 20, 40, 60], yticks=[0, 0.5, 1], grid=False)
    f.curve((Y, I), color="accent", width=style.CURVE)
    for z in ZEROS:
        f.point(z, 0.0, r=1.8)
    b.caption = "the light on the wall"
