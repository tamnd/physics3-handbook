"""S14, Chapter 9, fig:wgt-lift-stages (ex:wgt-lift-60; the still version of the moving figure wgt-lift). A person of
60 kg on a bathroom scale in a lift that goes up, in three stages: (a) speeding up at 1.2 m/s^2, (b) a steady speed,
(c) slowing at 1.2 m/s^2. Top: the lift with its velocity (open arrow, up in all three; longest in (b)) and its
acceleration (thin arrow: up, none, down). Bottom: the forces on the person drawn on a small box, to one scale
(K units of the drawing for each newton): the weight 588.6 N (series1) and the normal force of the scale 660.6,
588.6 and 516.6 N (series3).
"""

from _s14_02a import open_arrow
from _s14_03a import acc_arrow
from _s14_09b import FN_DOWN, FN_STEADY, FN_UP, bath_scale, box_forces, lift

from phb.figlib import figure
from phb.figlib import physics as ph

K = 0.62 / FN_STEADY
assert f"{FN_UP:.1f} {FN_STEADY:.1f} {FN_DOWN:.1f}" == "660.6 588.6 516.6"

ALT = ("Three panels, each with a lift seen from the side above and a small box with two arrows below. In each lift "
       "a stick person stands on a bathroom scale. Beside each lift an open arrow points up, marked v; it is longest "
       "in the middle panel. (a) Speeding up: a thin arrow marked a points up. The arrow up from the box, F N, is "
       "longer than the arrow down, F g. (b) Steady speed: the words a equals 0, and the two arrows have the same "
       "length. (c) Slowing: the thin arrow a points down, and the arrow up is shorter than the arrow down. The "
       "arrow down is the same in all three panels.")

STAGES = [("speeding up", 0.42, 1, FN_UP), ("steady speed", 0.62, 0, FN_STEADY), ("slowing", 0.42, -1, FN_DOWN)]


@figure("s14-09-lift-stages", size=(5.3, 3.4), panels=3, share=True, alt=ALT)
def lift_stages(a, b, c):
    for p, (title, lv, sa, fn) in zip((a, b, c), STAGES):
        p.view(-0.15, 1.65, -1.62, 1.75)
        p.caption = title
        floor = lift(p, 0.0, 0.3, w=0.9, h=1.05, cable=0.28)
        top = bath_scale(p, floor, w=0.36)
        ph.person(p, top, h=0.68, arm=-75)
        x = 1.2                                         # the velocity and the acceleration, beside the lift
        open_arrow(p, (x, 0.45), (x, 0.45 + lv), color="ink", w=0.035, head=0.13)
        p.label((x, 0.45 + lv), r"\mathbf{v}", pos="above", gap=2)
        if sa > 0:
            acc_arrow(p, (x + 0.25, 0.6), (x + 0.25, 0.95), label=r"\mathbf{a}", pos="above")
        elif sa < 0:
            acc_arrow(p, (x + 0.25, 0.95), (x + 0.25, 0.6), label=r"\mathbf{a}", pos="below")
        else:
            p.label((x + 0.08, 1.25), r"\mathbf{a} = 0", pos="right", gap=0)
        y = -0.72                                       # the forces on the person
        box_forces(p, (0.45, y), fn, FN_STEADY, K, names=(None, None))
        p.label((0.45, y + 0.05 + K * fn), r"F_N", pos="right", color="series3", gap=4)
        p.label((0.45, y - 0.05 - K * FN_STEADY), r"F_g", pos="right", color="series1", gap=4)
