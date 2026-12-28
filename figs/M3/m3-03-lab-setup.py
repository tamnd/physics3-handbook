"""M3, Chapter 3, fig:act-lab-setup. The set-up of the lab of @sec:act-thrown-ball-lab, not to scale. (a) As the phone
sees it: two people about 2.5 m apart with their shoulders to a plain wall, a tennis ball tossed between them along
the model path of _m3_03b (every eighth frame), and a metre stick taped level on the wall, about 1 m up. (b) From
above: the wall, the line of the throw just in front of it, and the phone about 4 m in front, square to the wall,
with its field of view dotted."""

import numpy as np

import _m3_03 as k
import _m3_03b as kb
from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

HAND = 1.0                                   # m, the height of the hands
P = kb.CLEAN[::8] + np.array([0.0, HAND])
END = kb.CLEAN[-1, 0]
BODY = tint("ink", 0.86)
ALT = ("Two panels. (a) Two stick figures stand apart in front of a wall, the left one facing right and the right "
       "one facing left, each with a hand held out at about 1 metre. A row of small dots arcs from one hand to the "
       "other, rising about 0.8 metres. A metre stick hangs level on the wall between them, below the arc. (b) The "
       "same from above: a hatched wall along the top, a line for the throw just in front of it, and a phone far "
       "below, with two dotted lines that show what it sees.")


@figure("m3-03-lab-setup", size=(FULL, 2.6), panels=2, alt=ALT)
def lab_setup(a, b):
    a.view(-1.0, 3.4, -0.05, 2.1)
    k.hands_person(a, (0.0, HAND), 1)
    k.hands_person(a, (END, P[-1, 1]), -1)
    ph.ground(a, -1.0, 3.4, 0.0)
    a.polygon([(END / 2 - 0.5, 0.86), (END / 2 + 0.5, 0.86), (END / 2 + 0.5, 0.90), (END / 2 - 0.5, 0.90)],
              fill=BODY, color="ink", width=style.CTRL)
    for x in np.arange(0, 1.01, 0.1):
        a.segment((END / 2 - 0.5 + x, 0.86), (END / 2 - 0.5 + x, 0.88), color="ink", width=style.CONSTR)
    a.text((END / 2, 0.86), "metre stick", pos="below", gap=3)
    for p in P:
        a.point(p, color="series1", r=1.3)
    a.caption = "as the phone sees it"
    b.view(-1.0, 3.4, -4.3, 0.5)
    ph.surface(b, (-0.8, 0.0), (3.2, 0.0))
    b.segment((0.0, -0.25), (END, -0.25), color="series1", width=style.VECTOR)
    b.text((END / 2, -0.25), "line of the throw", pos="below", gap=3)
    for x in (0.0, END):
        b.circle((x, -0.25), 0.12, color="ink", width=style.CTRL, fill="white")
    cam = np.array([END / 2, -3.9])
    b.rounded_rect(cam[0] - 0.15, cam[1] - 0.08, cam[0] + 0.15, cam[1] + 0.08, r=0.03, color="ink", width=ph.PART)
    for x in (-0.6, END + 0.6):
        b.segment(cam, (x, -0.05), color="muted", width=style.CONSTR, dash="dotted")
    b.text((cam[0], cam[1] - 0.08), "phone", pos="below", gap=3)
    ph.dimension(b, (3.1, -3.9), (3.1, 0.0), r"\approx 4\,\mathrm{m}")
    b.caption = "from above"
