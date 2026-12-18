"""M1, Chapter 4, fig:mass-on-spring. A block on a spring, its free-body diagram, and its motion x = A cos(omega t).

Left: a block on a level table with no friction, fixed to a wall by a spring. The dashed line is the relaxed position
x = 0, and the block is at the stretch x > 0. The free-body diagram on the block: the weight, the normal force and the
spring force -kx toward the wall. Right: x(t) = A cos(omega t) for m = 0.50 kg, k = 20 N/m and A = 5 cm, released from
rest: omega = sqrt(k/m) = 6.32 1/s and T = 2 pi/omega = 0.99 s.
"""

import math

from _m1_04 import BODY, NORMAL, TENSION, WEIGHT, Frame, block, force, ground, spring, wall

from phb.figlib import FULL, figure, style

M, K, A = 0.50, 20.0, 5.0
W = math.sqrt(K / M)
T = 2 * math.pi / W
assert abs(W - 6.32) < 0.005 and abs(T - 0.99) < 0.005

ALT = ("Left: a block on a level table, fixed to a wall on the left by a spring. A dashed line marks the relaxed "
       "position, and the block is pulled out to the right of it by x. On the block: the weight down, the normal force "
       "up, and the spring force to the left, toward the wall. Right: a graph of the position in centimetres against "
       "time from 0 to 2 seconds: a cosine that starts at 5 centimetres, swings between plus and minus 5, and repeats "
       "every 0.99 seconds.")


@figure("m1-04-mass-on-spring", size=(FULL, 2.2), panels=2, ratios=(1.0, 1.2), share=False, alt=ALT)
def mass_on_spring(a, b):
    wall(a, 0, 0, 1.6)
    ground(a, 0, 5.2, 0)
    x0, x = 2.6, 0.8
    spring(a, (0, 0.5), (x0 + x, 0.5), coils=7, width=0.35)
    centre = (x0 + x + 0.5, 0.5)
    block(a, centre, 1.0, 1.0, fill=BODY)
    a.segment((x0, 0), (x0, 2.3), color="muted", width=style.CTRL, dash="dashed")
    a.label((x0, 2.3), "x = 0", pos="above", size="footnotesize")
    a.arrow((x0, 1.95), (x0 + x, 1.95), color="ink", width=style.CTRL, label="x", pos="above right", at=0.5)
    force(a, centre, (0, 1.2), "\\mathbf{F}_N", color=NORMAL, pos="right")
    force(a, centre, (0, -1.2), "\\mathbf{F}_g", color=WEIGHT, pos="right")
    force(a, (x0 + x, 0.85), (-1.3, 0), "-kx", color=TENSION, pos="above")

    f = Frame(b, (0, 2.0), (-7, 6), (0, 0, 6.0, 3.6))
    f.axes(xlabel="t\\,(\\mathrm{s})", ylabel="x\\,(\\mathrm{cm})", xticks=[0, 0.5, 1.0, 1.5, 2.0],
           xticklabels=["0", "0.5", "1", "1.5", "2"], yticks=[-5, 0, 5], xat=0)
    b.curve(f.fn(lambda t: A * math.cos(W * t), 0, 2.0, 300), color="series1")
    for y in (-A, A):
        b.segment(f(0, y), f(2.0, y), color="muted", width=style.CTRL, dash="dashed")
    b.arrow(f(T / 2, -5.7), f(1.5 * T, -5.7), color="ink", width=style.CTRL, both=True)
    b.label(f(T, -5.7), "T = 0.99\\,\\mathrm{s}", pos="below", size="footnotesize")
