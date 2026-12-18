"""M1, Chapter 4, fig:exr-spring-in-lift. A mass of 2.0 kg hangs from a spring with k = 250 N/m from the ceiling of a
lift. The figure gives no acceleration: the exercise asks for it.
"""

from _m1_04 import BODY, TENSION, block, ceiling, spring

from phb.figlib import HALF, figure, style, tint

ALT = ("A lift cage hangs from a cable. Inside, a coil spring marked k equals 250 newtons per metre hangs from the "
       "ceiling of the cage, and a block of 2.0 kilograms hangs from the spring.")


@figure("m1-04-exr-spring-in-lift", size=(HALF, 2.6), alt=ALT)
def spring_lift(c):
    c.polygon([(-1.5, 0), (1.5, 0), (1.5, 2.8), (-1.5, 2.8)], fill=tint("ink", 0.95), color="ink",
              width=style.VECTOR)
    c.segment((0, 2.8), (0, 3.5), color="ink", width=style.VECTOR)
    ceiling(c, -0.6, 0.6, 3.5)
    spring(c, (0, 2.8), (0, 1.3), coils=6, width=0.26, color=TENSION)
    c.label((0.18, 2.05), "k = 250\\,\\mathrm{N/m}", pos="right", size="footnotesize")
    block(c, (0, 1.0), 0.7, 0.6, fill=BODY)
    c.label((0, 1.0), "2.0\\,\\mathrm{kg}", pos="center", size="footnotesize")
