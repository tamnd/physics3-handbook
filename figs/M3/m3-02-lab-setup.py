"""M3, Chapter 2, fig:lag-lab-setup. The set-up of the lab of @sec:lag-double-pendulum-lab, not to scale. (a) As the
phone sees it: a broom handle taped across the backs of two chairs, a bolt through the handle with the upper ruler
on a bearing, a second bolt with the lower ruler, and dots of tape on the top bolt O, the joint B and the lower end
E. (b) From above: the handle on the chairs, the plane of the swing just in front of it, and the phone about 1.5 m
in front, square to that plane, with its field of view dotted."""

import math

import numpy as np

import _m3_02 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TH1, TH2 = math.radians(14), math.radians(30)
ALT = ("Two panels. (a) Two chairs seen from the front, side by side, with a broom handle across the tops of their "
       "backs, taped down. From a bolt in the middle of the handle hangs a ruler, and from a bolt near its lower "
       "end hangs a second ruler. Small round dots mark the top bolt O, the joint B and the lower end E. (b) The "
       "same seen from above: the handle across the two chair backs, the line of the swing just in front of it, "
       "and a phone about 1.5 metres in front, with two dotted lines that show what it sees.")


def chair(c, x, w=0.42):
    """A chair seen from the front: the back with its top rail, the seat and four legs."""
    c.polygon([(x - w / 2, 0.45), (x + w / 2, 0.45), (x + w / 2, 0.5), (x - w / 2, 0.5)], fill=k.BODY,
              color="ink", width=style.CTRL)
    for s in (-1, 1):
        c.segment((x + s * w / 2, 0.0), (x + s * w / 2, 1.0), color="ink", width=ph.PART)
    c.segment((x - w / 2, 1.0), (x + w / 2, 1.0), color="ink", width=ph.PART)
    c.segment((x - w / 2, 0.85), (x + w / 2, 0.85), color="ink", width=style.CTRL)


@figure("m3-02-lab-setup", size=(FULL, 2.6), panels=2, alt=ALT)
def lab_setup(a, b):
    a.view(-1.0, 1.0, -0.05, 1.36)
    ph.ground(a, -1.0, 1.0, 0.0)
    for x in (-0.6, 0.6):
        chair(a, x)
    a.polygon([(-0.85, 1.0), (0.85, 1.0), (0.85, 1.045), (-0.85, 1.045)], fill=k.BODY, color="ink",
              width=style.CTRL)
    for x in (-0.6, 0.6):
        a.polygon([(x - 0.05, 0.99), (x + 0.05, 0.99), (x + 0.05, 1.055), (x - 0.05, 1.055)], color="ink",
                  width=style.CONSTR, fill="white")
    a.text((0.6, 1.05), "broom handle", pos="above", gap=3)   # clear of the label O
    a.text((-0.6, 1.05), "tape", pos="above", gap=3)
    o = np.array([0.0, 1.02])
    o, bb, e = k.rulers(a, TH1, TH2, length=0.42, top=o, wide=0.035)
    for p, name, side in ((o, "O", "below left"), (bb, "B", "right"), (e, "E", "right")):
        a.point(p, color="series1", r=2.4)
        a.label(p, name, pos=side, gap=5)
    # a row above the other labels, with a thin line down to the top bolt: the gap between the chairs is too narrow
    a.text((0.0, 1.2), "bolt and bearing", pos="above", gap=2)
    a.segment((0.0, 1.19), (0.0, 1.05), color="muted", width=style.CONSTR)
    a.caption = "as the phone sees it"
    b.view(-1.0, 1.0, -1.85, 0.35)
    for x in (-0.6, 0.6):
        b.polygon([(x - 0.21, 0.0), (x + 0.21, 0.0), (x + 0.21, 0.3), (x - 0.21, 0.3)], color="ink",
                  width=style.CTRL)
        b.polygon([(x - 0.21, 0.0), (x + 0.21, 0.0), (x + 0.21, 0.05), (x - 0.21, 0.05)], fill=k.BODY,
                  color="ink", width=style.CTRL)
    b.polygon([(-0.85, 0.0), (0.85, 0.0), (0.85, 0.045), (-0.85, 0.045)], fill=k.BODY, color="ink",
              width=style.CTRL)
    b.segment((-0.45, -0.06), (0.45, -0.06), color="series1", width=style.VECTOR)
    b.text((0.45, -0.06), "plane of the swing", pos="below left", gap=3)
    ph_c = np.array([0.0, -1.55])
    b.rounded_rect(-0.09, -1.6, 0.09, -1.5, r=0.02, color="ink", width=ph.PART)
    for x in (-0.6, 0.6):
        b.segment(ph_c, (x, -0.06), color="muted", width=style.CONSTR, dash="dotted")
    b.text((0.0, -1.6), "phone", pos="below", gap=3)
    ph.dimension(b, (0.78, -1.55), (0.78, -0.06), r"\approx 1.5\,\mathrm{m}", offset=0.0)
    b.caption = "from above"
