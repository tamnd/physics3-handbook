"""Q2, Chapter 3, fig:tnl-ex-peaks. T against the energy for an electron of the mass 0.067 m_e at two equal barriers of
0.30 eV with a gap between them (exr:tnl-peaks): barriers of 2.0 nm, gap of 6.0 nm.
"""

import math
import os
import sys

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_03 import Walls  # noqa: E402

PAIR = [(0.3, 2.0), (0.0, 6.0), (0.3, 2.0)]
XS = [0.004 + 0.296 * i / 1400 for i in range(1400)]
TS = [Walls(e, PAIR, mass=0.067).t for e in XS]
TOPS = [XS[i] for i in range(1, 1399) if TS[i - 1] < TS[i] > TS[i + 1]]
assert [f"{e:.3f}" for e in TOPS] == ["0.068", "0.275"]
ALT = ("T on a logarithmic scale from 0.0001 to 1 against the energy from 0 to 0.3 electronvolts. The curve has two "
       "peaks that reach 1. The first, at 0.068, is narrow. The second, at 0.275, is wide. Between them the curve "
       "sinks to about 0.05.")


@figure("q2-03-ex-peaks", size=(WIDE, 2.4), alt=ALT)
def ex_peaks(c):
    g = ph.Frame(c, (0, 0.3), (-4, 0), box=(0, 0, 8.0, 3.7))
    g.axes("E", "T", "eV", "", xticks=[0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3], yticks=[-4, -3, -2, -1, 0],
           yticklabels=["0.0001", "0.001", "0.01", "0.1", "1"], over=(0.12, 0.15))
    pts = [(e, math.log10(t)) for e, t in zip(XS, TS) if t >= 1e-4]
    g.curve(([p[0] for p in pts], [p[1] for p in pts]), color="accent")
