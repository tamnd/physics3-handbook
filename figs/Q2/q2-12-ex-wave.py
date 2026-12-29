"""Q2, Chapter 12, fig:vwk-ex-wave. The wave of an electron of 10 eV where the potential rises from 2 to 8 eV.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_12b import HB, near, running  # noqa: E402


def kin(x):
    return 5 - 3 * math.tanh((x - 4) / 0.6)


WAVE = running(kin, 0, 8, 8000)
ZEROS_L = [x for (x, y), (_, z) in zip(WAVE, WAVE[1:], strict=False) if y.real * z.real < 0]
assert near(2 * math.pi * math.sqrt(HB / 8), 0.434, 1e-3) and near(2 * math.pi * math.sqrt(HB / 2), 0.867, 1e-3)
assert near(ZEROS_L[10] - ZEROS_L[0], 2.17, 0.01) and near(ZEROS_L[-1] - ZEROS_L[-5], 1.73, 0.01) and near(max(abs(y) for _, y in WAVE), 1.414, 0.003)
ALT = ("A wave against the place from 0 to 8 nanometres. On the left it is short and has the height 1; five waves take 2.17 nanometres. Between 3 and "
       "5 nanometres the waves get longer and higher. On the right two waves take 1.73 nanometres, and the height is 1.4.")


@figure("q2-12-ex-wave", size=(FULL, 2.2), alt=ALT)
def wave(c):
    f = ph.Frame(c, (0, 8), (-1.5, 1.5), box=(0, 0, 10.0, 3.4))
    f.axes("x", r"\mathrm{Re}\,\psi", "nm", "", xticks=range(9), yticks=(-1.5, -1, -0.5, 0, 0.5, 1, 1.5), over=(0.25, 0.2))
    c.curve([f(x, y.real) for x, y in WAVE[::8]])
