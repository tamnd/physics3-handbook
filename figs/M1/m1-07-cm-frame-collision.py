"""M1, Chapter 7, fig:cm-frame-collision. In the CM frame: m1 = 2.0 kg at +1.0 m/s and m2 = 1.0 kg at -2.0 m/s (the
carts of ex:elastic-two-carts). After: -e and +2e m/s for e = 1, 0.5, 0. K_rel = 3.0, 0.75 and 0 J (eq:energy-loss-e)."""

from _m1_07 import ball, collide

from phb.figlib import FULL, figure, style, tint

M1, M2, U1, U2 = 2.0, 1.0, 1.0, -2.0
KREL = 0.5 * M1 * U1 ** 2 + 0.5 * M2 * U2 ** 2
ES = (1.0, 0.5, 0.0)
OUT = [collide(M1, M2, U1, U2, e) for e in ES]
KF = [0.5 * M1 * a * a + 0.5 * M2 * b * b for a, b in OUT]
assert KREL == 3.0 and OUT == [(-1.0, 2.0), (-0.5, 1.0), (0.0, 0.0)] and KF == [3.0, 0.75, 0.0]

ALT = ("Three rows, for e equal to 1, 0.5 and 0. Left, before the collision, the same in each row: a large ball of "
       "2.0 kilograms moves right at 1.0 metre per second and a small ball of 1.0 kilogram moves left at 2.0, toward "
       "it. Right, after: for e equal to 1 they move apart at 1.0 and 2.0; for e equal to 0.5 at 0.5 and 1.0; for e "
       "equal to 0 both are at rest. Bars on the far right give K rel after: 3.0, 0.75 and 0 joules.")

K = 0.4


def pair(c, x1, x2, y, u1, u2):
    ball(c, (x1, y), 0.28, fill=tint("accent", 0.8))
    ball(c, (x2, y), 0.2)
    for x, u in ((x1, u1), (x2, u2)):
        if abs(u) > 1e-9:
            c.arrow((x, y + 0.45), (x + K * u, y + 0.45), color="accent", width=style.CURVE)
            c.label((x + K * u / 2, y + 0.45), f"{abs(u):g}", pos="above", gap=1.5)
    if abs(u1) < 1e-9:
        c.text(((x1 + x2) / 2, y + 0.45), "at rest", pos="above", color="mutedtext")


RB, RS = 0.28, 0.2                               # the radii of the balls in the drawing
D1, D2 = (RB + RS) * M2 / (M1 + M2), (RB + RS) * M1 / (M1 + M2)   # from the CM to the centres at contact
T = 0.6                                          # the time from (or to) the contact, in the drawing
XB, XA = 1.2, 4.84                               # the CM (dashed line) before and after


@figure("m1-07-cm-frame-collision", size=(FULL, 2.9), alt=ALT)
def cmframe(c):
    for k, (e, (a, b), kf) in enumerate(zip(ES, OUT, KF)):
        y = 2.6 - 1.3 * k
        c.label((-0.5, y), rf"e = {e:g}", pos="left")
        # the balls sit where they are a time T before and after the contact, so the CM is on the dashed line
        x1, x2 = XB - D1 - U1 * T, XB + D2 - U2 * T
        assert abs(M1 * x1 + M2 * x2 - (M1 + M2) * XB) < 1e-9
        pair(c, x1, x2, y, U1, U2)
        x1, x2 = XA - D1 + a * T, XA + D2 + b * T
        assert abs(M1 * x1 + M2 * x2 - (M1 + M2) * XA) < 1e-9
        pair(c, x1, x2, y, a, b)
        for x in (XB, XA):
            c.segment((x, y - 0.3), (x, y + 0.3), color="muted", width=style.CONSTR, dash="dashed")
        x = 7.6
        h = 0.25 * kf
        if h > 0:
            c.polygon([(x, y - 0.3), (x + h, y - 0.3), (x + h, y + 0.05), (x, y + 0.05)], fill=tint("accent", 0.35),
                      color="accent", width=style.CTRL)
        c.label((x + h, y - 0.12), rf"{('3.0', '0.75', '0')[k]}\ \mathrm{{J}}", pos="right", gap=2)
        c.segment((x, y - 0.4), (x, y + 0.15), color="ink", width=style.AXIS)
    c.text((XB, 3.55), "before", pos="center")
    c.text((XA, 3.55), "after", pos="center")
    c.label((7.9, 3.55), r"K_\text{rel}\ \text{after}", pos="center")
    c.text((3.0, -0.65), r"$v$ in m/s", pos="center", color="mutedtext")
