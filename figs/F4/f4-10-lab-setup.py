"""F4, Chapter 10, fig:bsl-lab-setup. The set-up of the drum lab, from above and from the side.

(a) From above: the head of radius 1 inside its rim (two circles), the strike points C at the centre and H at r = 1/2,
the fingertip F at the centre for the third strike (a ring round C), and the phone as a small rounded box over the
rim, off to the side. (b) From the side, to the same scale (head 40 cm across = 2 units): the frame of the drum on a
folded towel, the head drawn in the shape of mode (1, 1) with its swing much enlarged, the phone held 20 cm = 1 unit
above the rim, and the dashed line straight above the centre, where the two halves of the mode cancel.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint

TOP = 0.25
XS = np.linspace(-1, 1, 201)
SWING = 0.07 * np.sin(math.pi * XS)

ALT = ("(a) A drum seen from above: a circle with a thick rim. A dot at the centre is labelled C, with a ring "
       "round it labelled F for the fingertip; a second dot halfway to the rim is labelled H. A small box at the "
       "upper right, over the rim, is the phone. (b) The same drum from the side, resting on a folded towel. Its "
       "head is drawn bent up on one side and down on the other. The phone is held above the rim, 20 centimetres "
       "up, and a dashed line rises from the centre of the head.")


@figure("f4-10-lab-setup", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def lab_setup(a, b):
    a.view(-1.35, 1.6, -1.3, 1.3)
    a.circle((0, 0), 1.08, color="ink", width=style.CURVE, fill=tint("ink", 0.85))
    a.circle((0, 0), 1.0, color="ink", width=style.CTRL, fill=tint("ink", 0.96))
    a.circle((0, 0), 0.14, color="ink", width=style.CTRL)
    a.point((0, 0), color="accent", r=1.8)
    a.label((0, 0), "\\mathrm{C}", pos="below", size="small", gap=11)
    a.label((0, 0.14), "\\mathrm{F}", pos="above", size="small", gap=1.5)
    a.point((0.5, 0), color="accent", r=1.8)
    a.label((0.5, 0), "\\mathrm{H}", pos="below", size="small", gap=2.5)
    a.rounded_rect(0.85, 0.55, 1.2, 1.15, 0.05, color="ink", width=style.VECTOR, fill="white")
    a.text((1.2, 0.85), "phone", pos="right", size="small")
    a.caption = "from above"

    b.view(-1.45, 1.75, -0.45, 1.6)
    b.rounded_rect(-1.15, -0.2, 1.15, 0.0, 0.08, color="muted", width=style.CTRL, fill=tint("ink", 0.9))
    b.text((-1.15, -0.1), "towel", pos="left", size="small")
    b.path([(-1.0, 0.0), (-1.0, TOP), (-1.08, TOP), (-1.08, 0.0)], color="ink", width=style.CTRL, closed=True,
           fill=tint("ink", 0.7))
    b.path([(1.0, 0.0), (1.0, TOP), (1.08, TOP), (1.08, 0.0)], color="ink", width=style.CTRL, closed=True,
           fill=tint("ink", 0.7))
    b.path(list(zip(XS, TOP + SWING, strict=True)), color="accent", width=style.CURVE)
    b.path([(0, TOP), (0, 1.5)], color="muted", width=style.CTRL, dash="dashed")
    b.rounded_rect(0.78, TOP + 1.0, 1.22, TOP + 1.08, 0.02, color="ink", width=style.VECTOR, fill="white")
    b.arrow((1.32, TOP), (1.32, TOP + 1.0), color="muted", width=style.CONSTR, both=True)
    b.label((1.32, TOP + 0.5), "20\\,\\mathrm{cm}", pos="right", size="small", gap=2)
    b.text((1.0, TOP + 1.08), "phone", pos="above", size="small")
    b.caption = "from the side"
