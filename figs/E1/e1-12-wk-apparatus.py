"""E1, Chapter 12, fig:mxw-wk-apparatus. The measurement of Weber and Kohlrausch (1856) as a diagram, not to scale.
(a) The charge of a Leyden jar is shared with a large ball (step 1); the ball then shares its charge with the fixed
ball of a torsion balance, and the twist of the fibre measures the force on the movable ball (step 2). (b) The rest
of the charge of the jar flows to earth through tubes of water (a large resistance, so the discharge is slow next to
a spark but quick next to the swing) and a coil of many turns; the needle in the coil, seen from above, swings
through the first angle phi."""

import math

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

ALT = ("Two diagrams. (a) A Leyden jar, a glass jar coated with metal foil, touches a large metal ball on a stand "
       "(step 1). The ball then touches the fixed small ball of a torsion balance, where a movable small ball on an "
       "arm hangs from a thin fibre and is pushed away (step 2). (b) The jar is joined through a long tube of "
       "water, drawn as a resistor, to a coil of many turns and then to earth. Inside the coil, seen from above, a "
       "magnetic needle has turned from its rest position, drawn dashed, through the angle phi.")


def jar(c, x, y0=-0.85, w=0.5, h=1.0):
    """A Leyden jar: a glass jar with foil on the lower part, a rod and a knob; returns the knob."""
    c.rounded_rect(x - w / 2, y0, x + w / 2, y0 + h, 0.05, color="ink", width=style.VECTOR)
    c.region([(x - w / 2, y0), (x + w / 2, y0), (x + w / 2, y0 + 0.6 * h), (x - w / 2, y0 + 0.6 * h)],
             color="accent", k=0.7)
    top = (x, y0 + h + 0.3)
    c.segment((x, y0 + 0.2), top, color="ink", width=style.VECTOR)
    c.circle((top[0], top[1] + 0.06), 0.06, color="ink", width=style.VECTOR, fill=tint("muted", 0.7))
    return (top[0], top[1] + 0.12)


def earth(c, p):
    x, y = p
    for k, half in enumerate((0.14, 0.09, 0.04)):
        c.segment((x - half, y - 0.06 * k), (x + half, y - 0.06 * k), color="ink", width=style.VECTOR)


@figure("e1-12-wk-apparatus", size=(FULL, 2.4), panels=2, cols=2, alt=ALT)
def wk_apparatus(a, b):
    a.view(-1.75, 1.75, -1.15, 1.1)
    knob = jar(a, -1.35)
    a.text((-1.35, -0.85), "Leyden jar", pos="below", size="footnotesize")
    a.circle((-0.25, 0.35), 0.38, color="ink", width=style.VECTOR, fill=tint("muted", 0.8))
    a.segment((-0.25, -0.03), (-0.25, -0.85), color="ink", width=style.VECTOR)
    a.text((-0.25, -0.85), "large ball", pos="below", size="footnotesize")
    a.path([knob, (-0.63, 0.35)], color="accent", width=style.CTRL, dash="dashed", arrow="->")
    a.text((-1.0, 0.55), "1", pos="above", color="accent", size="footnotesize")
    a.rounded_rect(0.55, -0.85, 1.65, 0.75, 0.05, color="muted", width=style.CTRL, fill=tint("muted", 0.92))
    a.segment((1.1, 0.75), (1.1, -0.1), color="ink", width=style.CTRL)
    a.segment((0.75, -0.1), (1.45, -0.1), color="ink", width=style.VECTOR)
    a.circle((0.75, -0.1), 0.07, color="ink", width=style.VECTOR, fill=tint("accent", 0.6))
    a.circle((0.75, -0.42), 0.07, color="ink", width=style.VECTOR, fill=tint("accent", 0.6))
    a.segment((0.75, -0.49), (0.75, -0.85), color="ink", width=style.CTRL)
    a.path([(0.13, 0.35), (0.68, -0.38)], color="accent", width=style.CTRL, dash="dashed", arrow="->")
    a.text((0.42, 0.0), "2", pos="above right", color="accent", size="footnotesize")
    a.text((1.1, -0.85), "torsion balance", pos="below", size="footnotesize")
    a.caption = "the charge, by a force"

    b.view(-1.75, 1.75, -1.15, 1.1)
    knob = jar(b, -1.35)
    earth(b, (-1.35, -0.85 - 0.12))
    b.segment((-1.35, -0.85), (-1.35, -0.97), color="ink", width=style.VECTOR)
    ph.wire(b, [knob, (-1.35, 0.85), (-0.9, 0.85)])
    ph.resistor(b, (-0.9, 0.85), (0.2, 0.85), label=r"\text{water}")
    ph.wire(b, [(0.2, 0.85), (0.55, 0.85), (0.55, 0.45)])
    b.rounded_rect(0.2, -0.45, 1.3, 0.45, 0.08, color="ink", width=style.CURVE, fill=tint("muted", 0.88))
    b.rounded_rect(0.38, -0.27, 1.12, 0.27, 0.05, color="ink", width=style.CTRL, fill="white")
    ph.wire(b, [(1.3, 0.0), (1.6, 0.0), (1.6, -0.75)])
    earth(b, (1.6, -0.75))
    b.text((0.75, -0.45), "coil", pos="below", size="footnotesize")
    ctr = (0.75, 0.0)
    b.segment((ctr[0] - 0.3, 0), (ctr[0] + 0.3, 0), color="muted", width=style.VECTOR, dash="dashed")
    t = math.radians(22)
    p = (ctr[0] + 0.3 * math.cos(t), 0.3 * math.sin(t))
    b.arrow((ctr[0] - 0.3 * math.cos(t), -0.3 * math.sin(t)), p, color="accent")
    b.arc(ctr, 0.2, 0, 22, color="ink", width=style.CTRL)
    b.label((ctr[0] + 0.2, 0.04), r"\varphi", pos="right", size="footnotesize")
    b.caption = "the same charge, by a current"
