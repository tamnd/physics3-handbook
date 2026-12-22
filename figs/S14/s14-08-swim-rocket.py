"""S14, Chapter 8, fig:trd-swim-rocket (sec:trd-walking). Two interaction pairs, each drawn with arrows of equal
length on two different bodies, in the accent, with the pair mark of the chapter (pair_marks of _s14_08a). (a) A
swimmer seen from the side, face down in the water, swimming to the right; one hand under the water pushes the
water backward, and the water pushes the hand forward. The water that the hand pushes is marked by a dashed circle.
(b) A rocket that points to the right pushes its gas backward (the arrow starts at the nozzle, in the gas), and the
gas pushes the rocket forward (the arrow starts inside the engine, on the rocket). Not to scale; no values.
"""

import numpy as np

from _s14_08a import pair_marks
from _s14_08b import gas_cloud, rocket

from phb.figlib import figure, style
from phb.figlib import physics as ph

ALT = ("Two panels. (a) A swimmer lies face down in water, seen from the side, and swims to the right. One arm "
       "reaches down under the water. From the hand an arrow points to the right, marked push of the water on the "
       "hand. Just behind the hand a dashed circle marks some water, and from it an arrow of the same length points "
       "to the left, marked push of the hand on the water. (b) A rocket points to the right, with puffs of gas "
       "behind its nozzle. An arrow inside the rocket points to the right, marked push of the gas on the rocket, and "
       "an arrow of the same length in the gas points to the left, marked push of the rocket on the gas. Each arrow "
       "has one small stroke across it.")

L = 0.6                            # the length of each arrow of a pair


def swimmer(c, head, s=1.0):
    """A swimmer face down at the surface, head at the right; one arm reaches down under the water, the other
    reaches forward in the air. Gives back the hand under the water."""
    x, y = head
    c.circle((x, y), 0.09 * s, color="ink", width=style.VECTOR, fill="white")
    sh = np.array([x - 0.14 * s, y - 0.03 * s])
    hip = np.array([x - 0.62 * s, y - 0.04 * s])
    c.path([tuple(sh), tuple(hip)], color="ink", width=style.CURVE)
    for dy in (0.03, -0.07):
        c.path([tuple(hip), (x - 1.0 * s, y + dy * s), (x - 1.15 * s, y + (dy + 0.01) * s)], color="ink",
               width=style.CURVE)
    c.path([tuple(sh), (x + 0.28 * s, y + 0.14 * s)], color="ink", width=style.CURVE)
    elbow = sh + (0.04 * s, -0.24 * s)
    hand = elbow + (-0.12 * s, -0.22 * s)
    c.path([tuple(sh), tuple(elbow), tuple(hand)], color="ink", width=style.CURVE)
    return hand


@figure("s14-08-swim-rocket", size=(5.3, 2.2), panels=2, share=True, alt=ALT)
def swim_rocket(a, b):
    a.region([(-1.32, 0.04), (1.22, 0.04), (1.22, -1.05), (-1.32, -1.05)], color="muted", k=0.9)
    a.path([(-1.32, 0.04), (1.22, 0.04)], color="muted", width=style.CTRL)
    hand = swimmer(a, (0.2, 0.08), s=0.95)
    ph.force(a, hand, (L, 0))
    pair_marks(a, hand, (L, 0))
    a.text(tuple(hand + (L / 2, 0)), "push of the water on the hand", pos="below", gap=4)
    w = hand + (-0.12, -0.32)
    a.circle(tuple(w), 0.07, color="ink", width=style.CTRL, dash="dashed")
    ph.force(a, w, (-L, 0))
    pair_marks(a, w, (-L, 0))
    a.text(tuple(w + (-L / 2, 0)), "push of the hand on the water", pos="below", gap=4)

    rocket(b, (0.0, 0.0), L=1.3, r=0.13)
    gas_cloud(b, (-0.06, 0.0), L=0.8)
    ph.force(b, (0.1, 0.0), (L, 0))
    pair_marks(b, (0.1, 0.0), (L, 0))
    b.text((0.1 + L / 2, 0.0), "push of the gas on the rocket", pos="above", gap=20)
    ph.force(b, (-0.06, 0.0), (-L, 0))
    pair_marks(b, (-0.06, 0.0), (-L, 0))
    b.text((-0.06 - L / 2, -0.12), "push of the rocket on the gas", pos="below", gap=16)
