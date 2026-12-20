"""M2, Chapter 1, fig:sho-predict. The two questions of the Predict box.

(a) The same phone on the same spring, pulled down by 2 cm and by 4 cm from its position of rest (dashed), drawn to
one scale. (b) The same pendulum, let go from 10 and from 60 degrees.
"""

import math

from _m2_01 import BODY, phone

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("(a) Two identical springs hang side by side from a shelf, each with a phone at its lower end. A dashed line "
       "marks the position of rest. The left phone is pulled down 2 centimetres below it and the right phone 4 "
       "centimetres. A question mark stands between them. (b) Two identical pendulums hang from a beam. The left one "
       "is pulled aside to 10 degrees from the vertical and the right one to 60 degrees. A question mark stands "
       "between them.")

S = 0.12   # drawing units per centimetre


@figure("m2-01-predict", size=(FULL, 2.3), panels=2, ratios=(1.0, 1.15), share=False, alt=ALT)
def predict(a, b):
    ph.ceiling(a, -0.8, 2.8, 3.0)
    rest = 1.2
    a.segment((-0.6, rest), (2.6, rest), color="muted", width=style.CTRL, dash="dashed")
    for x, d in ((0.0, 2), (2.0, 4)):
        y = rest - S * d
        ph.spring(a, (x, 3.0), (x, y + 0.35), coils=9, width=0.2)
        phone(a, (x, y))
        a.segment((x + 0.3, rest), (x + 0.3, y), color="ink", width=style.CTRL)
        a.label((x + 0.3, (rest + y) / 2), f"{d}\\,\\mathrm{{cm}}", pos="right", gap=2)
    a.label((1.0, 1.9), "?", size="large")
    a.caption = "two pulls"

    ph.ceiling(b, -0.6, 4.2, 3.0)
    L = 2.4
    for x, deg in ((0.6, 10), (3.0, 60)):
        th = math.radians(deg)
        p = (x, 3.0)
        q = (x + L * math.sin(th), 3.0 - L * math.cos(th))
        b.segment(p, (x, 3.0 - L - 0.2), color="muted", width=style.CTRL, dash="dashed")
        b.segment(p, q, color="ink", width=ph.PART)
        ph.ball(b, q, r=0.14, fill="ink", k=0.86)
        if deg == 10:
            b.angle(p, (x, 0.0), q, r=40)
            b.label((x + 0.55 * L * math.sin(th) + 0.05, 3.0 - 0.55 * L), f"{deg}^\\circ", pos="right", gap=2)
        else:
            b.angle(p, (x, 0.0), q, label=f"{deg}^\\circ", r=18)
    b.label((2.0, 1.2), "?", size="large")
    b.caption = "two swings"
