"""M1, Chapter 6, fig:u-second-derivative. Three equilibria where U'(x0) = 0, each with the force F_x = -U'(x) on a
body a little to each side: (a) a minimum, U'' > 0, stable; (b) a maximum, U'' < 0, unstable; (c) a flat piece,
U'' = 0, neutral."""

from _m1_06 import Frame

from phb.figlib import FULL, figure, style


def well(x):
    return 0.9 * x * x


def hill(x):
    return 1.4 - 0.9 * x * x


def flat(x):
    if abs(x) <= 0.6:
        return 0.7
    s = abs(x) - 0.6
    return 0.7 + 1.6 * s * s


ALT = ("Three small graphs of potential energy side by side, each with a dot at an equilibrium where the curve is "
       "level. (a) The bottom of a valley, with U double prime greater than zero: short arrows on each side point "
       "back toward the dot; stable. (b) The top of a hill, with U double prime less than zero: the arrows point "
       "away from the dot; unstable. (c) A level piece between two rises, with U double prime equal to zero: no "
       "arrows near the dot; neutral.")


@figure("m1-06-u-second-derivative", size=(FULL, 1.9), alt=ALT)
def eq(c):
    cases = [(well, "(a)", r"U'' > 0", "stable", 1), (hill, "(b)", r"U'' < 0", "unstable", -1),
             (flat, "(c)", r"U'' = 0", "neutral", 0)]
    for i, (U, tag, cond, word, sgn) in enumerate(cases):
        x0 = 3.3 * i
        f = Frame(c, (-1.2, 1.2), (0.0, 1.6), (x0, 0.4, x0 + 2.6, 2.2))
        f.axes(xlabel="x", ylabel="U", xticks=(), yticks=(), grid=False, yat=-1.2, over=0.3)
        c.curve(f.fn(U, -1.15, 1.15), color="ink")
        c.point(f(0, U(0)))
        if sgn:
            for side in (-1, 1):
                xb = 0.55 * side
                p = f(xb, U(xb))
                p = (p[0], p[1] + 0.16)
                d = -side * sgn * 0.38
                c.arrow(p, (p[0] + d, p[1]), color="accent", width=style.CURVE)
        c.text((x0 - 0.1, 2.95), tag, pos="right")
        c.label((x0 + 1.4, 2.95), cond, pos="right", size="footnotesize")
        c.text((x0 + 1.3, 0.05), word, pos="below", size="footnotesize")
