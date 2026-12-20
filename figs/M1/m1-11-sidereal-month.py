"""M1, Chapter 11, fig:sidereal-month. The sidereal month and the month of the phases, seen from above the plane of the
orbit, not to scale. At t = 0 the Moon is new, on the line from the Earth to the Sun. After one sidereal month,
27.3217 d (refs/williams2024.yaml), the Moon points again to the same far star, but the Earth has moved
360 deg x 27.3217 / 365.256 = 26.9 deg along its orbit (the sidereal year 365.256 d, refs/williams2026.yaml). So the
Moon must turn 26.9 deg more to be new again. The month of the phases is 1 / (1/27.3217 - 1/365.256) = 29.5 d. The
angles are drawn true; the sizes and the distances are not."""

import math

from _m1_11 import T_MOON, DAY, ball, earth

from phb.figlib import figure, style, tint

T_SID = T_MOON / DAY                       # d, the sidereal month
YEAR = 365.256                             # d, the sidereal year
TURN = 360.0 * T_SID / YEAR                # deg, the angle the Earth moves along its orbit in one sidereal month
T_SYN = 1 / (1 / T_SID - 1 / YEAR)         # d, the month of the phases
assert round(T_SID, 1) == 27.3 and round(TURN, 1) == 26.9 and round(T_SYN, 1) == 29.5

ALT = ("A view from above, not to scale: the Sun in the middle, and an arc of the orbit of the Earth. At t = 0 the "
       "Moon lies between the Earth and the Sun: a new Moon. After 27.3 days the Earth has moved 26.9 degrees along "
       "its orbit. The Moon points again to the same far star, but it is not yet on the line to the Sun: it must turn "
       "26.9 degrees more. The next new Moon comes after 29.5 days.")

RO, RM = 3.4, 0.72                         # the radius of the orbit of the Earth and of the Moon, in drawing units


@figure("m1-11-sidereal-month", size=(4.5, 2.7), alt=ALT)
def sidereal_month(c):
    c.circle((0, 0), 0.34, color="ink", width=style.VECTOR, fill=tint("muted", 0.55))
    c.text((0, -0.34), "Sun", pos="below", size="small")
    c.arc((0, 0), RO, -14, 48, color="muted", width=style.CTRL, dash="dashed")
    c.arc((0, 0), RO + RM + 0.15, 7, TURN - 7, color="ink", width=style.VECTOR, arrow="->")
    th = math.radians(TURN)
    E1 = (RO, 0.0)
    E2 = (RO * math.cos(th), RO * math.sin(th))
    for E in (E1, E2):
        c.circle(E, RM, color="muted", width=style.CTRL, dash="dashed")
        earth(c, E, 0.17)
    M1 = (E1[0] - RM, 0.0)
    M2 = (E2[0] - RM, E2[1])
    for M in (M1, M2):
        ball(c, M, 0.09, color="muted", k=0.4)
        c.arrow((M[0] - 0.12, M[1]), (M[0] - 0.75, M[1]), color="muted", width=style.CTRL)
    c.text((M2[0] - 0.75, M2[1]), "to the same star", pos="left", size="small", color="mutedtext")
    c.text((M1[0] - 0.75, M1[1]), "to a far star", pos="left", size="small", color="mutedtext")
    c.text((E1[0] + 0.2, E1[1] - 0.05), "Earth", pos="right", size="small")
    c.text((M1[0], M1[1] + 0.1), "new Moon", pos="above", size="small")
    c.label((E1[0] + RM * 0.7, -RM * 0.7), r"t = 0", pos="below right", gap=2)
    c.label((E2[0] + RM * 0.7, E2[1] + RM * 0.7), r"t = 27.3\ \mathrm{d}", pos="above right", gap=2)
    c.text((M2[0] + 0.02, M2[1] + 0.1), "Moon", pos="above", size="small")
    # the line from the Earth to the Sun at t = 27.3 d, and the angle the Moon must still turn
    c.helper(E2, (0.34 * math.cos(th), 0.34 * math.sin(th)))
    sun_dir = math.degrees(math.atan2(-E2[1], -E2[0])) % 360
    assert abs(sun_dir - (180 + TURN)) < 1e-9
    c.arc(E2, RM, 184.5, sun_dir, color="accent", width=style.CURVE, arrow="->")
    mid = math.radians(180 + TURN / 2)
    c.label((E2[0] + RM * math.cos(mid), E2[1] + RM * math.sin(mid)), rf"{TURN:.1f}^\circ", pos="left",
            color="accent", gap=6)
    c.text((-0.3, 2.0), "not to scale", pos="right", size="small", color="mutedtext")
