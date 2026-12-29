"""R1, Chapter 9, fig:cld-threshold. The energy E_cm in the centre-of-momentum frame against the kinetic energy K of
each proton beam, both on logarithmic axes (eq:cld-ecm), with m_p c^2 = 0.938272 GeV.

- A collider of two equal beams: E_cm = 2 (K + m_p c^2).
- A beam on protons at rest: E_cm = sqrt(2 (m_p c^2)^2 + 2 (K + m_p c^2) m_p c^2).
- The dashed line: 4 m_p c^2 = 3.753 GeV, the threshold of p + p -> p + p + p + pbar. The collider reaches it at
  K = 0.938 GeV, the fixed target at K = 6 m_p c^2 = 5.630 GeV (ex:cld-antiproton).
- The Bevatron at K = 6.2 GeV on a fixed target: E_cm = 3.893 GeV [chamberlain1955].
- The Large Hadron Collider of 2011, two beams of 3.5 TeV: E_cm = 7 TeV [mccauley2017].
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

MP = 0.938272                     # GeV [navas2024]


def collider(k):
    return 2 * (k + MP)


def fixed(k):
    return math.sqrt(2 * MP * MP + 2 * (k + MP) * MP)


assert abs(fixed(6 * MP) - 4 * MP) < 1e-12 and abs(collider(MP) - 4 * MP) < 1e-12
assert round(fixed(6.2), 3) == 3.893 and collider(3500 - MP) == 7000

X0, X1, Y0, Y1 = -1.0, 4.0, 0.0, 4.3
ALT = ("A graph with the kinetic energy of each proton beam across, from 0.1 GeV to 10 thousand GeV, and the "
       "energy in the centre-of-momentum frame up, from 1 to 20 thousand GeV, both on logarithmic scales. Two "
       "rising lines start together near 2 GeV. The upper line, for a collider, climbs steeply and reaches 7 "
       "thousand GeV at a dot for the Large Hadron Collider in 2011, at 3.5 thousand GeV. The lower line, for a beam "
       "on a target at rest, climbs at half the slope and reaches only about 80 GeV at the right end. A dashed "
       "horizontal line at 3.75 GeV, the threshold of the antiproton, meets the upper line near 0.94 GeV and the "
       "lower line near 5.6 GeV. A dot on the lower line at 6.2 GeV marks the Bevatron, just above the dashed line.")


@figure("r1-09-threshold", size=(FULL, 2.9), aspect="auto", alt=ALT)
def threshold(c):
    f = ph.Frame(c, (X0, X1), (Y0, Y1), box=(0.0, 0.0, 4.2, 2.3))
    f.axes(r"K", r"E_\mathrm{cm}", xunit="GeV", yunit="GeV", xticks=[-1, 0, 1, 2, 3, 4],
           xticklabels=["0.1", "1", "10", "10^2", "10^3", "10^4"], yticks=[0, 1, 2, 3, 4],
           yticklabels=["1", "10", "10^2", "10^3", "10^4"], grid=False)
    n = 200
    xs = [X0 + (X1 - X0) * i / n for i in range(n + 1)]
    f.curve(([x for x in xs], [math.log10(collider(10 ** x)) for x in xs]), color="accent")
    f.curve(([x for x in xs], [math.log10(fixed(10 ** x)) for x in xs]), color="ink")
    yt = math.log10(4 * MP)
    c.path([f(X0, yt), f(X1, yt)], color="ink", width=style.CONSTR, dash="dashed")
    c.label(f(X1, yt), "4 m_\\mathrm{p} c^2", pos="below left", gap=3, size="footnotesize")
    c.text(f(1.6, math.log10(collider(10 ** 1.6))), "collider", pos="above left", gap=3, color="accent")
    c.text(f(2.6, math.log10(fixed(10 ** 2.6))), "fixed target", pos="below right", gap=3)
    kb = math.log10(6.2)
    f.point(kb, math.log10(fixed(6.2)), color="ink", r=2.2)
    c.text(f(kb, math.log10(fixed(6.2))), "Bevatron", pos="below right", gap=4)
    kl = math.log10(3500 - MP)
    f.point(kl, math.log10(7000.0), color="accent", r=2.2)
    c.text(f(kl, math.log10(7000.0)), "LHC, 2011", pos="below right", gap=4, color="accent")
