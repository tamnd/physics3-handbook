"""S14, Chapter 9, fig:wgt-free-fall (a thought experiment). The person of 60 kg of ex:wgt-lift-60 on a scale in the
lift. (a) The lift at rest: the weight 588.6 N down and the normal force of the scale 588.6 N up, to one scale.
(b) The cable has broken: the lift, the scale and the person fall with the acceleration g down; the feet float a little
above the scale, which reads zero; the only force on the person is the weight, the same arrow as in (a).
"""

from _s14_03a import acc_arrow
from _s14_09b import FN_STEADY, bath_scale, box_forces, lift

from phb.figlib import figure, style
from phb.figlib import physics as ph

K = 0.75 / FN_STEADY

ALT = ("Two panels. (a) A lift hangs from its cable, with a stick person on a bathroom scale inside. Beside it, a "
       "small box with an arrow up marked F N and an arrow down of the same length marked F g. (b) The cable is "
       "broken above the lift. Beside the lift a thin arrow points down, marked a equals g. Inside, the person "
       "floats a little above the scale. Beside it, the same box with the arrow down marked F g, and the words "
       "F N equals 0 above the box.")


@figure("s14-09-free-fall", size=(5.0, 2.9), panels=2, share=True, alt=ALT)
def free_fall(a, b):
    for p in (a, b):
        p.view(-0.15, 2.05, -0.05, 2.0)
    # (a) at rest
    a.caption = "at rest"
    floor = lift(a, 0.0, 0.15, w=0.9, h=1.05, cable=0.55)
    top = bath_scale(a, floor, w=0.36)
    ph.person(a, top, h=0.68, arm=-75)
    box_forces(a, (1.5, 0.85), FN_STEADY, FN_STEADY, K, names=(None, None))
    a.label((1.5, 0.9 + K * FN_STEADY), r"F_N", pos="right", color="series3", gap=4)
    a.label((1.5, 0.8 - K * FN_STEADY), r"F_g", pos="right", color="series1", gap=4)
    # (b) the cable has broken
    b.caption = "cable broken"
    floor = lift(b, 0.0, 0.15, w=0.9, h=1.05, cable=0.0)
    x = 0.45
    b.path([(x, 1.2), (x, 1.36)], color="ink", width=style.CURVE)           # the end of the broken cable
    b.path([(x - 0.04, 1.36), (x, 1.4), (x + 0.04, 1.36)], color="ink", width=style.CTRL)
    b.path([(x - 0.02, 1.72), (x, 1.62), (x + 0.02, 1.72)], color="ink", width=style.CTRL)
    b.path([(x, 1.72), (x, 1.95)], color="ink", width=style.CURVE)
    top = bath_scale(b, floor, w=0.36)
    ph.person(b, (top[0], top[1] + 0.07), h=0.68, arm=-40)
    acc_arrow(b, (1.05, 1.0), (1.05, 0.55), label=r"\mathbf{a} = \mathbf{g}", pos="below")
    box_forces(b, (1.6, 0.85), 0.0, FN_STEADY, K, names=(None, None))
    b.label((1.6, 0.92), r"F_N = 0", pos="above", gap=2)
    b.label((1.6, 0.8 - K * FN_STEADY), r"F_g", pos="right", color="series1", gap=4)
