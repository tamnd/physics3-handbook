"""M1, Chapter 11, fig:moon-test-correction. Why the Moon test agrees only to about one percent. (a) The Earth and the
Moon go around their common centre of mass C, at r m/(M + m) = 4670 km from the centre of the Earth, inside the Earth
(the mass ratio M/m = 81.30 and r = 3.844e8 m of _m1_11.py). (b) The centripetal acceleration of the Moon,
4 pi^2 r/T^2 = 2.72e-3 m/s^2 from the sidereal month, and the inverse square predictions GM/r^2 with the Earth fixed
(0.9 percent low) and G(M + m)/r^2 with the Earth free to move (1.2 percent higher, 0.3 percent above the measured
value; the pull of the Sun makes most of the rest)."""

from _m1_11 import GM_E, GM_MOON, MASS_RATIO, R_MEAN, R_MOON, R_MOON_ORBIT, Frame, ball, earth, moon_acceleration

from phb.figlib import FULL, figure, style

A_MEAS = moon_acceleration()                       # m/s^2, from the radius and the sidereal month
A_FIX = GM_E / R_MOON_ORBIT ** 2                   # m/s^2, the Earth fixed
A_FREE = (GM_E + GM_MOON) / R_MOON_ORBIT ** 2      # m/s^2, the Earth free to move
D_C = R_MOON_ORBIT / (1 + MASS_RATIO)              # m, from the centre of the Earth to the centre of mass
assert f"{A_MEAS:.3g}" == "0.00272"
assert round(100 * (A_FIX / A_MEAS - 1), 1) == -0.9
assert round(100 * (A_FREE / A_FIX - 1), 1) == 1.2 and abs(1 + 1 / MASS_RATIO - A_FREE / A_FIX) < 1e-4
assert round(100 * (A_FREE / A_MEAS - 1), 1) == 0.3
assert round(D_C / 1e3, -1) == 4670 and D_C < R_MEAN and round(R_MOON_ORBIT / R_MEAN, 1) == 60.3

ALT = ("(a) The Earth as a disc, with the common centre of mass C of the Earth and the Moon inside it, 4670 kilometres "
       "from the centre of the Earth. A dashed circle about C is the path of the centre of the Earth. The Moon is to "
       "the right, at 60.3 Earth radii, not to scale. (b) Three values of the acceleration of the Moon, in units of "
       "0.001 metres per second squared: measured from the orbit, 2.723; predicted with the Earth fixed, GM over r "
       "squared, 2.698, 0.9 percent low; predicted with the Earth free to move, G times M plus m over r squared, "
       "2.731, 1.2 percent higher and 0.3 percent above the measured value.")


@figure("m1-11-moon-test-correction", size=(FULL, 2.0), panels=2, ratios=(0.95, 1.05), share=False, alt=ALT)
def correction(a, b):
    c = D_C / R_MEAN                               # the centre of mass, in Earth radii
    earth(a, (0, 0), 1.0)
    a.circle((c, 0), c, color="muted", width=style.CTRL, dash="dashed")
    a.point((0, 0), color="ink")
    a.point((c, 0), color="accent", r=2.4)
    a.label((c, 0), "C", pos="above", color="accent", gap=4)
    xm = 3.1
    a.segment((1.0, 0), (2.2, 0), color="muted", width=style.CTRL)
    a.segment((2.5, 0), (xm - R_MOON / R_MEAN, 0), color="muted", width=style.CTRL)
    for x in (2.25, 2.4):
        a.segment((x - 0.06, -0.13), (x + 0.06, 0.13), color="muted", width=style.CTRL)
    ball(a, (xm, 0), R_MOON / R_MEAN, color="muted", k=0.5)
    a.text((xm, -R_MOON / R_MEAN), "Moon", pos="below", size="small")
    a.text((0, -1.0), "Earth", pos="below", size="small")
    a.arrow((0, -0.32), (c, -0.32), color="ink", width=style.CTRL, both=True)
    a.label((c / 2, -0.32), r"4670\ \mathrm{km}", pos="below", gap=2)
    a.label((2.4, 0.08), r"60.3\,R_\oplus", pos="above", gap=4)
    F = Frame(b, (2.68, 2.75), (0.4, 3.6), (0, 0, 2.9, 1.7))
    F.axes(xlabel=r"a / (10^{-3}\,\mathrm{m/s^2})", xticks=[2.68, 2.70, 2.72, 2.74], yticks=[], over=0.2,
           xticklabels=["2.68", "2.70", "2.72", "2.74"],
           xlabelpos="below")
    vals = [(3, A_MEAS, r"4\pi^2 r/T^2"), (2, A_FIX, r"G M/r^2"), (1, A_FREE, r"G(M + m)/r^2")]
    X = F(A_MEAS * 1e3, 0.4)[0]
    b.helper((X, 0), (X, F(0, 3.5)[1]))
    for y, v, lab in vals:
        p = F(v * 1e3, y)
        b.path([F(2.68, y), F(2.75, y)], color="light", width=style.GRID, layer=0)
        b.point(p, color="accent" if y == 3 else "ink", r=2.6)
        b.label(F(2.68, y), lab, pos="left", gap=4)
    b.text(F(A_MEAS * 1e3, 3), "measured", pos="above right", size="small", gap=4)
    b.label(F(A_FIX * 1e3, 2), r"-0.9\,\%", pos="above", size="small", gap=4)
    b.arrow(F(A_FIX * 1e3 + 0.002, 1.85), F(A_FREE * 1e3 - 0.002, 1.15), color="ink", width=style.CTRL)
    b.label(F(0.5e3 * (A_FIX + A_FREE), 1.5), r"+1.2\,\%", pos="left", size="small", gap=6)
    b.label(F(A_FREE * 1e3, 1), r"+0.3\,\%", pos="right", size="small", gap=4)
