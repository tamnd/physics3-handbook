"""A1, Chapter 2, fig:ems-lit-fraction. The lit fraction of the Moon against the phase angle, every 6 hours of 2026
and 2027, from JPL Horizons (the run "year" of data/A1/horizons-moon: the columns moon_phase and moon_lit, 2921 rows),
as dots, and @eq:ems-lit-fraction, k = (1 + cos psi)/2, as the line.

The program checks the caption: 2921 points, and the largest difference between the lit fraction of Horizons and the
formula is 0.003 percent of the disc (Horizons prints the lit fraction to 0.001 percent).
"""

import numpy as np

import _a1_02 as k
from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

ROWS = k.horizons("year")
PSI = np.array([r["moon_phase"] for r in ROWS])
LIT = np.array([r["moon_lit"] for r in ROWS]) / 100
DIFF = np.abs(LIT - (1 + np.cos(np.radians(PSI))) / 2).max() * 100
assert len(ROWS) == 2921
assert 0.0025 <= DIFF < 0.0035, DIFF

ALT = ("A graph of the lit fraction of the disc of the Moon, from 0 to 1, against the phase angle, from 0 to 180 "
       "degrees. The 2921 dots are the Moon every 6 hours of 2026 and 2027 from JPL Horizons, and the line is the "
       "formula, one half of 1 plus the cosine of the phase angle. The line falls from 1 at full Moon, phase angle "
       "0, through one half at 90 degrees to 0 at new Moon, 180 degrees, and the dots lie on it: the largest "
       "difference is 0.003 percent of the disc.")


@figure("a1-02-lit-fraction", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def lit_fraction(c):
    f = ph.Frame(c, (0, 180), (0, 1))
    f.axes(r"\psi", "k", r"^\circ", "", xticks=range(0, 181, 30), yticks=(0, 0.25, 0.5, 0.75, 1),
           over=(0.05 * 180, 0.07))
    for x, y in f.pts(PSI, LIT):
        c.point((x, y), r=1.5, color="muted")
    c.path(f.fn(lambda p: (1 + np.cos(np.radians(p))) / 2), color="accent", width=0.8, layer=3)   # over the dots
