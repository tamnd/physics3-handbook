"""M1, Chapter 9, fig:tidal-braking. Tidal braking seen from above the North Pole (not to scale). The Moon raises two
bulges of the ocean on the Earth; the Earth turns faster than the Moon goes round it, so friction carries the bulges
ahead of the line from the Earth to the Moon, by the angle delta (drawn much larger than the real few degrees). The
pull of the Moon on the near bulge is stronger than on the far one, so the net torque on the Earth acts against its
spin; the bulges pull the Moon forward along its orbit, and the Moon moves out by 38.30 mm per year (williams2016)."""

import math

from phb.figlib import FULL, figure, style, tint

DELTA = 20.0              # degrees, the lead of the bulges in the drawing (the real lead is a few degrees)
RE, A_BULGE, B_BULGE = 0.9, 1.35, 0.95   # cm: the solid Earth, the half axes of the ocean ellipse
XM, RM = 5.6, 0.3         # cm: the Moon
assert round(38.30 / 10, 1) == 3.8

ALT = ("A drawing seen from above the North Pole. On the left is the Earth, a circle with an arrow omega that turns "
       "anticlockwise. Around it, an ellipse of ocean water has two bulges. The long axis of the ellipse is turned "
       "anticlockwise by an angle delta from the line to the Moon, on the right. Arrows show the pull of the Moon on "
       "the near bulge and on the far bulge; together they give a torque against the spin of the Earth. At the Moon "
       "an arrow F, the pull of the near bulge, points a little forward along the orbit of the Moon, and an "
       "arrow outward is labelled 3.8 cm per year.")


@figure("m1-09-tidal-braking", size=(FULL, 2.3), alt=ALT)
def braking(c):
    d = math.radians(DELTA)
    ell = [(A_BULGE * math.cos(t) * math.cos(d) - B_BULGE * math.sin(t) * math.sin(d),
            A_BULGE * math.cos(t) * math.sin(d) + B_BULGE * math.sin(t) * math.cos(d))
           for t in [2 * math.pi * k / 180 for k in range(181)]]
    c.path(ell, color="accent", width=style.VECTOR, closed=True, fill=tint("accent", 0.85), layer=0)
    c.circle((0, 0), RE, color="ink", width=style.VECTOR, fill=tint("muted", 0.55))
    c.point((0, 0), r=1.2)
    c.arc((0, 0), 0.5, 200, 330, color="ink", width=style.VECTOR, arrow="->")
    c.label((0.0, -0.5), r"\omega", pos="below", size="footnotesize")
    # the line to the Moon and the axis of the bulges
    c.segment((0, 0), (XM - RM, 0), color="muted", width=style.CONSTR, dash="dashed")
    near = (A_BULGE * math.cos(d), A_BULGE * math.sin(d))
    far = (-near[0], -near[1])
    c.segment(far, near, color="muted", width=style.CONSTR)
    c.angle((0, 0), (1, 0), near, r=34)
    c.label((1.45, 0.1), r"\delta", pos="right", size="footnotesize")
    # the Moon and its orbit
    c.arc((0, 0), XM, -14, 14, color="muted", width=style.CONSTR)
    c.circle((XM, 0), RM, color="ink", width=style.VECTOR, fill=tint("muted", 0.8))
    c.text((XM, -RM), "Moon", pos="below", size="footnotesize")
    c.text((0, -1.0), "Earth", pos="below", size="footnotesize")
    # the pulls of the Moon on the bulges (the near one is stronger)
    for p, n in ((near, 0.75), (far, 0.45)):
        ux, uy = XM - p[0], -p[1]
        m = math.hypot(ux, uy)
        c.arrow(p, (p[0] + n * ux / m, p[1] + n * uy / m), color="accent", width=style.VECTOR)
    # the pull of the near bulge on the Moon: a small part along the orbit
    ux, uy = near[0] - XM, near[1]
    m = math.hypot(ux, uy)
    s0 = (XM + RM * ux / m, RM * uy / m)
    c.arrow(s0, (s0[0] + 0.95 * ux / m, s0[1] + 0.95 * uy / m), color="accent", width=style.VECTOR,
            label=r"\mathbf{F}", pos="above")
    c.arrow((XM, RM + 0.05), (XM, RM + 0.75), color="ink", width=style.VECTOR)
    c.text((XM + 0.12, RM + 0.55), "orbit", pos="right", size="footnotesize", color="mutedtext")
    c.arrow((XM + RM + 0.05, 0), (XM + RM + 0.85, 0), color="ink", width=style.VECTOR)
    c.label((XM + RM + 0.15, -0.05), r"3.8\ \mathrm{cm/yr}", pos="below right", size="footnotesize")
