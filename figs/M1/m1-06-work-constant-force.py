"""M1, Chapter 6, fig:work-constant-force. (a) A sledge pulled with a rope at 30 degrees above flat snow. (b) Its
free-body diagram. The lengths of the forces are drawn for the constant speed of ex:sledge-work in shape, not to
scale: F_N = F_g - F_T sin(theta) and f = F_T cos(theta)."""

import math

from _m1_06 import box, dot, force, ground

from phb.figlib import FULL, figure, style

TH = math.radians(30)
FG, FT = 1.5, 0.8
FN = FG - FT * math.sin(TH)
FF = FT * math.cos(TH)

ALT = ("Left: a sledge on flat snow, pulled by a rope that rises to the right at the angle theta. An arrow below shows "
       "the displacement to the right. Right: the free-body diagram, a dot with four arrows: the tension up and to the "
       "right at theta, the normal force up, the weight down and the friction to the left. A dashed arrow shows the "
       "part of the tension along the motion, F_T cos theta.")


@figure("m1-06-work-constant-force", size=(FULL, 2.0), alt=ALT)
def sledge(c):
    ground(c, -0.3, 6.0, 0.0)
    ctr = box(c, 1.6, 0.0, 1.4, 0.5)
    p = (2.3, 0.45)
    q = (p[0] + 2.2 * math.cos(TH), p[1] + 2.2 * math.sin(TH))
    c.segment(p, q, color="ink", width=style.VECTOR)
    force(c, q, (0.9 * math.cos(TH), 0.9 * math.sin(TH)), r"\mathbf{F}_T", pos="above left")
    c.segment(p, (p[0] + 1.5, p[1]), color="muted", width=style.CONSTR, dash="dashed")
    c.angle(p, (p[0] + 1, p[1]), q, r"\theta", r=18)
    c.arrow((0.9, -0.55), (4.4, -0.55), color="ink", label=r"\Delta\mathbf{r}", pos="below", at=0.5)
    c.text((-0.3, 2.0), "(a)", pos="right")
    o = (9.0, 0.6)
    dot(c, o)
    force(c, o, (FT * math.cos(TH), FT * math.sin(TH)), r"\mathbf{F}_T", pos="above right")
    force(c, o, (0, FN * 0.8), r"\mathbf{F}_N", pos="above")
    force(c, o, (0, -FG * 0.8), r"\mathbf{F}_g", pos="below")
    force(c, o, (-FF, 0), r"\mathbf{F}_f", pos="left")
    c.arrow(o, (o[0] + FF, o[1]), color="ink", width=style.CTRL, dash="dashed")
    c.label((o[0] + FF, o[1]), r"F_T\cos\theta", pos="below right", size="footnotesize")
    c.text((7.3, 2.0), "(b)", pos="right")
