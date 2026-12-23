"""A1, Chapter 9, fig:die-rs-mass. The Schwarzschild radius R_S = 2GM/c^2 against the mass, on log scales, with the
true radius of three bodies.

The line is R_S = 2GM/c^2, with GM_sun = 1.3271244e20 m^3/s^2 (prsa2016) and c = 299 792 458 m/s: 2953 m for each
solar mass. The filled dots sit on it at the masses of
- the Earth: GM = 3.986004418e14 m^3/s^2 (the IERS value; 3.0e-6 solar masses), R_S = 8.87 mm;
- the Sun: R_S = 2.95 km;
- Sgr A*, the black hole at the centre of the Milky Way: 4.30e6 solar masses from the orbits of the stars around it
  (gravity2022), R_S = 1.27e10 m, 0.085 au;
- M87*, the black hole in the galaxy M87: 6.5e9 solar masses (eht2019), R_S = 1.92e13 m, 128 au.
The hollow dots are the true mean radii: the Earth 6371 km, the Sun 6.957e8 m (prsa2016), and a neutron star of 1.4
solar masses with a radius of 12 km (riley2019, miller2019 find 12 to 13 km). A thin line joins each to its R_S: the
Earth is 7e8 times its R_S, the Sun 2.4e5 times, the neutron star only 2.9 times. The program checks these numbers.
"""

import math

from phb.figlib import figure, style
from phb.figlib import physics as ph

from _a1_09 import C, GM_SUN, R_EARTH, R_SUN

GM_EARTH = 3.986004418e14        # m^3/s^2


def rs(m: float) -> float:
    """The Schwarzschild radius in metres of the mass m in solar masses."""
    return 2 * GM_SUN * m / C ** 2


M_EARTH = GM_EARTH / GM_SUN      # solar masses
ON = [("Earth", M_EARTH), ("Sun", 1.0), ("Sgr A*", 4.30e6), ("M87*", 6.5e9)]
TRUE = [("Earth", M_EARTH, R_EARTH), ("Sun", 1.0, R_SUN), ("neutron star", 1.4, 12e3)]
assert round(rs(M_EARTH) * 1e3, 2) == 8.87 and round(rs(1.0)) == 2953
assert round(rs(4.30e6) / 1e10, 2) == 1.27 and round(rs(6.5e9) / 1e13, 2) == 1.92
assert round(R_EARTH / rs(M_EARTH) / 1e8) == 7 and round(R_SUN / rs(1.0) / 1e5, 1) == 2.4
assert round(12e3 / rs(1.4), 1) == 2.9

ALT = ("A log-log plot of radius in metres, from a thousandth of a metre to 10 to the 14, against mass in solar "
       "masses, from a millionth to 10 to the 11. A straight line rising to the right is the Schwarzschild radius. "
       "Filled dots on it mark the Earth at 9 millimetres, the Sun at 3 kilometres, Sgr A* at about 10 to the 10 "
       "metres and M87* at about 2 times 10 to the 13 metres. Hollow dots above the line mark the true radii of the "
       "Earth and the Sun, far above their Schwarzschild radii, and of a neutron star of 1.4 solar masses, 12 "
       "kilometres, only a little above the line. Thin vertical lines join each true radius to the line.")

LM, LR = (-6.0, 11.0), (-3.0, 14.0)


@figure("a1-09-rs-mass", size=(4.25, 3.3), aspect="auto", alt=ALT)
def rs_mass(c):
    f = ph.Frame(c, LM, LR, box=(0, 0, 6.4, 5.0))
    f.axes(r"M / M_\odot", r"R\ (\mathrm{m})", xticks=list(range(-6, 11, 2)),
           xticklabels=[f"10^{{{k}}}" if k not in (0,) else "1" for k in range(-6, 11, 2)],
           yticks=list(range(-2, 15, 2)), yticklabels=[f"10^{{{k}}}" if k else "1" for k in range(-2, 15, 2)],
           grid=False, over=(0.2, 0.15))
    f.curve(lambda lm: math.log10(rs(10 ** lm)), LM[0], LM[1], color="accent", width=style.CURVE, n=2)
    c.label(f(8.4, math.log10(rs(10 ** 8.4))), r"R_\mathrm{S} = 2GM/c^2", pos="below right", gap=4,
            color="accent")
    for name, m, r in TRUE:
        p, q = f(math.log10(m), math.log10(rs(m))), f(math.log10(m), math.log10(r))
        c.path([p, q], color="muted", width=style.CONSTR)
        c.point(q, color="ink", hollow=True, r=2.0)
    for name, m in ON:
        c.point(f(math.log10(m), math.log10(rs(m))), color="ink", r=2.0)
    at = {n: f(math.log10(m), math.log10(r)) for n, m, r in TRUE}
    c.text(at["Earth"], "Earth", pos="right", gap=4)
    c.text(at["Sun"], "Sun", pos="right", gap=4)
    c.text(at["neutron star"], "neutron star", pos="above left", gap=3)
    for name in ("Sgr A*", "M87*"):
        m = dict(ON)[name]
        c.text(f(math.log10(m), math.log10(rs(m))), name, pos="above left", gap=3)
    c.point(f(-5.5, 13.0), color="ink", r=2.0)
    c.text(f(-5.5, 13.0), "Schwarzschild radius", pos="right", gap=5)
    c.point(f(-5.5, 12.0), color="ink", hollow=True, r=2.0)
    c.text(f(-5.5, 12.0), "true radius", pos="right", gap=5)
