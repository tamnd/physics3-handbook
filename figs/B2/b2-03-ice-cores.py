"""B2, Chapter 3, fig:ghg-ice-cores, Section 4 (older air in the ice). Carbon dioxide over a thousand years: the 84
samples of the Law Dome ice cores DE08, DE08-2 and DSS, dated by the age of the air, 1006 to 1978, each with the
uncertainty of 1.2 umol/mol that the record gives (data/B2/keeling-curve, refs/etheridge2001), and the yearly means
at Mauna Loa from 1959 to 2025 (refs/noaagml2026)."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_03 import ANNUAL  # noqa: E402
from _b2_03b import LAWDOME  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ERR = 1.2
assert min(c for _, c in LAWDOME) > 270 and max(ANNUAL.values()) < 440

ALT = ("A graph of carbon dioxide in micromoles per mole, from 260 to 440, against the year, from 1000 to 2030. "
       "Dots with short bars, the ice samples, lie flat near 275 to 285 from 1000 to about 1800. After 1800 they "
       "climb, slowly at first, to 332 and 335 in 1978. A line, the Mauna Loa means, starts at about 316 in 1959 "
       "among the youngest dots and rises steeply to about 427 in 2025.")


@figure("b2-03-ice-cores", size=(5.3, 2.8), aspect="auto", alt=ALT)
def ice_cores(c):
    ph.plot_frame(c, 1000, 2030, 260, 440, x="t", y=r"C\;(\mu\mathrm{mol/mol})",
                  xticks=[1000, 1200, 1400, 1600, 1800, 2000], yticks=[260, 300, 340, 380, 420], grid=False)
    c.segment((1000, 278), (2030, 278), color="muted", width=0.4, dash="dotted")
    c.label((1000, 278), r"C_0", pos="above right", color="muted")
    ph.errorbars(c, [y for y, _ in LAWDOME], [v for _, v in LAWDOME], yerr=ERR, color="series1", r=1.4, cap=2.0)
    ys = sorted(ANNUAL)
    c.curve([(y, ANNUAL[y]) for y in ys], color="series2", width=1.4)
    c.text((1300, 300), "Law Dome ice", pos="above", color="series1")
    c.text((1955, 410), "Mauna Loa", pos="left", color="series2")
