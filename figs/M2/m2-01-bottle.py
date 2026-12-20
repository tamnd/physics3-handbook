"""M2, Chapter 1, fig:sho-bottle. The air in a bottle as an oscillator (@eq:sho-bottle).

(a) A bottle of volume V with a neck of cross-section A_n. The plug of air in the neck, of length l (a little longer
than the neck), is the moving mass; the air in the body is the spring. (b) The same oscillator as a body on a spring:
the mass m = rho A_n l and the spring constant k = gamma p0 A_n^2/V. Not to scale.
"""

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

PLUG = tint("accent", 0.55)
AIR = tint("accent", 0.88)
ALT = ("(a) An upright bottle with a narrow neck. The body of the bottle is lightly coloured and labelled V. The air "
       "in the neck is a darker coloured plug that reaches a little above the mouth and a little into the body; its "
       "length is marked l and the area of the neck A n. A double arrow beside the plug, labelled x, shows that it "
       "moves up and down. (b) A block labelled m = rho A n l is joined to a wall by a spring labelled k = gamma p 0 "
       "A n squared over V, and a double arrow x above the block shows that it moves to and fro.")

NW, BW = 0.17, 0.85   # half the width of the neck and of the body
Y1, Y2, Y3 = 1.9, 2.35, 3.15   # the top of the body, the foot of the neck, the mouth


@figure("m2-01-bottle", size=(FULL, 2.6), panels=2, ratios=(0.8, 1.2), share=False, alt=ALT)
def bottle(a, b):
    out = [(-BW, 0.12), (-BW + 0.12, 0), (BW - 0.12, 0), (BW, 0.12), (BW, Y1), (NW, Y2), (NW, Y3), (-NW, Y3),
           (-NW, Y2), (-BW, Y1)]
    a.path(out, color=None, closed=True, fill=AIR)
    p0, p1 = Y2 - 0.12, Y3 + 0.12
    a.path([(-NW, p0), (NW, p0), (NW, p1), (-NW, p1)], color=None, closed=True, fill=PLUG)
    a.path([(-NW, p1), (NW, p1)], color="ink", width=style.CONSTR, dash="dashed")
    a.path([(-NW, p0), (NW, p0)], color="ink", width=style.CONSTR, dash="dashed")
    a.path(out[6:] + out[:6], color="ink", width=ph.PART)
    a.label((0, 0.95), "V", size="large")
    a.segment((NW + 0.25, p0), (NW + 0.25, p1), color="ink", width=style.CTRL, arrow="<->")
    a.label((NW + 0.25, (p0 + p1) / 2), "\\ell", pos="right", gap=2)
    a.segment((-NW - 0.3, (p0 + p1) / 2 - 0.3), (-NW - 0.3, (p0 + p1) / 2 + 0.3), color="ink", width=style.VECTOR,
              arrow="<->")
    a.label((-NW - 0.3, (p0 + p1) / 2), "x", pos="left", gap=2)
    a.segment((-NW, Y3 + 0.45), (NW, Y3 + 0.45), color="ink", width=style.CTRL, arrow="<->")
    a.label((0, Y3 + 0.45), "A_\\mathrm{n}", pos="above", gap=2)
    a.caption = "a bottle"

    ph.wall(b, 0, 0, 1.0, side="left")
    ph.ground(b, 0, 4.2, 0)
    ph.spring(b, (0, 0.45), (2.4, 0.45), coils=8, width=0.26)
    ph.block(b, (2.9, 0.45), 1.0, 0.8, fill="accent")
    b.label((1.2, 0.45), "k = \\gamma p_0 A_\\mathrm{n}^2/V", pos="above", gap=10)
    b.label((2.9, 0), "m = \\rho A_\\mathrm{n}\\ell", pos="below", gap=14)
    b.segment((2.5, 1.15), (3.3, 1.15), color="ink", width=style.VECTOR, arrow="<->")
    b.label((2.9, 1.15), "x", pos="above", gap=2)
    b.caption = "the model"
