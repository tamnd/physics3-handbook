"""M1, Chapter 7, fig:lab-to-cm-frame. ex:elastic-two-carts in the lab frame and in the frame of the centre of mass
(v_cm = 2.0 m/s). Lab: 3.0, 0 before and 1.0, 4.0 after. CM frame: +1.0, -2.0 before and -1.0, +2.0 after; the momenta
are +2.0 and -2.0 kg m/s before and -2.0 and +2.0 after."""

from _m1_07 import cart, collide, ground, vel

from phb.figlib import FULL, figure, style, tint

M1, M2, U1 = 2.0, 1.0, 3.0
VCM = M1 * U1 / (M1 + M2)
A, B = collide(M1, M2, U1, 0.0, 1.0)
assert VCM == 2.0 and (A, B) == (1.0, 4.0)
LAB = ((U1, 0.0), (A, B))
CM = ((U1 - VCM, -VCM), (A - VCM, B - VCM))
assert CM == ((1.0, -2.0), (-1.0, 2.0)) and M1 * CM[0][0] + M2 * CM[0][1] == 0

ALT = ("Two rows of drawings of two carts, before and after the collision. Top row, lab frame: before, the cart of "
       "2.0 kilograms moves right at 3.0 metres per second and the cart of 1.0 kilogram is at rest; after, they move "
       "right at 1.0 and 4.0. A small marker for the centre of mass moves right at 2.0 in both drawings. Bottom row, "
       "frame of the centre of mass: before, the carts move toward each other at 1.0 and 2.0; after, they move apart "
       "at 1.0 and 2.0. The marker of the centre of mass is at rest.")

K = 0.30


def cm_mark(c, p):
    c.circle(p, 0.09, color="ink", width=style.CTRL, fill="white")
    c.segment((p[0] - 0.09, p[1]), (p[0] + 0.09, p[1]), color="ink", width=style.CTRL)
    c.segment((p[0], p[1] - 0.09), (p[0], p[1] + 0.09), color="ink", width=style.CTRL)


@figure("m1-07-lab-to-cm-frame", size=(FULL, 3.2), alt=ALT)
def frames(c):
    rows = ((2.4, LAB, VCM, "lab frame"), (0.0, CM, 0.0, "CM frame"))
    for y, (vi, vf), vcm, name in rows:
        c.text((-0.1, y + 1.4), name, pos="right")   # a title over the row, so that the vi words fit the width
        for x0, (u1, u2) in ((0.0, vi), (4.0, vf)):
            ground(c, x0, x0 + 3.6, y)
            x1, x2 = x0 + 0.6, x0 + 2.3
            cart(c, x1, y, w=0.8, label=r"2\ \mathrm{kg}", fill=tint("accent", 0.8))
            cart(c, x2, y, w=0.6, label=r"1\ \mathrm{kg}")
            vel(c, (x1, y + 0.75), u1, K, label=rf"{u1:.1f}", pos="above")
            vel(c, (x2, y + 0.75), u2, K, label=rf"{u2:.1f}", pos="above")
            xc = (M1 * x1 + M2 * x2) / (M1 + M2)
            cm_mark(c, (xc, y - 0.35))
            vel(c, (xc + 0.15, y - 0.35), vcm, K, label=rf"{vcm:.1f}" if vcm else None, pos="right",
                color="ink", rest="")
    c.text((1.8, 4.4), "before", pos="center")
    c.text((5.8, 4.4), "after", pos="center")
    c.text((7.6, -0.35), r"$v$ in m/s", pos="left", color="mutedtext")
