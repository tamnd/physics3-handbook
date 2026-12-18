"""M1, Chapter 8, fig:exr-measure-wheel-inertia. A wheel turns on a fixed horizontal axle with little friction. A cord is
wound on its hub of radius r = 2.0 cm and carries a mass m = 0.50 kg. Let go from rest, the mass falls h = 1.00 m in
t = 4.0 s."""

from _m1_08 import pulley

from phb.figlib import HALF, figure, style, tint

ALT = ("A large wheel on a fixed axle, seen along the axle, with a small hub of radius r at its centre. A cord wound "
       "on the hub hangs down from the right side of the hub and carries a block of mass m. A dashed outline lower "
       "down shows the block after it has fallen the height h.")


@figure("m1-08-exr-measure-wheel-inertia", size=(HALF, 2.8), alt=ALT)
def wheel(c):
    o = (0.0, 2.2)
    c.circle(o, 1.1, color="ink", width=style.VECTOR, fill=tint("muted", 0.85))
    pulley(c, o, 0.28, axle=0.07, fill=tint("muted", 0.55))
    c.segment((0, 2.2), (0.28, 2.2), color="ink", width=style.CONSTR)
    c.label((0.14, 2.2), "r", pos="above", size="footnotesize")
    c.segment((0.28, 2.2), (0.28, 0.6), color="ink", width=style.CTRL)
    c.polygon([(0.03, 0.6), (0.53, 0.6), (0.53, 0.2), (0.03, 0.2)], fill=tint("muted", 0.6), color="ink",
              width=style.VECTOR)
    c.label((0.28, 0.4), "m", pos="center")
    c.polygon([(0.03, -0.9), (0.53, -0.9), (0.53, -1.3), (0.03, -1.3)], color="muted", width=style.CTRL,
              dash="dashed")
    c.arrow((0.85, 0.2), (0.85, -1.3), color="accent", width=style.VECTOR, label="h", pos="right", at=0.5, both=True)
