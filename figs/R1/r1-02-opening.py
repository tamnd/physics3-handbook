"""R1, Chapter 2, fig:pst-opening. The flash in the coach, the question of the chapter.

A coach 24 m long moves to the right along a platform at v. A lamp at its middle has just flashed, and two pulses of
light run toward the rear door and the front door. A passenger sits in the coach and a person stands on the platform.
The drawing is to scale along the coach: 0.25 units of the drawing per metre.
"""

from _r1_02 import L_COACH

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

S = 0.25                          # drawing units per metre
X0 = 0.4                          # the rear end of the coach
X1 = X0 + S * L_COACH             # the front end
XM = (X0 + X1) / 2
YL = 1.47                         # the height of the two pulses, above the head of the passenger
assert abs(X1 - X0 - 6.0) < 1e-12

ALT = ("A railway coach 24 metres long on a platform, with an arrow v that shows it moving to the right. A lamp at the "
       "middle of the ceiling has just flashed, and two arrows of light run from it, one toward the rear door at the "
       "left end and one toward the front door at the right end. A passenger stands in the coach, and a person "
       "stands on the platform to the right of the coach.")


@figure("r1-02-opening", size=(FULL, 2.3), alt=ALT)
def opening(c):
    ph.ground(c, -0.3, 9.2, 0.0)
    # the coach on its wheels
    for x in (X0 + 0.6, X0 + 1.0, X1 - 1.0, X1 - 0.6):
        c.circle((x, 0.14), 0.14, color="ink", width=ph.PART, fill="white")
    c.rounded_rect(X0, 0.3, X1, 1.9, 0.12, color="ink", width=ph.PART, fill=tint("muted", 0.88))
    for x0 in (X0 + 0.12, X1 - 0.47):
        c.rounded_rect(x0, 0.4, x0 + 0.35, 1.6, 0.04, color="ink", width=style.CONSTR, fill="white")
    c.text((X0 + 0.3, 1.9), "rear door", pos="above", gap=4)
    c.text((X1 - 0.3, 1.9), "front door", pos="above", gap=4)
    # the lamp and the two pulses
    lamp = (XM, 1.68)
    c.circle(lamp, 0.09, color="accent", width=style.CONSTR, fill=tint("accent", 0.4))
    c.text(lamp, "lamp", pos="above", gap=8)
    for sgn in (-1, 1):
        c.arrow((XM + sgn * 0.3, YL), (XM + sgn * 2.1, YL), color="accent", width=1.1)
    c.text((XM - 1.2, YL), "light", pos="above", color="accent", gap=2)
    c.text((XM + 1.2, YL), "light", pos="above", color="accent", gap=2)
    # the passenger in the coach
    ph.person(c, (X0 + 1.5, 0.4), h=0.92)
    c.text((X0 + 1.72, 0.75), "passenger", pos="right", gap=2)
    # the motion of the coach
    c.arrow((XM - 0.5, 2.45), (XM + 0.7, 2.45), color="ink", width=style.VECTOR)
    c.label((XM + 0.7, 2.45), "v", pos="right")
    ph.dimension(c, (X0, -0.4), (X1, -0.4), r"24\ \mathrm{m}")
    # the person on the platform
    ph.person(c, (8.2, 0.0), h=1.5, arm=-70)
    c.text((8.2, 0.0), "on the platform", pos="below", gap=6)
