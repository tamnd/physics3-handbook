"""S14, Chapter 4, fig:ffa-feather-coin. A coin and a feather released together from rest, at five equal times.

A drawing, not a measurement. (a) In air: the coin falls with almost the acceleration g, so its drops from the start go
as 0, 1, 4, 9, 16; the feather soon falls at a slow steady speed, so it drops by about the same small step in each
time. (b) In a glass tube with the air pumped out: the two fall side by side, both as 0, 1, 4, 9, 16.
"""

from _s14_04b import feather

from phb.figlib import figure, school, style

TOP, STEP = 2.2, 2.0 / 16       # the drop of the coin after k equal times is STEP k^2
XC, XF = 0.0, 0.55               # the columns of the coin and of the feather
FEATHER_STEPS = [0.0, 0.06, 0.16, 0.26, 0.36]

ALT = ("Two drawings of a coin and a feather released together from the same height, each shown at five equal times. "
       "(a) In air: the images of the coin get farther apart and reach the floor, and the feather drifts down only a "
       "little, with small equal gaps. (b) In a tall glass tube with the air pumped out: the coin and the feather "
       "are side by side at each time, and both reach the bottom together.")


def column(c, tube):
    for k in range(5):
        d = STEP * k * k
        school.coin(c, (XC, TOP - d), s=0.16, color="accent" if k == 4 else "muted")
        df = d if tube else FEATHER_STEPS[k]
        feather(c, (XF - 0.02, TOP - df - 0.12), s=0.3, angle=80 if tube else 70 + 12 * (k % 2),
                fill="accent!35" if k == 4 else "muted!25")
    c.text((-0.32 if tube else XC - 0.2, TOP), "start", pos="left", gap=2)


@figure("s14-04-feather-coin", size=(5.1, 2.6), panels=2, alt=ALT)
def feather_coin(a, b):
    a.path([(-0.5, 0.0), (1.1, 0.0)], color="ink", width=style.VECTOR)
    for x in [-0.45 + 0.14 * i for i in range(12)]:
        a.path([(x, 0.0), (x - 0.08, -0.08)], color="ink", width=style.AXIS)
    column(a, tube=False)
    a.text((XC, TOP + 0.2), "coin", pos="above", gap=0)
    a.text((XF + 0.05, TOP + 0.2), "feather", pos="above", gap=0)
    a.text((0.3, -0.12), "in air", pos="below", gap=2)

    b.rounded_rect(-0.3, -0.15, 0.95, TOP + 0.4, 0.15, color="ink", width=style.VECTOR, fill="white")
    column(b, tube=True)
    b.text((XC, TOP + 0.2), "coin", pos="above", gap=0)
    b.text((XF + 0.05, TOP + 0.2), "feather", pos="above", gap=0)
    b.text((0.33, -0.15), "tube with no air", pos="below", gap=3)
