"""S15, Chapter 9, fig:trq-forearm (ex:trq-biceps). The forearm held level, seen from the side, the elbow on the left
as the axis; in the drawing 1 unit is 0.1 m. The biceps pulls straight up 0.040 m from the elbow (F_B), the weight of
the forearm and hand acts 0.15 m from the elbow, the bag sits in the hand 0.35 m from the elbow, and the elbow pushes
down on the forearm (F_E) (_s15_09b.BI_RB, BI_RA, BI_R). The arrows are not to scale.
"""

from _s15_09b import BI_R, BI_RA, BI_RB, axis_mark

from phb.figlib import figure
from phb.figlib import physics as ph
from phb.figlib import style

S = 10.0                                    # units of the drawing per metre
XB, XA, XH = S * BI_RB, S * BI_RA, S * BI_R  # the biceps, the centre of gravity of the forearm, the bag
W = 0.14                                    # the half thickness of the forearm
YR = (-1.05, -1.42, -1.79)                  # the rows of the distances

ALT = ("An arm seen from the side. The upper arm stands up from the elbow on the left, and the forearm runs level to "
       "the right, to a hand with a bag resting on it. A small circle with a dot marks the elbow. Just right of the "
       "elbow an arrow marked F sub B points straight up from the forearm. A short arrow marked m sub a g points down "
       "from the forearm, and an arrow marked m g points down from the middle of the bag. An arrow marked F sub E "
       "points down from the elbow. Below the arm three double arrows from the elbow mark the distances 0.040 m to "
       "the biceps, 0.15 m to the arrow of the forearm, and 0.35 m to the bag.")


@figure("s15-09-forearm", size=(4.1, 2.7), alt=ALT)
def forearm(c):
    c.polygon([(-0.16, 0.0), (-0.2, 1.5), (0.2, 1.5), (0.18, 0.12)], fill="light", color="ink", width=style.VECTOR)
    c.polygon([(-0.15, -W), (XH - 0.35, -0.1), (XH - 0.35, 0.1), (-0.15, W)], fill="light", color="ink",
              width=style.VECTOR)
    c.rounded_rect(XH - 0.38, -0.11, XH + 0.32, 0.09, 0.08, fill="light", color="ink", width=style.VECTOR)
    c.rounded_rect(XH - 0.32, 0.09, XH + 0.32, 0.75, 0.06, fill="white", color="ink", width=style.VECTOR)
    c.arc((XH, 0.75), 0.16, 0, 180, color="ink", width=style.VECTOR)
    axis_mark(c, (0.0, 0.0), r=0.06)
    ph.force(c, (XB, W - 0.02), (0.0, 1.25), r"F_\text{B}", kind="tension", pos="right")
    ph.force(c, (XA, 0.0), (0.0, -0.55), r"m_\text{a} g", kind="weight", pos="right")
    ph.force(c, (XH, 0.42), (0.0, -1.0), "mg", kind="weight", pos="right")
    ph.force(c, (0.0, 0.0), (0.0, -0.7), r"F_\text{E}", kind="normal", pos="left")
    for x, y0, y1 in ((0.0, -0.78, YR[2] - 0.08), (XB, -W - 0.04, YR[0] - 0.08), (XA, -0.62, YR[1] - 0.08),
                      (XH, -0.65, YR[2] - 0.08)):
        c.segment((x, y0), (x, y1), dash="dashed", color="muted", width=style.CONSTR)
    ph.dimension(c, (0.0, YR[0]), (XB, YR[0]), None, offset=-0.001, ext=False)
    c.label((XB, YR[0]), r"0.040\,\mathrm{m}", pos="right", gap=4)
    ph.dimension(c, (0.0, YR[1]), (XA, YR[1]), r"0.15\,\mathrm{m}", offset=-0.001, ext=False)
    ph.dimension(c, (0.0, YR[2]), (XH, YR[2]), r"0.35\,\mathrm{m}", offset=-0.001, ext=False)
