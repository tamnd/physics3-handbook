"""F1, Chapter 4, fig:dan-lab-setup. The pendulum of lab:dan-pendulum-exponent: a nut on a thread, taped to the edge
of a shelf, drawn at a small amplitude theta0 from the dashed vertical. The length L runs from the edge to the centre
of the nut. A phone at the side shows a stopwatch for 10 swings. Not to scale.
"""

import math

from phb.figlib import WIDE, figure, style, tint

TOP, LEN = 2.0, 1.6
TH = math.radians(9)
PIV = (1.2, TOP)
NUT = (PIV[0] + LEN * math.sin(TH), TOP - LEN * math.cos(TH))

ALT = ("A shelf at the top left, drawn as a shaded block, with a small piece of tape on its front edge. A thread "
       "hangs from the tape to a hexagonal nut, swung a little to the right of a dashed vertical line. The angle "
       "between the thread and the vertical is marked theta zero. A double arrow beside the vertical, marked L, runs "
       "from the edge of the shelf to the height of the centre of the nut. On the right, a phone shows the words 10 "
       "swings.")


@figure("f1-04-lab-setup", size=(WIDE, 2.4), alt=ALT)
def lab_setup(c):
    c.path([(0.0, TOP), (1.35, TOP), (1.35, TOP + 0.18), (0.0, TOP + 0.18)], color="ink", width=0.6, closed=True,
           fill=tint("ink", 0.85))
    c.text((0.5, TOP + 0.09), "shelf", pos="center")
    c.path([(1.12, TOP - 0.06), (1.28, TOP - 0.06), (1.28, TOP + 0.08), (1.12, TOP + 0.08)], color="accent",
           width=0.5, closed=True, fill=tint("accent", 0.6))
    c.text((1.35, TOP + 0.08), "tape", pos="above right", gap=2)
    c.path([PIV, (PIV[0], TOP - LEN - 0.15)], color="muted", width=style.CTRL, dash="dashed")
    c.path([PIV, NUT], color="ink", width=0.7)
    hexagon = [(NUT[0] + 0.08 * math.cos(math.radians(30 + 60 * k)),
                NUT[1] + 0.08 * math.sin(math.radians(30 + 60 * k))) for k in range(6)]
    c.path(hexagon, color="ink", width=0.7, closed=True, fill=tint("accent", 0.7))
    c.text((NUT[0] + 0.1, NUT[1]), "nut", pos="right", gap=3)
    c.arc(PIV, 0.55, -90, -90 + math.degrees(TH), color="ink", width=style.CTRL)
    c.label((PIV[0] + 0.15, TOP - 0.68), r"\theta_0", pos="right", gap=3)
    c.arrow((PIV[0] - 0.15, TOP), (PIV[0] - 0.15, NUT[1]), both=True, width=0.6)
    c.label((PIV[0] - 0.15, (TOP + NUT[1]) / 2), "L", pos="left", gap=2)
    c.rounded_rect(2.6, 0.5, 3.15, 1.5, 0.07, color="ink", width=0.7, fill="white")
    c.rounded_rect(2.65, 0.6, 3.1, 1.4, 0.03, color="muted", width=0.4, fill=tint("accent", 0.9))
    c.text((2.875, 1.1), "10", pos="center")
    c.text((2.875, 0.88), "swings", pos="center")
