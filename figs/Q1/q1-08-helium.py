"""Q1, Chapter 8, fig:bhr-helium. The ground state of helium as a ring of two electrons in the spirit of Bohr
(ex:bhr-helium-ring): each electron feels the charge (2 - 1/4)e and moves on the orbit n = 1 of eq:bhr-ions with
the nucleus at rest, E = -2 (1.75)^2 hcR_inf, hcR_inf = 13.605693122990 eV (CODATA 2022). Against it, the ground
state from the NIST ionization energies of He I and He II (data/Q1/nist-levels). The dashed line is the ground
state of He+, -54.418 eV.
"""

from _q1_01 import rows

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two columns of horizontal lines on an energy axis from minus 90 to 0 eV. The left column, labelled Bohr "
       "ring, has a line at minus 83.3 eV. The right column, labelled NIST, has a line at minus 79.0 eV. Both "
       "columns have a dashed line at minus 54.4 eV labelled He plus. Arrows from the lowest lines up to the dashed"
       " line are labelled 28.9 eV and 24.6 eV.")

RY = 13.605693122990
IE = {r["spectrum"]: float(r["ionization_energy_eV"]) for r in rows("nist-levels", "ionization-energies")}
HE_PLUS = -IE["He II"]
RING = -2 * 1.75 ** 2 * RY
NIST = -(IE["He I"] + IE["He II"])
assert f"{RING:.1f}" == "-83.3" and f"{NIST:.1f}" == "-79.0" and f"{HE_PLUS:.1f}" == "-54.4"
assert f"{HE_PLUS - RING:.1f}" == "28.9" and f"{HE_PLUS - NIST:.1f}" == "24.6"


@figure("q1-08-helium", size=(FULL, 2.6), alt=ALT)
def helium(c):
    g = ph.Frame(c, (0, 10), (-90, 0), box=(0, 0, 8.0, 4.0))
    c.path([g(0, -90), g(0, 0) + (0, 0.35)], color="ink", width=style.AXIS, arrow="->")
    for y in range(-90, 1, 10):
        c.tick(g(0, y), (1, 0))
        c.label(g(0, y), str(y), pos="left", size="footnotesize", gap=2.6, tick=True)
    c.label(g(0, 0) + (0, 0.35), r"E\ (\mathrm{eV})", pos="right", gap=4)
    for x0, x1, e, name in ((1.0, 4.0, RING, "Bohr ring"), (6.0, 9.0, NIST, "NIST")):
        c.segment(g(x0, e), g(x1, e), color="accent" if x0 < 5 else "ink", width=style.CURVE)
        c.segment(g(x0, HE_PLUS), g(x1, HE_PLUS), color="muted", width=style.CTRL, dash="dashed")
        c.text(g((x0 + x1) / 2, e), name, pos="below", size="footnotesize", gap=4)
        c.label(g(x0, e), f"{e:.1f}", pos="left", size="footnotesize", gap=3)
        xm = (x0 + x1) / 2
        c.arrow(g(xm, e), g(xm, HE_PLUS), color="ink", width=style.VECTOR)
        c.label(g(xm, (e + HE_PLUS) / 2), rf"{HE_PLUS - e:.1f}\ \mathrm{{eV}}", pos="right", size="footnotesize",
                gap=4)
    c.label(g(9.0, HE_PLUS), r"\mathrm{He}^+", pos="right", size="footnotesize", gap=3)
