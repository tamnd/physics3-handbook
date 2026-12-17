"""M1, Chapter 5, fig:skater-throws-ball. A person on a skateboard throws a ball: the positions 1 s after the
throw for three masses of the ball. The centre of mass does not move. Moving figure: skater-throws-ball."""

from phb.figlib import FULL, figure

from _m1_05 import ball, cm_mark, ground, person, skateboard

ALT = ("Three rows, one for each mass of the ball: 2 kg, 10 kg and 30 kg, thrown at 3 m/s by a person of 60 kg. "
       "One second after the throw the ball is 3 m to the right of where it left the hand, and the person has "
       "rolled left by 0.1 m, 0.5 m and 1.5 m. A dashed vertical line marks the centre of mass, which stays at "
       "its place before the throw.")

M, V, X0 = 60.0, 3.0, 0.4   # the person (kg), the speed of the ball (m/s), the ball in the hand (m) at the throw


@figure("m1-05-skater-throws-ball", size=(FULL, 3.4), alt=ALT)
def skater(c):
    for row, mb in enumerate((2.0, 10.0, 30.0)):
        y = 2.2 * (2 - row)
        xp = -mb * V / M * 1.0
        xb = X0 + V * 1.0
        xcm0 = mb * X0 / (M + mb)
        xcm1 = (M * xp + mb * xb) / (M + mb)
        assert abs(xcm0 - xcm1) < 1e-12
        s = 1.6  # units of the drawing for 1 m
        ground(c, -5.6, 6.2, y)
        top = skateboard(c, s * xp, y, w=0.8)
        person(c, s * xp, top, h=1.4, arm=-20)
        r = 0.12 + 0.12 * (mb / 30) ** (1 / 3)
        ball(c, (s * xb, y + 0.9), r)
        c.segment((s * xcm0, y - 0.1), (s * xcm0, y + 1.8), color="muted", dash="dashed")
        cm_mark(c, (s * xcm0, y + 0.9), r=0.09)
        c.label((-5.5, y + 1.0), f"m = {mb:.0f}\\,\\mathrm{{kg}}", pos="right")
        c.arrow((s * xp - 0.1, y + 1.95), (s * xp - 0.1 - 1.2 * mb / 30 - 0.05, y + 1.95), color="ink")
        c.arrow((s * xb - 0.6, y + 1.35), (s * xb + 0.4, y + 1.35), color="accent")
