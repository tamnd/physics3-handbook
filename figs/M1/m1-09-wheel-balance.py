"""M1, Chapter 9, fig:wheel-balance. The two kinds of imbalance of a wheel. (a) Static: an extra mass on the rim puts
the centre of mass off the axle; the bearing must pull it inward with a force that turns with the wheel, and a
balance mass on the opposite side of the rim cures it. (b) Dynamic: the wheel seen edge on; two extra masses on
opposite sides of the axle, one near the outer face and one near the inner face, act as the tilted dumbbell of
fig:dumbbell-tilted; balance masses in the two other corners cure it."""

import math

from phb.figlib import FULL, figure, style, tint

ALT = ("Two drawings of a car wheel. Left, the wheel face on, with spokes: an extra mass sits on the rim at the upper "
       "right, and the centre of mass, a small mark, is a little off the axle toward it. An arrow F at the axle "
       "points the other way, and a hollow balance mass sits on the rim at the lower left. Right, the wheel edge on, "
       "a tall rounded box on a horizontal axle, its outer face on the left and its inner face on the right: one "
       "extra mass at the top near the outer face and one at the bottom near the inner face, joined by a dashed line "
       "through the centre. Hollow balance masses sit at the top near the inner face and at the bottom near the "
       "outer face.")


def mass(c, p, hollow=False):
    s = 0.12
    c.rounded_rect(p[0] - s, p[1] - s, p[0] + s, p[1] + s, 0.03, color="ink", width=style.VECTOR,
                   fill="white" if hollow else tint("accent", 0.35))


@figure("m1-09-wheel-balance", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def balance(a, b):
    # (a) static imbalance, face on
    a.view(-1.9, 2.3, -1.45, 1.45)
    R = 1.1
    a.circle((0, 0), R, color="ink", width=2.6, fill=tint("muted", 0.85))
    a.circle((0, 0), 0.78, color="ink", width=style.VECTOR, fill="white")
    for k in range(4):
        u = math.radians(90 * k)
        a.segment((0.12 * math.cos(u), 0.12 * math.sin(u)), (0.78 * math.cos(u), 0.78 * math.sin(u)), color="muted",
                  width=2.0)
    a.circle((0, 0), 0.12, color="ink", width=style.VECTOR, fill=tint("muted", 0.4))
    h = math.radians(40)
    pm = (0.9 * math.cos(h), 0.9 * math.sin(h))
    mass(a, pm)
    a.text((pm[0] + 0.15, pm[1] + 0.1), "extra mass", pos="above right")
    cm = (0.26 * math.cos(h), 0.26 * math.sin(h))
    a.point(cm, r=2.4, color="accent")
    a.label(cm, r"\mathrm{cm}", pos="above right", color="accent")
    a.arrow((0, 0), (-0.62 * math.cos(h), -0.62 * math.sin(h)), color="accent", width=style.CURVE,
            label=r"\mathbf{F}", pos="below right", at=0.75)
    pb = (-0.9 * math.cos(h), -0.9 * math.sin(h))
    mass(a, pb, hollow=True)
    a.text((pb[0] - 0.15, pb[1] - 0.1), "balance mass", pos="below left")
    a.caption = "static imbalance"
    # (b) dynamic imbalance, edge on
    b.view(-1.9, 2.3, -1.45, 1.45)
    w, s = 0.32, 0.12
    b.segment((-1.3, 0), (1.3, 0), color="ink", width=2.4)
    b.rounded_rect(-w, -R, w, R, 0.18, color="ink", width=2.6, fill=tint("muted", 0.85))
    p1, p2 = (-w + 0.14, 0.88), (w - 0.14, -0.88)
    b.segment(p1, p2, color="ink", width=style.CTRL, dash="dashed")
    mass(b, p1)
    mass(b, p2)
    mass(b, (w - 0.14, 0.88), hollow=True)
    mass(b, (-w + 0.14, -0.88), hollow=True)
    b.text((-w, -R), "outer face", pos="below left", color="mutedtext")
    b.text((w, -R), "inner face", pos="below right", color="mutedtext")
    b.text((w + 0.1, 0.9), "balance masses", pos="right")
    b.segment((w + 0.1, 0.9), (w - 0.02, 0.88), color="muted", width=style.CONSTR)
    b.text((-w - 0.1, 0.5), "extra masses", pos="left")
    b.segment((-w - 0.1, 0.5), (p1[0] - 0.06, p1[1] - s), color="muted", width=style.CONSTR)
    b.caption = "dynamic imbalance"
