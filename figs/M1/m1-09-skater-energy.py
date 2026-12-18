"""M1, Chapter 9, fig:skater-energy. At fixed L = 33.0 kg m^2/s, omega = L / I and K = L^2 / (2 I) against I. The
skater goes from I1 = 3.5 to I2 = 1.2 kg m^2: omega from 9.42 to 27.5 rad/s, K from 155 J to 453 J, and her
muscles do W = 298 J (ex:skater-energy)."""

from phb.figlib import FULL, figure, style

from _m1_09 import SK_I1, SK_I2, SK_L, Frame

K1, K2 = SK_L ** 2 / (2 * SK_I1), SK_L ** 2 / (2 * SK_I2)
assert (round(K1), round(K2), round(K2 - K1)) == (155, 453, 298)

ALT = ("Two graphs against the moment of inertia, 0.5 to 4 kilogram square metres, at a fixed angular momentum. "
       "Left: the angular velocity L over I falls along a curve; the points at 3.5 and 1.2 are marked at 9.4 and "
       "27.5 radians per second. Right: the kinetic energy L squared over 2 I falls along a similar curve; the "
       "points are marked at 155 and 453 joules, and a brace between them is labelled W = 298 J.")


@figure("m1-09-skater-energy", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def energy(a, b):
    f = Frame(a, (0, 4), (0, 40), (0, 0, 4.0, 3.0))
    f.axes(xlabel=r"I\ (\mathrm{kg\,m^2})", ylabel=r"\omega\ (\mathrm{rad/s})", xticks=[0, 1, 2, 3, 4],
           yticks=[0, 10, 20, 30, 40])
    a.curve(f.fn(lambda i: SK_L / i, SK_L / 40, 4.0), color="accent")
    for i, lab in ((SK_I1, "9.4"), (SK_I2, "27.5")):
        a.point(f(i, SK_L / i), r=2.4)
        a.helper(f(i, 0), f(i, SK_L / i))
        a.label(f(i, SK_L / i), lab, pos="above right", size="footnotesize")
    a.caption = r"$\omega = L/I$"
    g = Frame(b, (0, 4), (0, 600), (0, 0, 4.0, 3.0))
    g.axes(xlabel=r"I\ (\mathrm{kg\,m^2})", ylabel=r"K\ (\mathrm{J})", xticks=[0, 1, 2, 3, 4],
           yticks=[0, 200, 400, 600])
    b.curve(g.fn(lambda i: SK_L ** 2 / (2 * i), SK_L ** 2 / 1200, 4.0), color="accent")
    for i, k, lab in ((SK_I1, K1, "155"), (SK_I2, K2, "453")):
        b.point(g(i, k), r=2.4)
        b.helper(g(i, 0), g(i, k))
        b.label(g(i, k), lab, pos="above right", size="footnotesize")
    b.helper(g(SK_I1, K1), g(4.25, K1))
    b.helper(g(SK_I2, K2), g(4.25, K2))
    b.brace(g(4.25, K2), g(4.25, K1), r"W = 298\ \mathrm{J}")
    b.caption = r"$K = L^2/(2I)$"
