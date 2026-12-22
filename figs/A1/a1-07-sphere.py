"""A1, Chapter 7, fig:str-sphere. The sphere of radius 1 au about the Sun (eq:str-luminosity): each square metre of
it gets the solar constant F_earth, and its whole area 4 pi (1 au)^2 carries the luminosity of the Sun. The Earth sits
on the sphere and takes in the light that falls on its disk, of area pi R_earth^2. Not to scale.

The program checks the numbers of ex:str-luminosity: the area 2.8123e23 m^2, the luminosity 3.8270e26 W from the
TIM value, and the fraction 4.5e-10 of it that the Earth takes in.
"""

import math

import numpy as np

from phb.figlib import figure, style

from _a1_07 import AU, R_EARTH, TIM, luminosity, not_to_scale, sun

assert round(4 * math.pi * AU ** 2 / 1e23, 4) == 2.8123
assert round(luminosity(TIM) / 1e26, 4) == 3.8270
assert round(R_EARTH ** 2 / (4 * AU ** 2) / 1e-10, 1) == 4.5

RS = 2.0                          # the radius of the sphere in the drawing

ALT = ("The Sun at the centre of a large dashed circle of radius 1 au, not to scale. Thin arrows go out from the Sun "
       "in all directions. A short thick arc on the circle is labelled one square metre, which gets F earth. A small "
       "disk on the circle is the Earth, which takes in the light on its disk of area pi R earth squared. A label "
       "gives the area of the whole sphere, 4 pi times 1 au squared.")


def at(a: float, r: float = RS) -> np.ndarray:
    return r * np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])


@figure("a1-07-sphere", size=(4.25, 2.75), alt=ALT)
def sphere(c):
    sun(c, (0, 0), r=0.24)
    c.circle((0, 0), RS, color="muted", width=style.CTRL, dash="dashed")
    for a in range(0, 360, 30):
        if a in (30, 210, 330):     # 210: clear of the label 1 au
            continue
        c.arrow(at(a, 0.45), at(a, RS - 0.1), color="muted", width=style.CONSTR)
    # one square metre of the sphere
    c.arc((0, 0), RS, 25, 35, color="accent", width=3.0)
    c.arrow(at(30, 0.45), at(30, RS - 0.08), color="accent", width=style.VECTOR)
    c.label(at(30, RS + 0.05), r"1\ \mathrm{m^2}:\ F_\oplus", pos="above right", color="accent")
    # the Earth and its disk
    e = at(-30)
    c.circle(e, 0.11, color="ink", width=style.VECTOR, fill="muted!40")
    c.arrow(at(-30, 0.45), at(-30, RS - 0.14), color="muted", width=style.CONSTR)
    c.label(e + (0.12, -0.05), r"\text{Earth: } \pi R_\oplus^2", pos="below right")
    # the radius and the area
    c.label(at(150, RS), r"4\pi\,(1\ \mathrm{au})^2", pos="above left")
    c.path([at(200, 0.32), at(200, RS)], color="ink", width=style.CTRL)
    c.label(at(200, RS / 2), r"1\ \mathrm{au}", pos="below")
    not_to_scale(c, at(-90, RS), pos="below")
