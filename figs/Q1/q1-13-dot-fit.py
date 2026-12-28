"""Q1, Chapter 13, fig:sch-dot-fit. The first absorption peak of CdSe dots against their diameter D. Solid: the fit
of Yu et al. (2003), eq:sch-yu, data/Q1/yu2003-cdse, drawn as (D(lambda), lambda) for lambda from 470 to 640 nm.
Dashed: the sphere model of Brus (1984), E = E_g + hbar^2 pi^2/(2 R^2) (1/m_e* + 1/m_h*) - 1.786 e^2/(4 pi eps0 eps_r R)
with R = D/2, E_g = 1.74 eV, m_e* = 0.13 m_e, m_h* = 0.45 m_e and eps_r = 10.6, and lambda = hc/E. Dotted: the edge
of a large crystal, hc/E_g = 713 nm. The program checks D(470) = 2.10, D(630) = 6.23, the model at 2.1 and 6.2 nm
(254 and 605 nm) and the edge.
"""

import math

from _q1_01 import H
from _q1_07 import rows

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("A graph of the wavelength of the first absorption peak in nanometres, from 200 to 750, against the diameter "
       "of the dot in nanometres, from 2 to 7. A solid curve from the fit of Yu rises from 470 at 2.1 to 630 at 6.2 "
       "and then flattens. A dashed curve for the sphere model rises steeply from 254 at 2.1 to 605 at 6.2. A dotted "
       "horizontal line at 713 marks the gap of the large crystal.")

HBAR = H / (2 * math.pi)
ME, EV, C, KE = 9.1093837015e-31, 1.602176634e-19, 299792458.0, 8.9875517923e9
COEF = {int(r["power"]): float(r["coefficient"]) for r in rows("yu2003-cdse", "coefficients")}
EG, MEF, MHF, ER = 1.74, 0.13, 0.45, 10.6


def yu(lam):
    return sum(c * lam ** p for p, c in COEF.items())


def brus(D):
    R = D / 2 * 1e-9
    E = EG + HBAR ** 2 * math.pi ** 2 / (2 * R * R * ME) * (1 / MEF + 1 / MHF) / EV - 1.786 * KE * EV / (ER * R)
    return H * C / (E * EV) * 1e9


EDGE = H * C / (EG * EV) * 1e9
assert f"{yu(470):.2f}" == "2.10" and f"{yu(630):.2f}" == "6.23" and f"{yu(550):.2f}" == "3.04"
assert f"{brus(2.1):.0f}" == "254" and f"{brus(6.2):.0f}" == "605" and f"{EDGE:.0f}" == "713"
LAMS = [470 + i * 0.5 for i in range(341)]
assert all(yu(b) > yu(a) for a, b in zip(LAMS, LAMS[1:]))


@figure("q1-13-dot-fit", size=(WIDE, 2.8), alt=ALT)
def dot_fit(c):
    g = ph.Frame(c, (1.6, 7.4), (200, 750), box=(0, 0, 3.0, 2.3))
    g.axes("D", r"\lambda", "nm", "nm", xticks=(2, 3, 4, 5, 6, 7), yticks=(200, 300, 400, 500, 600, 700),
           grid=False, yat=1.6)
    g.curve(lambda D: EDGE, 1.6, 7.4, color="muted", width=style.VECTOR, dash="dotted", n=2)
    g.curve(([yu(lam) for lam in LAMS], LAMS), color="accent", width=style.CURVE)
    g.curve(brus, 2.1, yu(640), color="ink", width=style.VECTOR, dash="dashed", n=200)
    c.label(g(7.4, EDGE), r"713\ \mathrm{nm}", pos="below left", size="footnotesize", gap=2)
