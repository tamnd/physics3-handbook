"""R1, Chapter 4, fig:lrt-two-boosts and ex:lrt-two-halves. Two boosts of 0.5c in a row make one of 0.8c.

Three axes: S at the bottom, S' above it moving at 0.5c along S, and S'' at the top moving at 0.5c along S'. The two
short vertical arrows give the speed of each frame along the one below it, and the long arrow the speed of S'' along
S from eq:lrt-two-boosts (compose of _r1_04). Above, the Galilean sum 1.0c. Not to scale.
"""

from _r1_04 import axis, compose

from phb.figlib import FULL, figure, style

B12 = compose(0.5, 0.5)
assert abs(B12 - 0.8) < 1e-12
YS = (0.0, 0.75, 1.5)

ALT = ("Three horizontal axes, one above the other: x for the frame S at the bottom, x prime for S prime in the "
       "middle and x double prime for S double prime at the top. Short arrows on the upper two axes show that they "
       "move to the right. On the right, a short arrow from S up to S prime is labelled 0.5 c, and another from S "
       "prime up to S double prime is labelled 0.5 c. A long arrow from S up to S double prime is labelled 0.8 c. "
       "Above, the Galilean rule gives 0.5 c plus 0.5 c equals 1.0 c.")


@figure("r1-04-two-boosts", size=(FULL, 2.1), alt=ALT)
def two_boosts(c):
    c.view(-0.8, 5.6, -0.3, 2.25)
    for y, x, name in zip(YS, ("x", "x'", "x''"), ("S", "S'", "S''")):
        axis(c, 0.0, 3.0, y, x, color="ink" if y == 0 else "accent")
        c.label((0.0, y), name, pos="left", color="ink" if y == 0 else "accent", gap=6)
    for y in YS[1:]:
        c.arrow((1.2, y + 0.16), (1.8, y + 0.16), color="accent", width=style.VECTOR)
    c.arrow((3.9, YS[0]), (3.9, YS[1]), color="ink", width=style.VECTOR, label=r"0.5c", pos="right")
    c.arrow((3.9, YS[1]), (3.9, YS[2]), color="ink", width=style.VECTOR, label=r"0.5c", pos="right")
    c.arrow((4.9, YS[0]), (4.9, YS[2]), color="accent", width=style.VECTOR, label=r"0.8c", pos="right")
    c.text((1.45, 2.0), "Galilean rule:", pos="left")
    c.label((1.55, 2.0), r"0.5c + 0.5c = 1.0c", pos="right", color="muted")
