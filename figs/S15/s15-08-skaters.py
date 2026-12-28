"""S15, Chapter 8, fig:cmo-skaters (ex:cmo-skaters), the positive direction to the right. Skaters of 55 kg and 45 kg
stand at rest on ice, palms together, with their centre of mass at x = 0. (a) Before the push. (b) 2.0 s after it:
the first skater has moved 1.80 m to the left at 0.90 m/s and the second 2.20 m to the right at 1.1 m/s. The centre
of mass is still on the dashed line at x = 0, and the two momenta are arrows with hollow heads of the same length.
Both panels share one scale, so the dashed line is at the same place in each.
"""

from _s15_03a import open_arrow, person
from _s15_06a import mom_arrow, positive
from _s15_07d import ice
from _s15_08b import SK_M1, SK_M2, SK_P2, SK_V1, SK_V2, SK_X1, SK_X1T, SK_X2, SK_X2T

from phb.figlib import figure
from phb.figlib import physics as ph

H = 1.6                        # the height of a skater
YC = 0.55 * H                  # the drawn centre of mass, at the height of the hips
KP = 0.012                     # units for each kg m/s
YP = -0.32                     # the row of the momentum arrows
VIEW = (-3.3, 3.6, -0.75, 2.05)
assert (SK_M1, SK_M2, SK_V2) == (55.0, 45.0, 1.1) and abs(SK_V1 + 0.90) < 1e-12

ALT = ("Two panels drawn to the same scale, each with two skaters drawn as stick people on a line of ice and a "
       "dashed vertical line through the same point. (a) The skaters stand close together, palms touching; the left "
       "one is marked m 1 = 55 kg and the right one m 2 = 45 kg, and the words at rest stand above them. A centre of "
       "mass sign sits on the dashed line between them. A thin arrow, marked positive, points to the right. (b) The "
       "skaters stand far apart, the left one a little nearer to the dashed line than the right one. An open arrow "
       "v 1 prime = -0.90 m/s points left from the left skater, and an open arrow v 2 prime = 1.1 m/s points right "
       "from the right one. The centre of mass sign is still on the dashed line. Below the ice two arrows with "
       "hollow heads have the same length: p 1 prime points left and p 2 prime points right.")


def scene(c):
    c.view(*VIEW)
    ice(c, VIEW[0] + 0.1, VIEW[1] - 0.1)
    c.helper((0.0, -0.05), (0.0, H + 0.25))


def before(a):
    scene(a)
    person(a, (SK_X1, 0.0), H, arm=8, stride=0.1)
    person(a, (SK_X2, 0.0), H, arm=172, back=-70, lean=-0.0, stride=0.1)
    ph.cm_mark(a, (0.0, YC), r=0.1)
    a.label((SK_X1 - 0.1, -0.05), r"m_1 = 55\,\mathrm{kg}", pos="below left", gap=4)
    a.label((SK_X2 + 0.1, -0.05), r"m_2 = 45\,\mathrm{kg}", pos="below right", gap=4)
    a.text((0.0, H + 0.3), "at rest", pos="above")
    positive(a, (1.6, 1.1), 0.7)


def after(b):
    scene(b)
    person(b, (SK_X1T, 0.0), H, arm=-60, stride=0.1)
    person(b, (SK_X2T, 0.0), H, arm=-120, back=-70, stride=0.1)
    ph.cm_mark(b, (0.0, YC), r=0.1)
    yv = H + 0.22
    open_arrow(b, (SK_X1T + 0.05, yv), (SK_X1T - 0.55, yv))
    b.label((SK_X1T - 0.25, yv + 0.06), r"v_1' = -0.90\,\mathrm{m/s}", pos="above", gap=3)
    open_arrow(b, (SK_X2T - 0.05, yv), (SK_X2T + 0.6, yv))
    b.label((SK_X2T + 0.27, yv + 0.06), r"v_2' = 1.1\,\mathrm{m/s}", pos="above", gap=3)
    mom_arrow(b, (SK_X1T, YP), (SK_X1T - KP * SK_P2, YP))
    b.label((SK_X1T - KP * SK_P2 / 2, YP - 0.05), r"p_1'", pos="below", gap=3, color="accent")
    mom_arrow(b, (SK_X2T, YP), (SK_X2T + KP * SK_P2, YP))
    b.label((SK_X2T + KP * SK_P2 / 2, YP - 0.05), r"p_2'", pos="below", gap=3, color="accent")


@figure("s15-08-skaters", size=(5.3, 1.9), panels=2, alt=ALT)
def fig(a, b):
    a.caption = "before"
    b.caption = "after"
    before(a)
    after(b)
