"""M1, Chapter 10, fig:exr-sign-strut and exr:sign-strut. A uniform strut (1.25 m, 4.0 kg) on a hinge at the foot of a
wall, its top 1.00 m out and 0.75 m up, held by a level cable to the wall, with a sign of 15 kg at the top. (a) The
set-up. (b) The free-body diagram of the strut, with the forces in the directions of the solution but not to scale,
so that the figure does not give the answer (F_T = 222 N, H_x = 222 N, H_y = 186 N)."""

from _m1_10 import G, SUPPORT, TENSION, WEIGHT, add, cg_mark, force, hinge, mul, wall

from phb.figlib import FULL, figure, style, tint

X, Y, MS, MP = 1.00, 0.75, 15.0, 4.0
assert abs((X ** 2 + Y ** 2) ** 0.5 - 1.25) < 1e-12
FT = (MS * X + MP * X / 2) * G / Y           # the torques about the hinge
assert abs(FT - 222.36) < 0.01 and abs((MS + MP) * G - 186.39) < 0.01
S = 1.6       # units of the drawing for each metre

ALT = ("(a) A strut leans out from the foot of a wall on a hinge, up and to the right. A level cable runs from its "
       "top back to the wall, and a sign hangs from its top. The top is 1.00 metre from the wall and 0.75 metres "
       "above the hinge. (b) The strut by itself, with arrows: the tension F_T at the top toward the wall, the "
       "weight of the sign m_s g down at the top, the weight of the strut m g down at its middle, and at the hinge "
       "a force with the parts H_x away from the wall and H_y up.")


def strut(c, o, fill):
    top = add(o, (X * S, Y * S))
    n = mul(0.04 / 1.25, (-Y, X))
    c.polygon([add(o, n), add(top, n), add(top, mul(-1, n)), add(o, mul(-1, n))], fill=fill, color="ink",
              width=style.VECTOR)
    hinge(c, o, r=0.04)
    return top


@figure("m1-10-exr-sign-strut", size=(FULL, 2.2), alt=ALT)
def sign_strut(c):
    o = (0.0, 0.0)
    wall(c, 0.0, -0.2, Y * S + 0.4, step=0.2, depth=0.1, side=-1)
    top = strut(c, o, tint("ink", 0.85))
    c.segment(top, (0.0, top[1]), color=TENSION, width=style.VECTOR)
    c.segment(top, add(top, (0, -0.25)), color="ink", width=style.CTRL)
    c.polygon([add(top, (-0.25, -0.25)), add(top, (0.25, -0.25)), add(top, (0.25, -0.6)), add(top, (-0.25, -0.6))],
              fill=tint("ink", 0.9), color="ink", width=style.VECTOR)
    c.text(add(top, (0, -0.42)), "SIGN", pos="center")
    c.segment((X * S, 0.0), (X * S, top[1] - 0.6), color="muted", width=style.CONSTR, dash="dotted")
    c.arrow((0.0, -0.12), (X * S, -0.12), color="mutedtext", width=style.CTRL, both=True)
    c.label((X * S / 2, -0.12), "1.00\\,\\mathrm{m}", pos="below", color="mutedtext")
    c.arrow((X * S + 0.45, 0.0), (X * S + 0.45, Y * S), color="mutedtext", width=style.CTRL, both=True)
    c.label((X * S + 0.45, Y * S / 2), "0.75\\,\\mathrm{m}", pos="right", color="mutedtext")
    c.segment(top, (X * S + 0.5, top[1]), color="muted", width=style.CONSTR, dash="dotted")
    c.segment((X * S + 0.3, 0.0), (X * S + 0.5, 0.0), color="muted", width=style.CONSTR, dash="dotted")
    c.text((X * S / 2, -0.65), "(a)", pos="center")
    # (b) the free-body diagram
    o = (X * S + 2.0, 0.0)
    top = strut(c, o, tint("ink", 0.93))
    force(c, top, (-0.6, 0), "F_T", color=TENSION, pos="above")
    force(c, top, (0, -0.5), "m_s g", color=WEIGHT, pos="right")
    mid = add(o, (X * S / 2, Y * S / 2))
    cg_mark(c, mid, r=0.04)
    force(c, mid, (0, -0.3), "m g", color=WEIGHT, pos="right")
    force(c, o, (0.6, 0), "H_x", color=SUPPORT, pos="below")
    force(c, o, (0, 0.5), "H_y", color=SUPPORT, pos="left")
    c.text(add(o, (X * S / 2, -0.65)), "(b)", pos="center")
