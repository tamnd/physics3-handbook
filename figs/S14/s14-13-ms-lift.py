"""S14, Chapter 13, fig:nla-ms-lift (06-nla-milestone, ex:nla-ms-lift). Problem 3 of the milestone (LF_* and LAB_* of
_s14_13b.py). (a) A person of 60 kg on the floor of a lift that speeds up upward at 1.5 m/s^2: the weight 588.6 N
down and the push of the floor 678.6 N up, to one scale, K units for each newton, and an open arrow for the
acceleration. (b) The check against lab:wgt-phone-lift (simulated readings): the push of the floor predicted from the
speed 1.6 m/s and the time 1.8 s, 641.9 N, from 638.1 N to 646.2 N (hollow), and from the phone, 643.2 +- 0.6 N
(filled).
"""

from _s14_02a import open_arrow
from _s14_13b import LAB_DAMEAS, LAB_FHI, LAB_FLO, LAB_FMEAS, LAB_FPRED, LF_FN, LF_M, G, check_rows

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("Two panels. (a) A person drawn as a tall block, m, on the floor of a lift. From the middle a long arrow "
       "points down, m g. From the floor an arrow points up through the block, F N, longer than m g. Beside the "
       "block an open arrow points up, a. (b) An axis of the push of the floor from 630 to 655 newtons. A hollow "
       "point at 642, marked from the speed, has an error bar from 638 to 646. Below it, a filled point at 643, "
       "marked phone, has a short error bar inside the first one.")

K = 0.0011               # units of the drawing for each newton
W, H = 0.26, 0.5         # the block of the person


@figure("s14-13-ms-lift", size=(4.6, 2.2), panels=2, ratios=(0.7, 1.3), share=False, alt=ALT)
def ms_lift(a, b):
    a.caption = "on the person"
    ph.ground(a, -0.4, 0.4, 0.0)
    bx = ph.block(a, (0.0, H / 2), W, H)
    a.label((-W / 2, H), "m", pos="above left", gap=2)
    tw = ph.force(a, (-0.05, H / 2), (0.0, -K * LF_M * G), kind="weight")
    a.point((-0.05, H / 2), r=1.6)
    a.label(tuple(tw), "m g", pos="right", gap=3, color="series1")
    tn = ph.force(a, (0.05, 0.0), (0.0, K * LF_FN), kind="normal")
    a.label(tuple(tn), "F_N", pos="right", gap=3, color="series3")
    open_arrow(a, (W / 2 + 0.12, 0.15), (W / 2 + 0.12, 0.5), color="ink", w=0.018, head=0.09)
    a.label((W / 2 + 0.12, 0.5), "a", pos="above", gap=3)
    a.view(-0.45, 0.45, -0.45, 0.95)
    assert bx is not None

    b.caption = "the check"
    f = ph.Frame(b, (630.0, 655.0), (0.0, 3.0), box=(0.0, 0.0, 2.9, 1.3))
    f.axes("F_N", "", "N", "", xticks=(630, 635, 640, 645, 650, 655), yticks=[], over=(0.05, 0.0))
    du = LF_M * LAB_DAMEAS
    check_rows(b, f, [(2.0, LAB_FPRED, (LAB_FLO, LAB_FHI), "from the speed", False, "right"),
                      (1.0, LAB_FMEAS, (LAB_FMEAS - du, LAB_FMEAS + du), "phone", True, "right")])
