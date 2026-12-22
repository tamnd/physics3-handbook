"""Q1, Chapter 2, fig:fst-masses. The rest energies m c^2 of ten particles, in MeV, on a log axis.

The values are those of the Particle Data Group, Review of Particle Physics 2024 (navas2024), and for the electron,
the proton, the neutron and the alpha particle the CODATA 2022 values of constants.yaml (mohr2025). The program
checks the printed values of the alt text.
"""

import math

from _q1_01 import log_ticks
from _q1_02 import MEC2, MNC2, MPC2

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

PARTS = [("electron", MEC2), ("muon", 105.6583755), ("charged pion", 139.57039), ("proton", MPC2),
         ("neutron", MNC2), ("alpha particle", 3727.3794118), ("W boson", 80369.2), ("Z boson", 91188.0),
         ("Higgs boson", 125200.0), ("top quark", 172570.0)]


def shown(v: float) -> str:
    if v < 1:
        return f"{v:.3f}"
    if v < 1000:
        return f"{v:.1f}"
    s = f"{round(v):d}"
    return s if len(s) <= 4 else s[:-3] + " " + s[-3:]


SHOWN = [shown(v) for _, v in PARTS]
assert SHOWN == ["0.511", "105.7", "139.6", "938.3", "939.6", "3727", "80 369", "91 188", "125 200", "172 570"]

ALT = ("A horizontal bar chart of the rest energy m c squared in MeV, on a log axis from 0.1 to 1 000 000 MeV. From "
       "the bottom: electron 0.511, muon 105.7, charged pion 139.6, proton 938.3, neutron 939.6, alpha particle "
       "3727, W boson 80 369, Z boson 91 188, Higgs boson 125 200 and top quark 172 570. The bars of the proton and "
       "the neutron have nearly the same length.")


@figure("q1-02-masses", size=(FULL, 2.9), alt=ALT)
def masses(c):
    n = len(PARTS)
    g = ph.Frame(c, (-1, 6), (0, n), box=(0, 0, 8.4, 3.6))
    c.path([g(-1, 0), g(6, 0) + (0.25, 0)], color="ink", width=style.AXIS, arrow="->")
    log_ticks(c, g, -1, 6, 0, minor=False,
              labels={-1: "0.1", 0: "1", 1: "10", 2: "100", 3: "1000", 4: "10^4", 5: "10^5", 6: "10^6"})
    c.label(g(6, 0) + (0.25, 0), r"mc^2\;(\mathrm{MeV})", pos="right", gap=3)
    for k, (name, v) in enumerate(PARTS):
        y0, y1 = k + 0.2, k + 0.8
        x = math.log10(v)
        c.polygon([g(-1, y0), g(x, y0), g(x, y1), g(-1, y1)], color="ink", width=style.AXIS,
                  fill="#F6E3DC" if name not in ("proton", "neutron") else "#DCE6F6")
        c.text(g(-1, k + 0.5), name, pos="left", size="footnotesize")
        c.text(g(x, k + 0.5), SHOWN[k], pos="right", size="footnotesize")
