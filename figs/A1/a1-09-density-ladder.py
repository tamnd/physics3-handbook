"""A1, Chapter 9, fig:die-density-ladder. The density of six things on one log scale, from water to a neutron star.

- Water: 1000 kg/m^3.
- The Sun on average: M_sun / (4/3 pi R_sun^3) = 1410 kg/m^3 with the nominal values (prsa2016), as in
  ex:str-density.
- The centre of the Sun: 1.508e5 kg/m^3, the innermost row of the standard solar model B16-GS98 (vinyoles2017;
  data/A1/ssm-profile).
- A white dwarf, Sirius B: 1.018 solar masses in 0.008098 solar radii (bond2017) give 2.70e9 kg/m^3 on average.
- An atomic nucleus: one atomic mass unit in a sphere of radius r0 = 1.2 fm, the radius of a nucleus being
  r0 A^(1/3) (krane1988): m_u / (4/3 pi r0^3) = 2.29e17 kg/m^3, the same for all nuclei.
- A neutron star of 1.4 solar masses and radius 12 km: 3.85e17 kg/m^3 on average, 1.4e8 times the white dwarf.

The program computes each value and checks it.
"""

import math
import os

from phb.figlib import figure, style

from _a1_09 import DATA, M_SUN, M_U, R_SUN, SIRIUS_B, rows


def mean(m: float, r: float) -> float:
    return m / (4 / 3 * math.pi * r ** 3)


SSM = rows(os.path.join(DATA, "ssm-profile", "extract", "ssm-b16-gs98-profile.csv"))
THINGS = [   # name, density in kg/m^3, where the label goes (log10 of the density)
    ("water", 1000.0, 2.55),
    ("the Sun on average", mean(M_SUN, R_SUN), 3.6),
    ("centre of the Sun", SSM[0]["rho_kg_m3"], 5.18),
    ("white dwarf (Sirius B)", mean(SIRIUS_B["m"] * M_SUN, SIRIUS_B["r"] * R_SUN), 9.43),
    ("atomic nucleus", mean(M_U, 1.2e-15), 16.75),
    ("neutron star", mean(1.4 * M_SUN, 12e3), 18.0),
]
RHO = {n: r for n, r, _ in THINGS}
assert round(RHO["the Sun on average"]) == 1410
assert SSM[0]["r_R"] == 0.0005 and RHO["centre of the Sun"] == 1.508e5
assert round(RHO["white dwarf (Sirius B)"] / 1e9, 2) == 2.70
assert round(RHO["atomic nucleus"] / 1e17, 2) == 2.29
assert round(RHO["neutron star"] / 1e17, 2) == 3.85
assert round(RHO["neutron star"] / RHO["white dwarf (Sirius B)"] / 1e8, 1) == 1.4

ALT = ("A vertical scale of density in kilograms per cubic metre, in steps of a factor of a hundred from 100 at "
       "the bottom to 10 to the power 18 at the top. Dots on the scale, from the bottom: water at 1000, the Sun "
       "on average just above it at 1410, the centre of the Sun at 150 000, and a white dwarf, Sirius B, at 2.7 "
       "billion. Then comes a long empty stretch up to an atomic nucleus at 2.3 times 10 to the 17 and a neutron "
       "star, highlighted, at 3.9 times 10 to the 17. A double arrow beside the stretch runs from the white "
       "dwarf to the neutron star and is marked times 1.4 times 10 to the 8.")

LO, HI, K = 2.0, 18.0, 0.42      # the range of the scale (log10 of kg/m^3) and its length per power of ten


@figure("a1-09-density-ladder", size=(3.2, 3.3), alt=ALT)
def density_ladder(c):
    def y(lg: float) -> float:
        return (lg - LO) * K

    c.path([(0, y(LO)), (0, y(HI) + 0.35)], color="ink", width=style.AXIS, arrow="->")
    for k in range(2, 19, 2):
        c.tick((0, y(k)), (1, 0))
        c.label((0, y(k)), f"10^{{{k}}}", pos="left", size="footnotesize", gap=2.6, tick=True)
    c.label((0, y(HI) + 0.35), r"\rho\ (\mathrm{kg/m^3})", pos="right", gap=4)
    for name, rho, at in THINGS:
        lg = math.log10(rho)
        colour = "accent" if name == "neutron star" else "ink"
        c.path([(0, y(lg)), (0.45, y(lg)), (0.85, y(at))], color="muted", width=style.CONSTR)
        c.point((0, y(lg)), color=colour, r=1.8)
        c.text((0.85, y(at)), name, pos="right", gap=2, color=colour)
    lo, hi = math.log10(RHO["white dwarf (Sirius B)"]), math.log10(RHO["neutron star"])
    c.path([(1.6, y(lo) + 0.25), (1.6, y(hi) - 0.55)], color="ink", width=style.CTRL, arrow="<->")
    c.label((1.6, y((lo + hi) / 2)), r"\times 1.4 \times 10^{8}", pos="right", gap=3)
