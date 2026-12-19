"""M1, Chapter 8, fig:yo-yo-fbd. The yo-yo of ex:yo-yo: M = 0.050 kg, outer radius R = 3.0 cm, axle radius r = 0.50 cm,
taken as a uniform disc. (a) It falls as its string unwinds from the left side of the axle. (b) Its free-body diagram:
the weight Mg = 0.49 N at the centre and the tension F_T = M(g - a) = 0.46 N at the distance r from the centre. The
torque of the tension about the centre is clockwise and speeds up the turn."""

from _m1_08 import G, force, turn_arrow, wheel

from phb.figlib import WIDE, figure, style, tint

M, R, r = 0.050, 0.030, 0.005
BETA = 0.5 * R ** 2 / r ** 2           # I_cm / (M r^2) = 18
A = G / (1 + BETA)
FT = M * (G - A)
assert abs(BETA - 18) < 1e-9 and abs(A - 0.516) < 1e-3 and abs(FT - 0.4647) < 1e-3

ALT = ("(a) A yo-yo hangs from a string tied to a hatched ceiling. The string comes down to the left side of the "
       "small axle at the centre of the yo-yo. An arrow a beside it points down. (b) The free-body diagram of the "
       "yo-yo: the outline of the disc with its centre. The weight M g points down from the centre. The tension F T "
       "points up from a point on the left of the centre, at the distance r, and is a little shorter than the "
       "weight. A curved arrow shows that the yo-yo turns clockwise.")

RD, rd = 0.9, 0.2                      # the radii in the drawing (r is drawn larger than to scale)


@figure("m1-08-yo-yo-fbd", size=(WIDE, 2.3), alt=ALT)
def yoyo(c):
    o = (0.0, 0.0)
    c.segment((-1.0, 2.4), (0.6, 2.4), color="ink", width=style.VECTOR)
    for k in range(7):
        x = -0.95 + 0.22 * k
        c.segment((x, 2.4), (x + 0.15, 2.55), color="muted", width=style.CONSTR)
    wheel(c, o, RD, kind="disc")
    c.circle(o, rd, color="ink", width=style.VECTOR, fill=tint("muted", 0.6))
    c.segment((-rd, 2.4), (-rd, 0.0), color="ink", width=style.CTRL)
    c.arrow((1.25, 0.4), (1.25, -0.4), color="ink", width=style.VECTOR, label="a", pos="right")
    c.text((-1.3, 2.7), "(a)", pos="right")
    o2 = (3.3, 0.3)
    c.circle(o2, RD, color="ink", width=style.CONSTR, dash="dashed")
    c.circle(o2, rd, color="ink", width=style.CONSTR)
    c.point(o2, r=1.4)
    k = 3.2                             # drawing units per newton
    force(c, o2, (0, -k * M * G), r"M\mathbf{g}", pos="right")
    p = (o2[0] - rd, o2[1])
    force(c, p, (0, k * FT), r"\mathbf{F}_T", pos="left")
    c.brace((o2[0], o2[1] - 0.08), (o2[0] - rd, o2[1] - 0.08), "r", amplitude=3)
    turn_arrow(c, o2, RD + 0.25, 60, -20, color="ink", width=style.VECTOR, label=r"\alpha", pos="right", at=1.0)
    c.text((2.0, 2.7), "(b)", pos="right")
