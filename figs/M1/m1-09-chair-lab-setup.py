"""M1, Chapter 9, fig:chair-lab-setup. The set-up of lab:swivel-chair: (a) a person on a swivel chair from the front,
the feet off the floor, the phone on the chest and a bottle in each hand; (b) from above, the arms out and in, with
r_out = 0.75 m and r_in = 0.20 m from the axis to the centre of a bottle."""

from phb.figlib import FULL, figure, style

from _m1_09 import R_IN, R_OUT, bottle, chair_front, person_top

ALT = ("Two panels. Left: a person sits on a swivel chair, seen from the front, with the feet off the floor, a phone "
       "on the chest and the arms straight out with a bottle of water in each hand. A dashed vertical line is the "
       "axis of the chair. Right: two views from above of the person, with the arms out and with the arms in. An "
       "arrow r out goes from the axis to the centre of a bottle held out, and a short arrow r in to the centre of "
       "a bottle held at the chest.")


@figure("m1-09-chair-lab-setup", size=(FULL, 2.4), panels=2, ratios=(1, 1.25), share=False, alt=ALT)
def setup(a, b):
    chair_front(a, 0.0, arms="out")
    a.segment((-1.0, 0.0), (1.0, 0.0), color="ink", width=style.AXIS)
    a.segment((0.05, 0.92), (0.30, 0.80), color="ink", width=style.CONSTR)
    a.text((0.30, 0.80), "phone", pos="right", size="footnotesize")
    a.text((R_OUT, 1.30), "bottle", pos="above")
    a.text((0.0, 1.62), "axis", pos="above", color="mutedtext")
    a.caption = "from the front"
    for x0, arms, r, lab in ((0.0, R_OUT, R_OUT, r"r_{\mathrm{out}}"), (2.1, 0.30, R_IN, r"r_{\mathrm{in}}")):
        person_top(b, (x0, 0.0), 90, arms=arms, body=0.17)
        for s in (-1, 1):
            bottle(b, (x0 + s * r, 0.0 if arms > 0.5 else 0.20), angle=90 if arms > 0.5 else 0, length=0.24,
                   width=0.09)
        b.arrow((x0, -0.32), (x0 + r, -0.32), color="ink", width=style.CTRL, label=lab, pos="below", at=0.5)
        b.point((x0, 0.0), r=1.4)
    b.caption = "from above: arms out and in"
