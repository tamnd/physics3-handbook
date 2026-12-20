"""M1, Chapter 11, fig:moon-test-numbers. The Moon test with today's numbers, the distances drawn to scale: the
acceleration of free fall at the ground, g = 9.81 m/s^2, and the centripetal acceleration of the Moon, 2.72e-3 m/s^2,
from r = 384 400 km and T = 27.32 d. Their ratio, 3600, is close to the square of r/R = 60.3, 3640."""

from _m1_11 import G_SURF, R_MEAN, R_MOON, R_MOON_ORBIT, ball, earth, moon_acceleration

from phb.figlib import FULL, figure, style

A_MOON = moon_acceleration()
RATIO = R_MOON_ORBIT / R_MEAN
assert f"{A_MOON:.3g}" == "0.00272" and f"{RATIO:.3g}" == "60.3"
assert round(G_SURF / A_MOON, -2) == 3600 and round(RATIO ** 2, -1) == 3640

ALT = ("The Earth and the Moon drawn to scale on one line: the Moon is 60.3 Earth radii from the centre of the Earth. "
       "At the ground the acceleration of free fall is 9.81 metres per second squared. At the Moon the centripetal "
       "acceleration is 0.00272 metres per second squared. The ratio of the two accelerations is about 3600, and "
       "the square of the ratio of the distances is about 3640.")

S = 0.075          # drawing units per Earth radius


@figure("m1-11-moon-test-numbers", size=(FULL, 1.9), alt=ALT)
def numbers(c):
    E, M = (0.0, 0.0), (RATIO * S, 0.0)
    c.segment(E, M, color="muted", width=style.CONSTR)
    earth(c, E, S)
    ball(c, M, R_MOON / R_MEAN * S, color="muted", k=0.4)
    for x in range(10, 61, 10):
        c.tick((x * S, 0), (0, 1), length=2.5, color="muted")
    c.label((30 * S, 0), r"r = 60.3\,R", pos="below", gap=5)
    c.label((-S, 0), r"\text{Earth, radius } R", pos="below right", gap=8)
    c.text((M[0] + 0.03, 0), "Moon", pos="below left", size="small", gap=8)
    # both accelerations point to the centre of the Earth: down onto the Earth at the ground, along the line at the Moon
    c.arrow((0, 0.8), (0, S + 0.03), color="accent", width=style.CURVE)
    c.label((0, 0.8), r"g = 9.81\ \mathrm{m/s^2}", pos="above", color="accent")
    c.arrow((M[0] - 0.04, 0), (M[0] - 0.7, 0), color="accent", width=style.CURVE)
    c.label((M[0], 0.07), r"a = 4\pi^2 r/T^2 = 2.72\times 10^{-3}\ \mathrm{m/s^2}", pos="above left", color="accent")
    c.label((30 * S, 0.7), r"\frac{g}{a} = 3600 \qquad \left(\frac{r}{R}\right)^2 = 3640", pos="center")
