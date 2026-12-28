"""Q2, Chapter 5, fig:brk-circle-film. The chance to pass a film at the angle theta for a photon at 45 degrees, for the state
(0.6, 0.8 i) and for a circular state.
"""

import os
import sys

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_05 import CP, ket, passes  # noqa: E402

ALT = ("Three curves against the angle of the film from 0 to 180 degrees. The dashed one, for a photon at 45 "
       "degrees, rises from 0.5 to 1 at 45 degrees and falls to 0 at 135 degrees. The dotted one, for the state "
       "0.6, 0.8 i, starts at 0.36, rises to 0.64 at 90 degrees and comes back to 0.36. The solid one, for "
       "circular light, is a horizontal line at 0.5.")


@figure("q2-05-circle-film", size=(WIDE, 2.2), alt=ALT)
def circle_film(c):
    g = ph.Frame(c, (0, 180), (0, 1.05), box=(0, 0, 6.2, 3.0))
    g.axes(r"\theta", "P", "deg", "", xticks=[0, 45, 90, 135, 180], yticks=[0, 0.36, 0.5, 0.64, 1], over=(0.12, 0.1))
    g.curve(lambda t: passes(ket(t), ket(45)), n=180, color="ink", dash="dashed")
    g.curve(lambda t: passes(ket(t), (0.6, 0.8j)), n=180, color="ink", dash="dotted")
    g.curve(lambda t: passes(ket(t), CP), n=10, color="accent")
