"""E1, Chapter 2, fig:efl-thomson. A sketch of the tube of Thomson's electric method (1897), after his Fig. 2, not to
scale. Rays from the cathode C pass the slits in the anode A and the plug B and go between two plates D and E. With a
field between the plates the rays bend toward the positive plate (dashed). Coils outside the tube give a magnetic
field over the same length (the tinted region); Thomson set it so that the rays went straight again. A scale on the
end of the tube gives the place of the spot."""

import numpy as np

from phb.figlib import WIDE, figure

ALT = ("A sketch of a glass tube. On the left, a bulb holds the cathode C. The rays go right through two narrow slits, "
       "in the anode A and in a plug B, into a long tube with two horizontal plates D and E, the upper one positive. "
       "The tube then widens to a flat end with a scale. A tinted region over the plates marks the magnetic field of "
       "coils outside the tube. A solid straight ray goes to the middle of the scale, with both fields on. A dashed "
       "ray bends up toward the positive plate and hits the scale higher, with only the electric field on.")


@figure("e1-02-thomson-setup", size=(WIDE, 1.9), alt=ALT)
def thomson(c):
    c.view(-11.5, 13.5, -4.2, 4.4)
    a = np.radians(np.linspace(18, 342, 80))
    bulb = np.stack([-8 + 2.3 * np.cos(a), 2.3 * np.sin(a)], axis=1)
    c.path(bulb, color="ink", width=0.8)
    w = 0.55
    c.path([(-5.81, w), (0, w), (0, 1.1), (6.5, 1.1), (11, 3.2), (11, -3.2), (6.5, -1.1), (0, -1.1), (0, -w),
            (-5.81, -w)], color="ink", width=0.8)
    c.segment((-9.6, -0.8), (-9.6, 0.8), color="ink", width=2.0)
    c.text((-9.6, 0.8), "C", pos="above right", gap=2)
    for x, name in ((-4.8, "A"), (-2.0, "B")):
        c.segment((x, 0.12), (x, w), color="ink", width=1.6)
        c.segment((x, -0.12), (x, -w), color="ink", width=1.6)
        c.text((x, -w), name, pos="below", gap=2)
    c.region([(1.0, -1.6), (5.5, -1.6), (5.5, 1.6), (1.0, 1.6)], color="accent", k=0.88)
    c.segment((1.4, 0.75), (5.1, 0.75), color="accent", width=1.8)
    c.segment((1.4, -0.75), (5.1, -0.75), color="ink", width=1.8)
    c.text((1.4, 0.75), "D", pos="left", gap=3)
    c.text((1.4, -0.75), "E", pos="left", gap=3)
    c.label((3.25, 0.75), "+", pos="above", gap=3, color="accent")
    c.label((3.25, -0.75), "-", pos="below", gap=7)
    c.label((3.25, 1.6), r"\mathbf{B}", pos="above", gap=2, color="accent")
    c.text((3.25, -1.6), "coils outside", pos="below", gap=2)
    c.segment((-9.5, 0), (11, 0), color="accent", width=1.2)
    xs = np.linspace(1.4, 5.1, 30)
    ys = 0.5 * ((xs - 1.4) / 3.7) ** 2
    c.path(np.stack([xs, ys], axis=1), color="accent", width=1.0, dash="dashed")
    c.path([(5.1, 0.5), (11, 0.5 + (11 - 5.1) * 2 * 0.5 / 3.7)], color="accent", width=1.0, dash="dashed")
    for yv in np.arange(-2.5, 2.6, 0.5):
        c.segment((11, yv), (11.35, yv), color="ink", width=0.5)
    c.text((11.3, 3.2), "scale", pos="above", gap=2)
    c.text((11.4, 2.1), "E only", pos="right", gap=2, color="accent")
    c.text((11.4, 0.0), "E and B", pos="right", gap=2, color="accent")
