"""R1, Chapter 2, fig:pst-lightning. Einstein's lightning on the train (1920, Chapter 9), not to scale.

(a) Lightning strikes the ground at A and B, 200 m apart, at the same time in the frame of the ground. The passenger
at the middle of the train is beside the midpoint M. (b) A moment later: the passenger has moved toward B and meets
the light from B, while the light from A is still on its way. The train is drawn at 0.25c so that its motion shows:
the light from B meets her at t = (AB/2)/(c + v), when the light from A is still behind her.
"""

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

S = 0.025                         # drawing units per metre
AB = 200.0
B_DRAWN = 0.25                    # the speed of the train in the drawing, in units of c
T_MEET = (AB / 2) / (1 + B_DRAWN)       # c t when the light from B meets the passenger, in metres
X_PASS = AB / 2 + B_DRAWN * T_MEET      # where she is then
assert abs(X_PASS - (AB - T_MEET)) < 1e-9 and T_MEET < X_PASS

ALT = ("Two panels, one above the other. In the first a long train moves to the right along the ground, and two "
       "bolts of lightning strike the ground at A and B, at the two ends of the train, at the same time. A passenger "
       "at the middle of the train is above the midpoint M of A and B. In the second, a moment later, the train has "
       "moved to the right. The light from B has reached the passenger, while the light from A, an arrow from the "
       "left, has not reached her yet.")


def bolt(c, x):
    pts = [(x - 0.05, 1.55), (x + 0.12, 1.25), (x - 0.06, 1.1), (x + 0.1, 0.8), (x, 0.5)]
    c.path(pts, color="accent", width=1.4)


def scene(c, shift: float):
    ph.ground(c, -0.6, 5.6, 0.0)
    x0, x1 = S * shift, S * (AB + shift)
    for x in (x0 + 0.5, x0 + 0.8, x1 - 0.8, x1 - 0.5):
        c.circle((x, 0.1), 0.1, color="ink", width=style.CONSTR, fill="white")
    c.rounded_rect(x0, 0.2, x1, 0.62, 0.08, color="ink", width=ph.PART, fill=tint("muted", 0.88))
    xp = S * (AB / 2 + shift)
    ph.person(c, (xp, 0.24), h=0.34)
    for x, name in ((0.0, "A"), (S * AB, "B"), (S * AB / 2, "M")):
        c.tick((x, 0.0), (0, -1), length=4.0)
        c.label((x, 0.0), r"\mathrm{" + name + "}", pos="below", gap=6)


@figure("r1-02-lightning", size=(FULL, 3.4), panels=2, cols=1, alt=ALT)
def lightning(a, b):
    scene(a, 0.0)
    bolt(a, 0.0)
    bolt(a, S * AB)
    a.arrow((S * 80, 1.0), (S * 120, 1.0), color="ink", width=style.VECTOR)
    a.label((S * 120, 1.0), "v", pos="right")
    a.caption = "the strikes, at once for the ground"
    scene(b, B_DRAWN * T_MEET)
    b.arrow((0.0, 0.85), (S * T_MEET, 0.85), color="accent", width=1.1)
    b.arrow((S * AB, 0.85), (S * X_PASS, 0.85), color="accent", width=1.1)
    b.text((S * T_MEET / 2, 0.85), "light from A", pos="above", color="accent", gap=3)
    b.text((S * (AB + X_PASS) / 2, 0.85), "light from B", pos="above", color="accent", gap=3)
    b.caption = "a moment later"
