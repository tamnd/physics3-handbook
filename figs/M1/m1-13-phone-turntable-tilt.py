"""M1, Chapter 13, fig:phone-turntable-tilt. The second part of lab:rotating-marble. (a) Seen from above: phone A lies
face up on a turntable 30 cm across, with its middle r = 0.12 m from the axis (LAB_R_PHONE), and the turntable turns
anticlockwise. The gyroscope reads Omega, and the accelerometer reads the push of the turntable per unit mass,
Omega^2 r toward the axis. Drawn to scale in cm; a phone of 7 cm by 15 cm. (b) A cut through the axis, with a tilt
alpha of the turntable drawn far too large (8 degrees). The accelerometer reads a - g; along the radius, toward the
axis, that is Omega^2 r + g sin(alpha) on the low side and Omega^2 r - g sin(alpha) half a turn later, on the high
side. So the reading swings once each turn, and its mean over whole turns is Omega^2 r. The arrows of (b) are not to
scale (Omega^2 r drawn 2.5 times g sin(alpha))."""

import math

from phb.figlib import FULL, figure, style, tint

from _m1_13 import LAB_R_PHONE, rot

ALT = ("Two panels. Left: a turntable seen from above, with a cross at the axis and a curved arrow Omega, "
       "anticlockwise. Phone A lies on it with its middle at r equal to 0.12 metres from the axis; an arrow from "
       "the middle of the phone points to the axis, Omega squared r. Right: a cut through the axis of a turntable "
       "that is tilted, with the tilt alpha drawn far too large, down to the right. The phone on the low side "
       "reads a long arrow toward the axis, Omega squared r plus g sine alpha; the same phone half a turn later, "
       "drawn dashed on the high side, reads a short arrow, Omega squared r minus g sine alpha.")

R_TT = 15.0                    # cm, the radius of the turntable
R_PH = 100 * LAB_R_PHONE       # cm
PW, PL = 7.0, 15.0             # cm, the phone
ALPHA = math.radians(8)        # the tilt, far too large
K_CF, K_G = 5.0, 2.0           # cm of the drawing for Omega^2 r and for g sin(alpha)
assert abs(R_PH - 12.0) < 1e-9


def phone_top(c, p):
    c.rounded_rect(p[0] - PW / 2, p[1] - PL / 2, p[0] + PW / 2, p[1] + PL / 2, 0.8, color="ink",
                   width=style.VECTOR, fill=tint("muted", 0.6))
    c.point(p, r=1.6)


@figure("m1-13-phone-turntable-tilt", size=(FULL, 2.6), panels=2, share=False, ratios=(1, 1.35), alt=ALT)
def tilt(a, b):
    # (a) from above, to scale
    a.circle((0, 0), R_TT, color="ink", width=style.VECTOR, fill=tint("muted", 0.9))
    a.label((0, 0), "\\times", pos="center", size="footnotesize")
    a.arc((0, 0), R_TT + 2.0, 100, 150, color="ink", width=style.CTRL, arrow="->")
    a.label(rot((R_TT + 2.0, 0), math.radians(125)), "\\boldsymbol{\\Omega}", pos="above left")
    p = (R_PH, 0.0)
    phone_top(a, p)
    a.label((R_PH, PL / 2), "\\text{phone A}", pos="above", gap=3)
    a.arrow(p, (R_PH - 7.0, 0.0), color="accent", width=1.2)
    a.label((R_PH - 6.0, 0.0), "\\Omega^2 r", pos="above", gap=3)
    y = -R_TT + 3.5
    a.arrow((0, y), (R_PH, y), color="ink", width=style.CTRL, both=True)
    a.helper((0, 0), (0, y))
    a.helper(p, (R_PH, y))
    a.label((R_PH / 2, y), f"r = {LAB_R_PHONE:.2f}\\ \\mathrm{{m}}", pos="below", gap=2)
    a.caption = "from above"
    # (b) a cut through the axis, the tilt drawn far too large
    u = (math.cos(ALPHA), -math.sin(ALPHA))      # along the turntable, down to the right
    n = (math.sin(ALPHA), math.cos(ALPHA))       # the axis of the turntable

    def at(s, h):
        return (s * u[0] + h * n[0], s * u[1] + h * n[1])

    b.path([at(-R_TT, -1.0), at(R_TT, -1.0), at(R_TT, 0.0), at(-R_TT, 0.0)], closed=True, color="ink",
           width=style.VECTOR, fill=tint("muted", 0.8))
    b.segment(at(0, -4.0), at(0, 9.0), color="ink", width=style.CTRL, dash="dashed")
    b.arc(at(0, 7.0), 1.2, 200, 340, color="ink", width=style.CTRL, arrow="->")
    b.label(at(0, 9.0), "\\boldsymbol{\\Omega}", pos="above")
    b.segment((0.0, 0.0), (R_TT + 2, 0.0), color="muted", width=style.CONSTR, dash="dotted")
    b.arc((0, 0), R_TT + 1.0, -math.degrees(ALPHA), 0, color="ink", width=style.CTRL)
    b.label(rot((R_TT + 1.0, 0), -ALPHA / 2), "\\alpha", pos="right", gap=2)
    for s, dash, k, lab in ((R_PH, "solid", K_CF + K_G, "\\Omega^2 r + g\\sin\\alpha"),
                            (-R_PH, "dashed", K_CF - K_G, "\\Omega^2 r - g\\sin\\alpha")):
        b.path([at(s - PW / 2, 0.0), at(s + PW / 2, 0.0), at(s + PW / 2, 0.8), at(s - PW / 2, 0.8)], closed=True,
               color="ink", width=style.VECTOR, dash=dash, fill=tint("muted", 0.6))
        sg = -1 if s > 0 else 1
        b.arrow(at(s, 2.0), at(s + sg * k, 2.0), color="accent", width=1.2)
        b.label(at(s, 2.0), lab, pos="above", gap=3)
    b.label(at(R_PH, -1.0), "\\text{low side}", pos="below", gap=3)
    b.label(at(-R_PH, -1.0), "\\text{high side}", pos="below", gap=3)
    b.caption = "a cut through the axis"
