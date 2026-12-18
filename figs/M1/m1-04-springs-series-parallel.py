"""M1, Chapter 4, fig:springs-series-parallel. Two springs that share a load, in series and in parallel.

Left: the spring k_1 hangs from a hook, the spring k_2 hangs from it, and the load pulls the lower end with F. Both
springs carry F, their stretches add, and 1/k = 1/k_1 + 1/k_2. Right: the springs k_1 and k_2 hang side by side and hold
a bar that stays level. The dashed line is the relaxed length; both springs stretch by x, their forces add, and
k = k_1 + k_2. The drawings show the arrangement, not the sizes of the stretches.
"""

from _m1_04 import BODY, PUSH, block, ceiling, force, spring

from phb.figlib import WIDE, figure, style

ALT = ("Left: two springs in series. The first hangs from a ceiling, the second hangs from the lower end of the first, "
       "and a load hangs from the second. An arrow F points down from the load. Below: one over k equals one over k1 "
       "plus one over k2. Right: two springs in parallel hang side by side from the ceiling and hold a level bar with a "
       "load. A dashed line marks the relaxed length, and a brace marks the same stretch x of both springs. Below: k "
       "equals k1 plus k2.")


@figure("m1-04-springs-series-parallel", size=(WIDE, 2.9), panels=2, alt=ALT)
def springs(a, b):
    # (a) in series
    ceiling(a, -1.0, 1.0, 0)
    spring(a, (0, 0), (0, -2.0), coils=6, width=0.45)
    a.point((0, -2.0), r=1.8)
    spring(a, (0, -2.0), (0, -4.0), coils=6, width=0.45)
    a.label((-0.3, -1.0), "k_1", pos="left")
    a.label((-0.3, -3.0), "k_2", pos="left")
    block(a, (0, -4.4), 0.9, 0.8, fill=BODY)
    force(a, (0, -4.8), (0, -0.9), "F", color=PUSH, pos="right")
    a.label((0, -6.4), "1/k = 1/k_1 + 1/k_2", pos="center")

    # (b) in parallel
    ceiling(b, -1.4, 1.4, 0)
    spring(b, (-0.7, 0), (-0.7, -3.0), coils=7, width=0.45)
    spring(b, (0.7, 0), (0.7, -3.0), coils=7, width=0.45)
    b.label((-1.0, -1.5), "k_1", pos="left")
    b.label((1.0, -1.5), "k_2", pos="right")
    b.polygon([(-1.1, -3.0), (1.1, -3.0), (1.1, -3.2), (-1.1, -3.2)], fill="ink", color="ink", width=style.CTRL)
    b.segment((-1.4, -2.3), (1.4, -2.3), color="muted", width=style.CTRL, dash="dashed")
    b.brace((1.6, -2.3), (1.6, -3.0), "x")
    b.segment((0, -3.2), (0, -3.6), color="ink", width=style.VECTOR)
    block(b, (0, -4.0), 0.9, 0.8, fill=BODY)
    force(b, (0, -4.4), (0, -0.9), "F", color=PUSH, pos="right")
    b.label((0, -6.4), "k = k_1 + k_2", pos="center")
