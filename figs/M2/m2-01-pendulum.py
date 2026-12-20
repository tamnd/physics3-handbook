"""M2, Chapter 1, fig:sho-pendulum. The simple pendulum and the forces on its bob (@eq:sho-pendulum).

(a) A string of length L from a fixed point, at the angle theta = 25 degrees from the vertical; the dashed arc is the
path of the bob, and s = L theta is its distance along the arc from the lowest point. (b) The free-body diagram of
the bob: the tension along the string, the weight, and the two parts of the weight, mg cos theta along the string and
mg sin theta along the arc, toward the lowest point. The arrows are to scale for the bob at a turning point at
theta = 25 degrees, where it is at rest for a moment and the tension equals mg cos theta.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TH = math.radians(25)
L = 2.6
W = 1.2    # the length of the weight arrow in (b)
FT = W * math.cos(TH)  # the tension at a turning point, where the bob is at rest for a moment
ALT = ("(a) A string hangs from a beam and makes the angle theta with a dashed vertical line. A ball at its lower end "
       "is the bob. The string is labelled L. A dashed arc through the bob is the path of the bob, and the part of "
       "the arc from the lowest point to the bob is labelled s = L theta. (b) The free-body diagram of the bob, a dot. "
       "An arrow F T points up along the string, and an arrow m g points straight down. The weight is split into two "
       "thinner arrows: m g cos theta along the string, away from the beam, and m g sin theta along the arc, toward "
       "the lowest point. The angle between m g and the string is theta.")


@figure("m2-01-pendulum", size=(FULL, 2.5), panels=2, ratios=(1.0, 1.0), share=False, alt=ALT)
def pendulum(a, b):
    p = (0.0, 3.0)
    q = (L * math.sin(TH), 3.0 - L * math.cos(TH))
    ph.ceiling(a, -0.8, 1.6, 3.0)
    a.segment(p, (0.0, 3.0 - L - 0.3), color="muted", width=style.CTRL, dash="dashed")
    a.arc(p, L, -90 - 32, -90 + 32, color="muted", width=style.CTRL, dash="dashed")
    a.arc(p, L - 0.12, -90, -90 + 25, color="ink", width=style.CTRL)
    a.label((p[0] + (L - 0.12) * math.cos(math.radians(-77.5)), p[1] + (L - 0.12) * math.sin(math.radians(-77.5))),
            "s = L\\theta", pos="above left", gap=2)
    a.segment(p, q, color="ink", width=ph.PART)
    a.angle(p, (0.0, 0.0), q, label="\\theta", r=30)
    a.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), "L", pos=25, gap=3)
    ph.ball(a, q, r=0.14, fill="ink", k=0.86)
    a.caption = "the pendulum"

    o = (0.0, 0.0)
    out = (math.sin(TH), -math.cos(TH))        # along the string, away from the fixed point
    b.helper((-FT * out[0], -FT * out[1]), (1.3 * out[0], 1.3 * out[1]))
    ph.force(b, o, (-FT * out[0], -FT * out[1]), "F_\\mathrm{T}", kind="tension", pos="left")
    ph.force(b, o, (0.0, -W), "mg", kind="weight", pos="below")
    ph.components(b, o, (0.0, -W), labels=("mg\\cos\\theta", "mg\\sin\\theta"), axis=math.degrees(TH) - 90,
                  color=ph.FORCES["weight"], pos=("right", "left"))
    b.angle(o, (0.0, -1.0), out, label="\\theta", r=26)
    b.point(o, r=2.0)
    b.caption = "the forces on the bob"
