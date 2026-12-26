"""S15, Chapter 6, fig:imp-ex-person (ex:imp-person). A person in the front seat of the Camry, seen from the side,
forward (to the right) positive. The momentum p of the person before the stop is the hollow-headed arrow above
them, the same in both panels. (a) With a belt: the belt crosses the chest to the hip, and the pull of the belt on
the person acts at the chest, backward; Delta t = 0.10 s (PDT1 of _s15_06b.py). (b) With no belt: the person has
slid forward and the chest meets the rim of the steering wheel, which pushes back on it; Delta t = 0.010 s (PDT2).
The force arrows are not to scale: the force in (b) is ten times the force in (a), and its arrow is twice as long.
"""

import math

from _s15_06b import PDT1, PDT2, RIM, cabin, momentum_arrow, positive, seated

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert PDT1 == 0.10 and PDT2 == 0.010
YP = 1.38                    # the height of the momentum arrows
LF = 0.55                    # the length of the force arrow in (a); (b) is twice as long

ALT = ("Two side views of a person in the front seat of a car that faces right. A thin arrow below each floor points "
       "right and is marked positive. Above each person a hollow-headed arrow points right, marked p. (a) The "
       "person sits upright with a belt across the chest to the hip, hands on the steering wheel. An arrow from the "
       "chest points back, marked pull of the belt. Marked delta t = 0.10 s. (b) No belt. The person has slid "
       "forward and leans over the steering wheel, the chest against its rim. A longer arrow from that point "
       "points back, marked push of the wheel. Marked delta t = 0.010 s.")


@figure("s15-06-ex-person", size=(4.7, 1.9), panels=2, alt=ALT)
def ex_person(a, b):
    for c in (a, b):
        c.view(-1.45, 1.35, -0.45, 1.62)
    a.caption = "with a belt"
    cabin(a)
    chest, sh = seated(a, (0.1, 0.42))
    a.path([(sh[0] - 0.07, sh[1] + 0.02), (0.2, 0.41)], color="muted", width=3.0)
    tip = ph.force(a, chest, (-LF, 0.0), color="ink")
    a.text((tip[0] - 0.04, tip[1]), "pull of the belt", pos="left")
    momentum_arrow(a, (-0.25, YP), (0.45, YP))
    a.label((0.1, YP + 0.04), r"\mathbf{p}", pos="above")
    a.label((1.3, -0.25), r"\Delta t = 0.10\,\mathrm{s}", pos="left")
    positive(a, (-1.3, -0.33))

    b.caption = "no belt"
    cabin(b)
    hip = (0.22, 0.42)
    tilt = 51.8
    _, sh = seated(b, hip, tilt=tilt, arms=False)
    rx = RIM[0][0] + (RIM[1][0] - RIM[0][0]) * (sh[1] - RIM[0][1]) / (RIM[1][1] - RIM[0][1])
    assert abs(rx - sh[0]) < 0.01 and abs(math.hypot(sh[0] - hip[0], sh[1] - hip[1]) - 0.5) < 1e-9
    tip = ph.force(b, sh, (-2 * LF, 0.0), color="ink")
    b.text((tip[0] - 0.04, tip[1]), "push of the wheel", pos="left")
    momentum_arrow(b, (0.05, YP), (0.75, YP))
    b.label((0.4, YP + 0.04), r"\mathbf{p}", pos="above")
    b.label((1.3, -0.25), r"\Delta t = 0.010\,\mathrm{s}", pos="left")
    positive(b, (-1.3, -0.33))
