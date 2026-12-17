"""M1, Chapter 4, fig:ex-lift-fbd. The worked example of the lift that slows at 1.5 m/s^2 on its way up.

Left: the lift cage, the person on the scale, the velocity up and the acceleration down. Right: the free-body diagram
of the person, to scale (0.0025 units for each newton): the weight 686.7 N down and the normal force 581.7 N up; the
net force of 105 N points down, along the acceleration.
"""

from _m1_04 import G, NORMAL, WEIGHT, block, body_dot, ceiling, force

from phb.figlib import WIDE, figure, style, tint

M, A = 70.0, -1.5
FG, FN = M * G, M * (G + A)
assert abs(FG - 686.7) < 1e-9 and abs(FN - 581.7) < 1e-9
S = 0.0025

ALT = ("Left: a lift cage hanging from a cable, with a person standing on a scale inside it. An arrow beside the cage "
       "shows the velocity up and a second arrow shows the acceleration down. Right: the free-body diagram of the "
       "person: a long arrow down for the weight, 686.7 newtons, and a shorter arrow up for the normal force, 581.7 "
       "newtons.")


@figure("m1-04-ex-lift-fbd", size=(WIDE, 2.6), panels=2, alt=ALT)
def lift(a, b):
    a.polygon([(-1.0, 0), (1.0, 0), (1.0, 2.6), (-1.0, 2.6)], fill=tint("ink", 0.95), color="ink",
              width=style.VECTOR)
    a.segment((0, 2.6), (0, 3.3), color="ink", width=style.VECTOR)
    ceiling(a, -0.6, 0.6, 3.3)
    a.polygon([(-0.4, 0), (0.4, 0), (0.4, 0.12), (-0.4, 0.12)], fill=tint("ink", 0.7), color="ink",
              width=style.CTRL)
    # a simple person: a body and a head
    a.rounded_rect(-0.22, 0.12, 0.22, 1.5, 0.12, fill=tint("series3", 0.75), color="ink", width=style.CTRL)
    a.circle((0, 1.75), 0.2, fill=tint("series3", 0.75), color="ink", width=style.CTRL)
    a.arrow((1.5, 0.9), (1.5, 2.0), color="ink", width=style.VECTOR, label="\\mathbf{v}", pos="right")
    a.arrow((2.3, 1.6), (2.3, 1.0), color="ink", width=style.VECTOR, label="\\mathbf{a}", pos="right")

    o = (0, 1.2)
    body_dot(b, o)
    force(b, o, (0, -S * FG), "\\mathbf{F}_g", color=WEIGHT, pos="right")
    force(b, o, (0, S * FN), "\\mathbf{F}_N", color=NORMAL, pos="right")
    b.arrow((-0.9, 0.2), (-0.9, -0.4), color="ink", width=style.VECTOR, label="\\mathbf{a}", pos="left")
