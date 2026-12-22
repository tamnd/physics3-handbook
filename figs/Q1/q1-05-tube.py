"""Q1, Chapter 5, fig:xry-tube. An X-ray tube of the kind of Coolidge (1913), a scheme not to scale: a hot filament
(the cathode) on a heater, the voltage V between the cathode and the target, the beam of electrons onto the slanted
face of the target, the target cooled through a pipe, and the X-rays that leave through a window of beryllium."""

import math

from phb.figlib import FULL, figure, style

ALT = ("A scheme of a glass tube in a horizontal line. On the left a coiled filament, labelled cathode, is joined to "
       "a small source labelled heater. On the right a thick block with a slanted face, labelled target, is joined to "
       "a cooling pipe. A high voltage V joins the cathode to the target below the tube. A narrow beam of electrons, "
       "labelled electrons, goes from the filament to the slanted face. From the spot where it hits, three straight "
       "arrows labelled X-rays go down through a small window labelled beryllium window in the wall of the tube.")

T0, T1, TY = 0.0, 6.0, 0.75         # the glass tube: from x = T0 to T1, half height TY
SPOT = (4.6, 0.0)                    # where the beam hits the slanted face
WIN = (4.25, 4.95)                   # the window in the lower wall
VY = -1.75                           # the wire of the high voltage


@figure("q1-05-tube", size=(FULL, 2.3), alt=ALT)
def tube(c):
    c.rounded_rect(T0, -TY, T1, TY, 0.5, color="ink", width=style.VECTOR)
    c.segment((WIN[0], -TY), (WIN[1], -TY), color="accent", width=2.0)
    # the filament: a coil between two leads that leave the tube on the left
    coil = [(0.85 + 0.12 * math.sin(6 * math.pi * s / 60), -0.3 + 0.6 * s / 60) for s in range(61)]
    c.path(coil, color="ink", width=style.VECTOR)
    c.path([(0.85, -0.3), (-0.6, -0.3)], color="ink", width=style.CTRL)
    c.path([(0.85, 0.3), (-0.6, 0.3)], color="ink", width=style.CTRL)
    c.rounded_rect(-1.3, -0.45, -0.6, 0.45, 0.1, color="ink", width=style.VECTOR)
    c.text((-0.95, 0.45), "heater", pos="above", gap=3)
    c.text((0.85, 0.3), "cathode", pos="above", gap=4)
    # the target: a block with a face slanted at 45 degrees, and the pipe of the cooling water
    face = [(SPOT[0] - 0.45, -0.45), (SPOT[0] + 0.45, 0.45)]
    c.region([face[0], face[1], (T1 + 0.6, 0.45), (T1 + 0.6, -0.45)], color="ink", k=0.7)
    c.polygon([face[0], face[1], (T1 + 0.6, 0.45), (T1 + 0.6, -0.45)], color="ink", width=style.VECTOR)
    c.polygon([(T1 + 0.6, -0.2), (T1 + 1.4, -0.2), (T1 + 1.4, 0.2), (T1 + 0.6, 0.2)], color="ink",
              width=style.VECTOR)
    c.text((T1 + 0.1, 0.45), "target", pos="above right", gap=3)
    # the beam of electrons and the X-rays
    c.arrow((1.05, 0.0), (SPOT[0] - 0.05, 0.0), color="ink", width=1.6)
    c.text((2.5, 0.0), "electrons", pos="above", gap=4)
    for x in (4.3, 4.6, 4.9):
        c.arrow(SPOT, (x, -1.35), color="accent", width=style.VECTOR)
    c.text((4.95, -1.2), "X-rays", pos="right", color="accent")
    c.text((WIN[0], -TY), "beryllium window", pos="below left", gap=3)
    # the high voltage between the cathode and the target
    c.path([(-0.95, -0.45), (-0.95, VY), (2.8, VY)], color="ink", width=style.CTRL)
    c.path([(3.2, VY), (T1 + 0.3, VY), (T1 + 0.3, -0.45)], color="ink", width=style.CTRL)
    # the long thin plate is the positive side, joined to the target
    c.segment((2.8, VY - 0.13), (2.8, VY + 0.13), color="ink", width=1.6)
    c.segment((3.2, VY - 0.25), (3.2, VY + 0.25), color="ink", width=style.VECTOR)
    c.label((3.0, VY - 0.25), "V", pos="below")
