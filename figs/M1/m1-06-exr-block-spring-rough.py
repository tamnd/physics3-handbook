"""M1, Chapter 6, exr:block-spring-rough. A block of 0.50 kg on a rough floor (mu_k = 0.30) is fixed to a spring of
k = 80 N/m and held with the spring compressed by 0.20 m. The x axis has its origin where the spring has its natural
length."""

from _m1_06 import box, ground, spring, wall

from phb.figlib import HALF, figure, style

ALT = ("A wall on the left, a compressed spring and a block on a hatched rough floor. Below, an x axis with 0 at the "
       "place where the spring has its natural length, and the block held at x equal to minus 0.20 metres.")


@figure("m1-06-exr-block-spring-rough", size=(HALF, 1.5), alt=ALT)
def block(c):
    wall(c, 0.0, 0.0, 1.0)
    ground(c, 0.0, 3.6, 0.0)
    xb = 1.2
    spring(c, (0.0, 0.3), (xb, 0.3), coils=8, width=0.22)
    box(c, xb + 0.3, 0.0, 0.6, 0.6, label=r"m")
    y = -0.5
    c.arrow((0.6, y), (3.5, y), color="ink", width=style.AXIS, label="x", pos="right")
    x0 = 2.3
    c.tick((x0, y), (0, 1))
    c.label((x0, y), "0", pos="below", size="footnotesize")
    c.tick((xb, y), (0, 1))
    c.label((xb, y), r"-0.20\ \mathrm{m}", pos="below", size="footnotesize")
    c.helper((xb, 0.0), (xb, y))
    c.helper((x0, 0.0), (x0, y))
