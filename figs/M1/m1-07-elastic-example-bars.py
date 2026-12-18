"""M1, Chapter 7, fig:elastic-example-bars. ex:elastic-two-carts: m1 = 2.0 kg at 3.0 m/s on m2 = 1.0 kg at rest gives
1.0 and 4.0 m/s. Stacked bars: p before 6 + 0, after 2 + 4 (kg m/s); K before 9 + 0, after 1 + 8 (J)."""

from phb.figlib import FULL, figure, style, tint

M1, M2 = 2.0, 1.0
VI, VF = (3.0, 0.0), (1.0, 4.0)
PI = (M1 * VI[0], M2 * VI[1])
PF = (M1 * VF[0], M2 * VF[1])
KI = (0.5 * M1 * VI[0] ** 2, 0.5 * M2 * VI[1] ** 2)
KF = (0.5 * M1 * VF[0] ** 2, 0.5 * M2 * VF[1] ** 2)
assert PI == (6.0, 0.0) and PF == (2.0, 4.0) and KI == (9.0, 0.0) and KF == (1.0, 8.0)

ALT = ("Two pairs of stacked bars. Left, momentum in kilogram metres per second: before, 6.0 all from cart 1; after, "
       "2.0 from cart 1 and 4.0 from cart 2, the same total. Right, kinetic energy in joules: before, 9.0 all from "
       "cart 1; after, 1.0 from cart 1 and 8.0 from cart 2, the same total. A dashed line marks each total.")


def stack(c, x, parts, scale, w=0.7):
    y = 0.0
    for v, col in zip(parts, ("series1", "series2")):
        if v > 0:
            c.polygon([(x, y), (x + w, y), (x + w, y + scale * v), (x, y + scale * v)], fill=tint(col, 0.55), color=col,
                      width=style.CTRL)
            c.label((x + w / 2, y + scale * v / 2), f"{v:.1f}", pos="center")
        y += scale * v
    return y


@figure("m1-07-elastic-example-bars", size=(FULL, 2.3), alt=ALT)
def bars(c):
    s = 0.36
    for x0, (a, b), unit, name in ((0.0, (PI, PF), r"p\ (\mathrm{kg\,m/s})", "momentum"),
                                   (4.2, (KI, KF), r"K\ (\mathrm{J})", "kinetic energy")):
        top = stack(c, x0, a, s)
        stack(c, x0 + 1.3, b, s)
        c.segment((x0 - 0.2, 0), (x0 + 2.2, 0), color="ink", width=style.AXIS)
        c.segment((x0 - 0.1, top), (x0 + 2.1, top), color="muted", width=style.CONSTR, dash="dashed")
        c.text((x0 + 0.35, 0), "before", pos="below")
        c.text((x0 + 1.65, 0), "after", pos="below")
        c.label((x0 + 1.0, 3.6), unit, pos="above")
    for k, (col, name) in enumerate((("series1", r"\text{cart }1"), ("series2", r"\text{cart }2"))):
        y = 2.2 - 0.6 * k
        c.polygon([(2.75, y), (3.05, y), (3.05, y + 0.3), (2.75, y + 0.3)], fill=tint(col, 0.55), color=col,
                  width=style.CTRL)
        c.label((3.05, y + 0.15), name, pos="right", gap=2)
