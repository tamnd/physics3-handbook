"""S15, Chapter 7, fig:mom-skater (ex:mom-skater), the positive direction to the right. A skater of 50 kg at rest on
ice throws a ball of 2.0 kg forward at 10 m/s and recoils at 0.40 m/s. (a) Before the throw: the skater holds the
ball, both at rest. (b) After the throw: open arrows of velocity (not to scale: the ball is 25 times faster), and the
two momenta, -20 and +20 kg m/s, as arrows with hollow heads of the same length below the ice.
"""

from _s15_03a import open_arrow
from _s15_06a import mom_arrow, positive
from _s15_07d import BL_M, BL_P, BL_V, SK_M, SK_P, SK_V, ice, pool_ball

from phb.figlib import figure
from phb.figlib import physics as ph

H = 1.25                       # the height of the skater
KP = 0.03                      # units for each kg m/s
YP = -0.32                     # the row of the momentum arrows
assert (SK_M, BL_M, BL_V) == (50.0, 2.0, 10.0) and abs(SK_V + 0.40) < 1e-12 and abs(SK_P + BL_P) < 1e-12

ALT = ("Two panels, each with a skater drawn as a stick person on a line of ice. (a) The skater, marked m 1 = 50 kg, "
       "holds a ball, marked m 2 = 2.0 kg, in front of her; the words at rest stand above her. A thin arrow, marked "
       "positive, points to the right. (b) The ball flies to the right with a long open arrow v 2 prime = 10 m/s, and "
       "the skater leans back with a short open arrow to the left, v 1 prime = -0.40 m/s. Below the ice two arrows "
       "with hollow heads have the same length: p 1 prime points to the left from the skater, and p 2 prime points "
       "to the right from the ball.")


def before(a):
    ice(a, -0.2, 2.3)
    hand = ph.person(a, (0.7, 0.0), h=H, arm=-10)
    pool_ball(a, (hand[0] + 0.09, hand[1]), r=0.09)
    a.label((hand[0] + 0.09, hand[1] + 0.09), r"m_2 = 2.0\,\mathrm{kg}", pos="above right", gap=2)
    a.label((0.7, -0.05), r"m_1 = 50\,\mathrm{kg}", pos="below", gap=4)
    a.text((0.7, H + 0.12), "at rest", pos="above")
    positive(a, (1.45, YP - 0.05), 0.55)


def after(b):
    ice(b, -0.2, 2.3)
    xs = 0.45
    hand = ph.person(b, (xs, 0.0), h=H, arm=25, lean=-0.06)
    xb, yb = 1.55, 1.0
    pool_ball(b, (xb, yb), r=0.09)
    open_arrow(b, (xb + 0.13, yb), (xb + 0.13 + 0.55, yb))
    b.label((xb + 0.4, yb + 0.08), r"v_2' = 10\,\mathrm{m/s}", pos="above", gap=3)
    yv = H + 0.25
    open_arrow(b, (xs + 0.05, yv), (xs - 0.17, yv))
    b.label((xs - 0.06, yv + 0.08), r"v_1' = -0.40\,\mathrm{m/s}", pos="above", gap=3)
    mom_arrow(b, (xs, YP), (xs + KP * SK_P, YP))
    b.label((xs + KP * SK_P / 2, YP - 0.05), r"p_1'", pos="below", gap=3, color="accent")
    mom_arrow(b, (xb, YP), (xb + KP * BL_P, YP))
    b.label((xb + KP * BL_P / 2, YP - 0.05), r"p_2'", pos="below", gap=3, color="accent")


@figure("s15-07-skater", size=(5.2, 2.1), panels=2, alt=ALT)
def fig(a, b):
    a.caption = "before"
    b.caption = "after"
    before(a)
    after(b)
