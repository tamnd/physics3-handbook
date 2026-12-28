"""S15, Chapter 9, fig:trq-plank (ex:trq-plank). (a) A uniform plank 4.0 m long rests on two supports at its ends,
and a painter stands 1.0 m from the left end (_s15_09b.PL_L, PL_X). (b) The free-body diagram of the plank: the pushes
F_L and F_R of the supports up at the two ends, the weight Mg of the plank down at its middle, and the push mg of the
painter down where he stands. The axis mark sits at the left support. The arrows are not to scale.
"""

from _s15_09b import PL_L, PL_X, axis_mark, bar, wedge

from phb.figlib import figure
from phb.figlib import physics as ph
from phb.figlib import style

YB = 0.5           # the top of the plank in (a)
T = 0.08           # its thickness
X2 = PL_L + 1.2    # the left end of the plank in (b)
YF = 0.75          # the top of the plank in (b)
FA = 0.6           # the length of a force arrow

ALT = ("Two panels. Panel (a): a long plank rests on two triangle supports at its ends, on the ground. A stick person "
       "stands on the plank near its left end. Below the ground, the distance from the left end to the person is "
       "marked 1.0 m, and the length of the plank 4.0 m. Panel (b): the plank alone as a bar. Arrows marked F sub L "
       "and F sub R push up on its two ends from below. An arrow marked M g points down from the middle of the bar, "
       "and an arrow marked m g pushes down on its top a quarter of the way from the left end. A small circle with a "
       "dot marks the left end.")


@figure("s15-09-plank", size=(4.7, 2.0), alt=ALT)
def plank(c):
    # (a) the scene
    ph.ground(c, -0.3, PL_L + 0.3, 0.0)
    for x in (0.0, PL_L):
        wedge(c, (x, YB - T), w=0.36, h=YB - T)
    bar(c, -0.1, PL_L + 0.1, YB, t=T)
    ph.person(c, (PL_X, YB), h=1.5, arm=-70)
    for x in (0.0, PL_X, PL_L):
        c.segment((x, 0.0 if x != PL_X else YB - T - 0.02), (x, -0.84), dash="dashed", color="muted",
                  width=style.CONSTR)
    ph.dimension(c, (0.0, -0.32), (PL_X, -0.32), r"1.0\,\mathrm{m}", offset=-0.001, ext=False)
    ph.dimension(c, (0.0, -0.78), (PL_L, -0.78), r"4.0\,\mathrm{m}", offset=-0.001, ext=False)
    c.text((-0.3, 1.95), "(a)", pos="right")
    # (b) the free-body diagram of the plank
    bar(c, X2, X2 + PL_L, YF, t=T)
    ph.force(c, (X2, YF - T - FA), (0.0, FA), r"F_\text{L}", kind="normal", at=0.0, pos="below")
    ph.force(c, (X2 + PL_L, YF - T - FA), (0.0, FA), r"F_\text{R}", kind="normal", at=0.0, pos="below")
    ph.force(c, (X2 + PL_L / 2, YF - T / 2), (0.0, -FA - 0.2), "Mg", kind="weight", pos="below")
    ph.force(c, (X2 + PL_X, YF + FA + 0.35), (0.0, -FA - 0.35), "mg", kind="push", at=0.0, pos="above")
    axis_mark(c, (X2, YF - T / 2), r=0.05)
    c.text((X2 - 0.3, 1.95), "(b)", pos="right")
