"""F4, Chapter 6, fig:pde-lab-setup. The set-up of the lab of colour in gelatine, from the side (not to scale).

A white light (a tablet) at the left, a straight glass 7 cm wide and 12 cm tall with the gelatine in two layers
(the boundary dotted) and the cloud of dye on it (accent shades), a ruler taped upright on the glass, and the phone
on its stand at the right, 30 cm away (a gap in the drawing). The vertical through the centre of the cloud, along
which the absorbance is read, is dashed. A drawing, with no numbers to check.
"""

import numpy as np

from phb.figlib import FULL, figure, style

ALT = ("A side view. At the left stands a white light panel. In the middle stands a tall glass filled with gelatine "
       "in two layers; a dotted line marks where they meet, and a coloured cloud of dye sits on that line. A ruler "
       "is taped upright on the glass beside the cloud, and a dashed vertical line runs through the centre of the "
       "cloud. At the right a phone on a stand looks at the glass across a gap marked 30 centimetres.")


@figure("f4-06-lab-setup", size=(FULL, 2.2), alt=ALT)
def lab_setup(c):
    c.view(-1.0, 10.6, -1.0, 5.2)
    c.path([(-0.6, 0), (10.2, 0)], color="ink", width=style.AXIS)
    c.polygon([(-0.4, 0.2), (0.0, 0.2), (0.0, 4.4), (-0.4, 4.4)], fill="light", color="ink", width=style.VECTOR)
    c.text((-0.2, 4.4), "white light", pos="above", size="small", gap=3)
    c.region([(2.0, 0.0), (4.4, 0.0), (4.4, 3.6), (2.0, 3.6)], color="muted", k=0.9)
    c.path([(2.0, 4.2), (2.0, 0.0), (4.4, 0.0), (4.4, 4.2)], color="ink", width=style.CURVE)
    c.path([(2.0, 1.8), (4.4, 1.8)], color="muted", width=style.CTRL, dash="dotted")
    for r, k in ((0.62, 0.85), (0.42, 0.7), (0.24, 0.5)):
        t = np.linspace(0, 2 * np.pi, 97)
        c.region(np.stack([3.2 + r * np.cos(t), 1.8 + r * np.sin(t)], axis=1), color="accent", k=k)
    c.path([(3.2, 0.3), (3.2, 3.3)], color="ink", width=style.CTRL, dash="dashed")
    c.text((2.2, 3.6), "gelatine", pos="above right", size="small", gap=3)
    c.path([(3.62, 1.45), (5.3, 0.8)], color="ink", width=style.CTRL)
    c.text((5.3, 0.8), "drop of colour", pos="right", size="small", gap=2)
    c.polygon([(1.7, 0.6), (2.0, 0.6), (2.0, 3.0), (1.7, 3.0)], fill="white", color="ink", width=style.VECTOR)
    for k in range(13):
        y = 0.6 + 0.2 * k
        c.path([(2.0, y), (2.0 - (0.18 if k % 5 == 0 else 0.1), y)], color="ink", width=style.CTRL)
    c.text((1.85, 3.0), "ruler", pos="above left", size="small", gap=3)
    c.path([(4.5, 1.8), (8.6, 1.8)], color="muted", width=style.CTRL, dash="dotted")
    c.path([(8.9, 0.0), (8.9, 1.2)], color="ink", width=style.VECTOR)
    c.path([(8.4, 0.0), (9.4, 0.0)], color="ink", width=style.CURVE)
    c.polygon([(8.7, 1.2), (9.1, 1.2), (9.1, 2.6), (8.7, 2.6)], fill="white", color="ink", width=style.CURVE)
    c.point((8.7, 1.8), r=1.6)
    c.text((9.1, 1.9), "phone", pos="right", size="small", gap=3)
    c.brace((8.7, 3.0), (4.6, 3.0), "30\\,\\mathrm{cm}")
