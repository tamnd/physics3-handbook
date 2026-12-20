"""M1, Chapter 11, fig:earth-moon-pair. The misconception mis:earth-pulls-moon-harder drawn wrong and right. (a) Wrong:
the pull of the Earth on the Moon drawn larger than the pull of the Moon on the Earth. (b) Right: the two pulls are an
interaction pair with the same size, F = G M_E m_M / r^2 = 1.98e20 N for the mean distance 3.844e8 m. The same force
gives the Moon the acceleration GM_E / r^2 = 2.70e-3 m/s^2 and the Earth GM_M / r^2 = 3.32e-5 m/s^2, 81 times less.
The sizes of the Earth and the Moon are to scale; the distance is not."""

from _m1_11 import G, GM_E, GM_MOON, MASS_RATIO, R_MEAN, R_MOON, R_MOON_ORBIT, earth, force

from phb.figlib import FULL, figure

FORCE = GM_E * GM_MOON / (G * R_MOON_ORBIT ** 2)
A_MOON = GM_E / R_MOON_ORBIT ** 2
A_EARTH = GM_MOON / R_MOON_ORBIT ** 2
assert round(MASS_RATIO) == 81 and abs(A_MOON / A_EARTH - MASS_RATIO) < 0.01
assert f"{FORCE:.2e}" == "1.98e+20" and f"{A_MOON:.2e}" == "2.70e-03" and f"{A_EARTH:.2e}" == "3.32e-05"

RE = 0.42                      # the radius of the Earth in the drawing
RM = RE * R_MOON / R_MEAN      # the radius of the Moon, to scale with the Earth
assert f"{R_MOON / R_MEAN:.2f}" == "0.27"
X = 4.3                        # the distance in the drawing, not to scale

ALT = ("Two rows, each with the Earth on the left and the smaller Moon on the right. (a) Wrong: a long arrow on the "
       "Moon toward the Earth and a short arrow on the Earth toward the Moon. (b) Right: the two arrows F have the "
       "same length. Under the Moon its acceleration is 2.70 times 10 to the minus 3 metres per second squared, "
       "and under the Earth 3.32 times 10 to the minus 5, 81 times less.")


def bodies(c):
    earth(c, (0, 0), RE, label=r"M_\oplus")
    earth(c, (X, 0), RM)
    c.label((X, RM), r"m_\text{M}", pos="above", size="small", gap=3)


@figure("m1-11-earth-moon-pair", size=(FULL, 2.6), panels=2, cols=1, share=True, alt=ALT)
def pair(a, b):
    # (a) the wrong picture
    bodies(a)
    a.arrow((X - RM, 0), (X - RM - 1.9, 0), color="ink", width=2.0)
    a.label((X - RM - 0.95, 0), r"F_{\oplus\,\text{on M}}", pos="above", size="small", gap=3)
    a.arrow((RE, 0), (RE + 0.35, 0), color="ink", width=2.0)
    a.label((RE + 0.35, 0), r"F_{\text{M on}\,\oplus}", pos="right", size="small", gap=3)
    a.caption = "wrong: the Earth pulls harder"
    # (b) the right picture
    bodies(b)
    force(b, (X - RM, 0), (-1.0, 0))
    force(b, (RE, 0), (1.0, 0))
    b.label((X - RM - 0.5, 0), r"F", pos="above", size="small", color="accent", gap=3)
    b.label((RE + 0.5, 0), r"F", pos="above", size="small", color="accent", gap=3)
    b.label((X, -RM), r"a_\text{M} = 2.70\times10^{-3}\ \mathrm{m/s^2}", pos="below", size="small", gap=3)
    b.label((0, -RE), r"a_\oplus = 3.32\times10^{-5}\ \mathrm{m/s^2}", pos="below", size="small", gap=3)
    b.caption = "right: equal forces, accelerations 81 to 1"
