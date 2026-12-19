"""M1, Chapter 4, fig:misconception-friction-opposes-motion. Static friction pushes a box forward on a truck that speeds up.

A box of 20 kg rests on the bed of a truck that speeds up to the right at 1.5 m/s^2, and the box does not slide on the
bed. The box has the same acceleration, so the net force on it is m a = 30 N forward. The weight (196.2 N) and the
normal force of the bed cancel, and the only horizontal force is static friction, 30 N forward. With mu_s = 0.40 the
box stays in place up to a = mu_s g = 3.9 m/s^2. The arrows of the free-body diagram are not drawn to scale; the
friction arrow would be too short to label.
"""

from _m1_04 import BODY, FRICTION, G, NORMAL, WEIGHT, block, body_dot, force, ground

from phb.figlib import FULL, figure, style, tint

M = 20.0
A = 1.5
MU_S = 0.40
assert round(M * A, 1) == 30.0 and round(M * G, 1) == 196.2 and round(MU_S * G, 1) == 3.9

ALT = ("Left: a side view of a truck that moves and speeds up to the right, with a box on its flat bed; arrows above "
       "the truck show its velocity and its acceleration, both to the right. Right: the free-body diagram of the box: "
       "the weight down, the normal force of the bed up, and static friction of 30 newtons pointing forward, to the "
       "right, the same way as the motion.")


@figure("m1-04-misconception-friction-opposes-motion", size=(FULL, 2.2), panels=2, ratios=(1.7, 1.0), alt=ALT)
def truck(a, b):
    # (a) the truck, moving and speeding up to the right
    ground(a, -2.6, 2.4, 0)
    r = 0.3
    bed = [(-2.2, 0.45), (0.7, 0.45), (0.7, 0.7), (-2.2, 0.7)]
    a.polygon(bed, fill=tint("series1", 0.8), color="ink", width=style.VECTOR)
    cab = [(0.75, 0.45), (1.95, 0.45), (1.95, 1.0), (1.6, 1.5), (0.75, 1.5)]
    a.polygon(cab, fill=tint("series1", 0.8), color="ink", width=style.VECTOR)
    a.polygon([(1.2, 1.0), (1.75, 1.0), (1.55, 1.35), (1.2, 1.35)], fill="white", color="ink", width=style.CTRL)
    for x in (-1.6, 1.35):
        a.circle((x, r), r, fill="ink", color="ink", width=style.VECTOR)
        a.circle((x, r), r * 0.4, fill="white", color="ink", width=style.CTRL)
    block(a, (-0.9, 1.05), 0.8, 0.7, fill=BODY, label="20\\,\\mathrm{kg}")
    a.arrow((-1.8, 2.05), (-0.6, 2.05), color="ink", width=style.VECTOR, label="\\mathbf{v}", pos="right")
    a.arrow((0.3, 2.05), (1.3, 2.05), color="muted", width=style.VECTOR, label="\\mathbf{a}", pos="right")

    # (b) the free-body diagram of the box
    o = (0, 0)
    body_dot(b, o)
    force(b, o, (0, -1.2), "\\mathbf{F}_g", color=WEIGHT, pos="below")
    force(b, o, (0, 1.2), "\\mathbf{F}_N", color=NORMAL, pos="above")
    force(b, o, (0.8, 0), "\\mathbf{F}_{f,s}", color=FRICTION, pos="right")
    b.label((0.85, -0.3), "30\\,\\mathrm{N}", pos="right", size="footnotesize", color=FRICTION)
