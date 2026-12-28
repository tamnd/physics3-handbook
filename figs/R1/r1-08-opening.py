"""R1, Chapter 8, fig:emc-opening. The Sun loses mass as it shines.

(a) The Sun, the Earth at 1 au, and the sphere of radius 1 au that catches all the light of the Sun. With the flux
1361 W/m^2 at the Earth [kopp2011], L = 4 pi (1.496e11 m)^2 x 1361 W/m^2 = 3.83e26 W, close to the nominal
3.828e26 W [prsa2016]. Not to scale.
(b) The mass that the Sun has given off as light since it formed, at the luminosity of today: L/c^2 = 4.259e9 kg/s,
which over 4.57 billion years is 6.14e26 kg, or 103 masses of the Earth (ex:emc-sun).
"""

import math

from phb.figlib import FULL, figure, style

C = 299_792_458.0
AU = 1.495978707e11
S_EARTH = 1361.0
L_NOM = 3.828e26
YEAR = 365.25 * 86400
M_EARTH = 5.972e24
AGE = 4.57

L_SPHERE = 4 * math.pi * AU ** 2 * S_EARTH
assert round(L_SPHERE / 1e26, 2) == 3.83
RATE = L_NOM / C ** 2
assert round(RATE / 1e9, 3) == 4.259


def lost(t_gyr: float) -> float:
    """The mass given off as light in t_gyr billion years at today's luminosity, in masses of the Earth."""
    return RATE * t_gyr * 1e9 * YEAR / M_EARTH


assert round(lost(AGE)) == 103
Y_UNIT = 25.0

ALT = ("Two panels. In the first, a filled circle for the Sun sends short arrows of light outward. A dashed circle "
       "around it, labelled 1 au, passes through a small dot for the Earth, where 1361 watts per square metre "
       "arrive. Below, the Sun sends out 3.83 times 10 to the 26 watts. In the second, a graph of the mass given "
       "off as light, in masses of the Earth, against the time since the Sun formed, in billions of years. A "
       "straight line rises from zero to 103 masses of the Earth at 4.57 billion years.")


@figure("r1-08-opening", size=(FULL, 2.9), panels=2, share=False, alt=ALT)
def opening(a, b):
    # (a) the Sun, its rays, the sphere of 1 au and the Earth
    a.view(-1.3, 2.05, -1.45, 1.3)
    a.circle((0.0, 0.0), 1.0, color="ink", width=style.CTRL, dash="dashed")
    a.circle((0.0, 0.0), 0.28, color="accent", width=style.VECTOR, fill="accent")
    for k in range(8):
        t = math.radians(22.5 + 45 * k)
        a.path([(0.38 * math.cos(t), 0.38 * math.sin(t)), (0.66 * math.cos(t), 0.66 * math.sin(t))],
               color="accent", width=style.VECTOR, arrow="->")
    a.point((1.0, 0.0), color="ink", r=2.6)
    a.text((1.0, 0.0), "Earth", pos="above right", gap=4)
    a.label((1.0, 0.0), "1361\\ \\mathrm{W/m^2}", pos="below right", gap=4)
    a.path([(0.0, 0.0), (-0.7071, 0.7071)], color="ink", width=style.CTRL)
    a.text((-0.62, 0.62), "1 au", pos="above right", gap=3)
    a.text((0.0, -1.0), "$L = 3.83 \\times 10^{26}$ W", pos="below", gap=4)
    a.caption = "the light of the Sun"
    # (b) the mass given off as light, against the time; one unit up is 25 masses of the Earth, so that the
    # panel keeps the equal scale that the circles of (a) need
    b.view(-0.75, 5.35, -0.88, 5.12)
    b.path([(0.0, 0.0), (5.0, 0.0)], color="ink", width=style.AXIS, arrow="->")
    b.path([(0.0, 0.0), (0.0, 4.8)], color="ink", width=style.AXIS, arrow="->")
    for t in (1, 2, 3, 4):
        b.tick((t, 0.0), (0, 1))
        b.label((t, 0.0), f"{t}", pos="below", size="footnotesize", gap=2.6, tick=True)
    for m in (25, 50, 75, 100):
        b.tick((0.0, m / Y_UNIT), (1, 0))
        b.label((0.0, m / Y_UNIT), f"{m}", pos="left", size="footnotesize", gap=2.6, tick=True)
    b.label((0.0, 0.0), "0", pos="below left", size="footnotesize", gap=2.6, tick=True)
    top = (AGE, lost(AGE) / Y_UNIT)
    b.curve([(0.0, 0.0), top], color="accent")
    b.point(top, color="accent", r=2.2)
    b.label(top, "103", pos="left", color="accent", gap=4)
    b.text((5.0, 0.0), "time (billion years)", pos="above left", gap=4)
    b.text((0.0, 4.8), "mass lost (masses of the Earth)", pos="right", gap=5)
    b.caption = "the mass given off as light"
