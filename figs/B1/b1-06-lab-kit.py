"""B1, Chapter 6, fig:cok-lab-kit, Section 6 (the lab). What the lab measures, not to scale. (a) An egg cut across
its widest part after a short boil: the shell, a set rim of white and a runny core of width 2a. (b) A bar of
chocolate after a short heat with the turntable out: three soft spots, their centres a distance l apart."""

import math

from phb.figlib import figure

ALT = ("Two drawings. (a) A cut egg seen face on: a thin outer ring for the shell, a pale set rim, and a darker "
       "round runny core in the middle, with a double arrow across the core marked 2a. (b) A long flat bar of "
       "chocolate seen from above, divided into squares, with three round soft spots along it; a double arrow "
       "between the centres of two neighbouring spots is marked l.")


@figure("b1-06-lab-kit", size=(4.5, 1.8), panels=2, share=False, alt=ALT)
def lab_kit(a, b):
    circ = lambda r, n=144: [(r * math.cos(2 * math.pi * k / n), r * math.sin(2 * math.pi * k / n)) for k in range(n)]
    a.region(circ(1.0), color="light", k=0.6, edge="ink", width=1.2)
    a.region(circ(0.92), color="white", k=0.0, edge="ink", width=0.5)
    a.region(circ(0.62), color="accent", k=0.55, edge="ink", width=0.6)
    a.arrow((-0.62, 0), (0.62, 0), color="ink", width=0.7)
    a.arrow((0.62, 0), (-0.62, 0), color="ink", width=0.7)
    a.label((0, 0), "2a", pos="above")
    a.text((0, -0.77), "set white", size="footnotesize")
    a.text((0, -0.35), "runny", size="footnotesize")
    a.caption = "an egg"
    L, W = 4.0, 1.2
    b.region([(0, 0), (L, 0), (L, W), (0, W)], color="light", k=0.5, edge="ink", width=0.8)
    for k in range(1, 8):
        b.segment((k * L / 8, 0), (k * L / 8, W), color="muted", width=0.4)
    b.segment((0, W / 2), (L, W / 2), color="muted", width=0.4)
    spots = [0.75, 2.0, 3.25]
    for x in spots:
        b.region([(x + 0.32 * math.cos(2 * math.pi * k / 60), W / 2 + 0.28 * math.sin(2 * math.pi * k / 60))
                  for k in range(60)], color="accent", k=0.45)
        b.point((x, W / 2), r=1.2)
    b.arrow((spots[0], W + 0.2), (spots[1], W + 0.2), color="ink", width=0.7)
    b.arrow((spots[1], W + 0.2), (spots[0], W + 0.2), color="ink", width=0.7)
    b.segment((spots[0], W / 2), (spots[0], W + 0.28), color="muted", width=0.4, dash="dashed")
    b.segment((spots[1], W / 2), (spots[1], W + 0.28), color="muted", width=0.4, dash="dashed")
    b.label(((spots[0] + spots[1]) / 2, W + 0.2), r"\ell", pos="above")
    b.caption = "a bar of chocolate"
