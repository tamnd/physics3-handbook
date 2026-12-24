"""A1, Chapter 12, fig:bbg-density-a. The densities of radiation, matter and dark energy against the scale factor a,
on log scales, a from 1e-6 to 10, each in units of the critical density today (the total today): radiation
Omega_r a^-4, matter Omega_m a^-3 and the cosmological constant Omega_Lambda, with the parameters of Planck 2018
(planck2020; Omega_r = 9.1e-5 for photons and massless neutrinos, Omega_m = 0.315, Omega_Lambda = 0.685; see
_a1_12.py). The dotted line at a = 1 is today.

Numbers checked below: radiation and matter are equal at a = Omega_r / Omega_m = 2.89e-4, z = 3460 with these
rounded numbers; Planck 2018 gives z_eq = 3387 +- 21 (planck2020, Table 2), and the label says "about 3400". Matter
and dark energy are equal at a = (Omega_m / Omega_Lambda)^(1/3) = 0.772 (z = 0.30). At a = 1e-6 the radiation is
289 times the matter.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

import _a1_12 as s

A_EQ = s.a_equality()
Z_EQ = 1 / A_EQ - 1
assert abs(A_EQ - 2.889e-4) < 1e-6 and 3400 < Z_EQ < 3500, (A_EQ, Z_EQ)
A_ML = (s.OMEGA_M / s.OMEGA_L) ** (1 / 3)
assert abs(A_ML - 0.772) < 1e-3, A_ML
assert abs((s.OMEGA_R * 1e24) / (s.OMEGA_M * 1e18) - 288.9) < 0.1


def rad(x: float) -> float:
    return math.log10(s.OMEGA_R) - 4 * x


def mat(x: float) -> float:
    return math.log10(s.OMEGA_M) - 3 * x


LAM = math.log10(s.OMEGA_L)
XR, YR = (-6.0, 1.0), (-9.0, 21.0)
XE = math.log10(A_EQ)

ALT = ("A graph on log scales of density, in units of the total density today, against the scale factor from a "
       "millionth to 10. Three straight lines: radiation falls steeply, as the fourth power of the scale factor; "
       "matter falls less steeply, as the cube; dark energy is a flat line. The radiation line starts highest at "
       "the left and crosses the matter line at a scale factor of about 3 ten-thousandths, marked by a dashed line "
       "as the equality of matter and radiation, at a redshift of about 3400. Matter then stays on top until shortly "
       "before today, at a scale factor of 1, marked by a dotted line, where dark energy takes over.")


@figure("a1-12-density-a", size=(WIDE, 2.9), aspect="auto", alt=ALT)
def density(c):
    f = ph.Frame(c, XR, YR, box=(0, 0, 7.0, 4.4))
    f.axes("a", "", xticks=list(range(-6, 2)),
           xticklabels=[r"10^{-6}", r"10^{-5}", r"10^{-4}", r"10^{-3}", r"10^{-2}", "0.1", "1", "10"],
           yticks=[-5, 0, 5, 10, 15, 20], yticklabels=[r"10^{-5}", "1", r"10^{5}", r"10^{10}", r"10^{15}",
                                                       r"10^{20}"])
    c.text(f(XR[0], YR[1]) + (0.15, 0.32), "density / total today", pos="right", size="footnotesize")
    for d in range(-6, 1):
        for m in range(2, 10):
            c.tick(f(d + math.log10(m), YR[0]), (0, 1), length=1.8)
    c.path([f(XE, YR[0]), f(XE, YR[1])], color="muted", width=style.CTRL, dash="dashed")
    c.path([f(0, YR[0]), f(0, YR[1])], color="muted", width=style.CTRL, dash="dotted")
    assert YR[0] < rad(XR[1]) and rad(XR[0]) < YR[1]
    f.curve(rad, XR[0], XR[1], color="series1", n=2)
    f.curve(mat, XR[0], XR[1], color="series2", n=2)
    f.curve(lambda x: LAM, XR[0], XR[1], color="series3", n=2)
    f.point(XE, rad(XE), color="ink")
    c.text(f(-5.3, rad(-5.3)) + (0.12, 0.42), "radiation", pos="right", color="series1", size="footnotesize")
    c.label(f(-5.3, rad(-5.3)) + (0.12, 0.05), r"\propto a^{-4}", pos="right", color="series1", size="footnotesize")
    c.text(f(-2.2, mat(-2.2)) + (0.12, 0.42), "matter", pos="right", color="series2", size="footnotesize")
    c.label(f(-2.2, mat(-2.2)) + (0.12, 0.05), r"\propto a^{-3}", pos="right", color="series2", size="footnotesize")
    c.text(f(-5.95, LAM) + (0, 0.05), "dark energy", pos="above right", color="series3", size="footnotesize")
    c.text(f(XE, YR[0] + 3.0) + (0.08, 0), "matter = radiation", pos="right", size="footnotesize")
    c.label(f(XE, YR[0] + 1.4) + (0.08, 0), r"z\approx 3400", pos="right", size="footnotesize")
    c.text(f(0, YR[1] - 1.5) + (-0.08, 0), "today", pos="left", size="footnotesize")
