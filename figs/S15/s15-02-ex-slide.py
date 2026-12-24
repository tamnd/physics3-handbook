"""S15, Chapter 2, fig:wrk-ex-slide (ex:wrk-slide). The box of 5.0 kg (SLIDE_M of _s15_02a.py) slides 2.4 m
(SLIDE_D) along a level floor to rest, drawn in metres: the box (0.6 m by 0.4 m) solid where the slide starts and
dashed where it stops, 2.4 m further right. The open arrow under the floor is its displacement of 2.4 m; the solid
arrow from the lower back corner of the box is the kinetic friction, F_f,k = 14.7 N (SLIDE_FF, 14.715 N), drawn at
0.035 m per newton, pointing the other way (the friction colour of ph.force).
"""

from _s15_02a import SLIDE_D, SLIDE_FF, SLIDE_M
from _s15_02b import open_arrow

from phb.figlib import figure, style
from phb.figlib import physics as ph

BW, BH, K = 0.6, 0.4, 0.035    # the box (m) and the scale of the force (m per N)
assert f"{SLIDE_FF:.1f}" == "14.7"

ALT = ("A box marked 5.0 kg stands on a level floor at the left, and a dashed outline of the same box stands 2.4 m "
       "further right, where it stops. A solid arrow points to the left from the lower back corner of the box, "
       "marked F f k equals 14.7 N. Under the floor an open arrow points to the right, from below the left side of "
       "the box to below the left side of the dashed box, marked 2.4 m.")


@figure("s15-02-ex-slide", size=(4.6, 1.5), alt=ALT)
def ex_slide(c):
    ph.ground(c, -0.8, SLIDE_D + BW + 0.3, 0.0)
    ph.block(c, (BW / 2, BH / 2), BW, BH, label=rf"{SLIDE_M:.1f}\,\mathrm{{kg}}")
    c.path([(SLIDE_D, 0.0), (SLIDE_D + BW, 0.0), (SLIDE_D + BW, BH), (SLIDE_D, BH)], color="muted",
           width=style.CTRL, dash="dashed", closed=True)
    tip = ph.force(c, (0.0, 0.05), (-K * SLIDE_FF, 0.0), kind="friction")
    c.label(tuple(tip), rf"F_{{f,k}} = {SLIDE_FF:.1f}\,\mathrm{{N}}", pos="above", gap=3, color="series2")
    open_arrow(c, (0.0, -0.32), (SLIDE_D, -0.32), w=0.04, head=0.16)
    c.label((SLIDE_D / 2, -0.36), rf"{SLIDE_D:.1f}\,\mathrm{{m}}", pos="below", gap=2)
