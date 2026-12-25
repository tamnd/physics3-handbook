"""R1, Chapter 2, fig:pst-lab-setup and lab:pst-sync. The set-up of the lab, as a diagram, not to scale.

Two Raspberry Pi Pico boards, A and B, joined by a coaxial cable of 50 m. Its centre wire goes to pin GP15 of each
board through a resistor of 50 ohm; the shield (not drawn) goes to the ground of each board. A push button joins
pin GP14 of both boards to ground by two equal leads. One computer powers and reads both boards over USB.
"""

import math

from phb.figlib import FULL, figure, style, tint

ALT = ("A diagram. Two small boards, A on the left and B on the right, sit on a line. A computer above them is joined "
       "to each board by a USB cable. Pin GP15 of each board goes through a resistor of 50 ohm to the end of a long "
       "coaxial cable of 50 metres, drawn coiled between the boards. Pin GP14 of each board goes by a lead of the "
       "same length to one side of a push button between the boards, and the other side of the button goes to "
       "ground.")


def box(c, x0, y0, x1, y1, fill=0.85):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=style.VECTOR, fill=tint("muted", fill))


def resistor(c, x0, x1, y):
    """A zigzag resistor from x0 to x1 at the height y."""
    n, h = 6, 0.07
    pts = [(x0, y), (x0 + 0.05, y)]
    for k in range(n):
        pts.append((x0 + 0.05 + (k + 0.5) * (x1 - x0 - 0.1) / n, y + (h if k % 2 == 0 else -h)))
    pts += [(x1 - 0.05, y), (x1, y)]
    c.path(pts, color="ink", width=style.VECTOR)


@figure("r1-02-lab-setup", size=(FULL, 2.4), alt=ALT)
def lab_setup(c):
    # the computer and the two USB cables
    box(c, 2.5, 2.1, 3.5, 2.6, fill=0.92)
    c.text((3.0, 2.35), "computer", pos="center")
    for x in (0.7, 5.3):
        c.path([(3.0 + (x - 3.0) * 0.17, 2.1), (x, 1.6)], color="mutedtext", width=style.CONSTR, dash="dashed")
    c.text((1.75, 1.95), "USB", pos="center", color="mutedtext")
    c.text((4.25, 1.95), "USB", pos="center", color="mutedtext")
    # the boards
    box(c, 0.2, 0.6, 1.2, 1.6)
    box(c, 4.8, 0.6, 5.8, 1.6)
    c.text((0.7, 1.1), "A", pos="center")
    c.text((5.3, 1.1), "B", pos="center")
    c.text((0.7, 0.6), "Pico", pos="below", gap=4)
    c.text((5.3, 0.6), "Pico", pos="below", gap=4)
    # GP15, the resistors and the coiled cable
    y = 1.35
    resistor(c, 1.2, 1.7, y)
    resistor(c, 4.3, 4.8, y)
    c.label((1.45, y + 0.07), r"50\ \Omega", pos="above", gap=3)
    c.label((4.55, y + 0.07), r"50\ \Omega", pos="above", gap=3)
    c.text((1.2, y), "GP15", pos="above left", gap=2)
    c.text((4.8, y), "GP15", pos="above right", gap=2)
    c.path([(1.7, y), (2.2, y)], color="ink", width=2.0)
    c.path([(3.8, y), (4.3, y)], color="ink", width=2.0)
    # the coil: five turns between x = 2.2 and 3.8
    pts = []
    for k in range(201):
        t = k / 200
        ang = 2 * math.pi * 5 * t
        pts.append((2.2 + 1.6 * t + 0.12 * math.sin(ang), y + 0.18 * (1 - math.cos(ang)) / 2))
    c.path(pts, color="ink", width=2.0)
    c.text((3.0, y + 0.22), "coaxial cable, 50 m", pos="above", gap=3)
    # GP14, the equal leads and the button
    yb = 0.85
    c.path([(1.2, yb), (2.75, yb)], color="accent", width=style.VECTOR)
    c.path([(4.8, yb), (3.25, yb)], color="accent", width=style.VECTOR)
    c.text((1.2, yb), "GP14", pos="below left", gap=2)
    c.text((4.8, yb), "GP14", pos="below right", gap=2)
    c.path([(2.75, yb), (3.25, yb)], color="accent", width=style.VECTOR)
    c.point((3.0, yb), color="accent", r=2.0)
    c.path([(3.0, yb), (3.0, 0.62)], color="ink", width=style.VECTOR)
    c.path([(2.88, 0.62), (3.12, 0.72)], color="ink", width=style.VECTOR)
    c.path([(3.0, 0.58), (3.0, 0.38)], color="ink", width=style.VECTOR)
    for k, w in enumerate((0.14, 0.09, 0.04)):
        c.path([(3.0 - w, 0.38 - 0.05 * k), (3.0 + w, 0.38 - 0.05 * k)], color="ink", width=style.VECTOR)
    c.text((3.12, 0.66), "button", pos="right", gap=4)
    c.text((3.14, 0.33), "ground", pos="right", gap=4)
