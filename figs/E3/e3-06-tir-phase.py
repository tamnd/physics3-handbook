"""E3, Chapter 6, fig:frs-tir-phase. The phase shifts of total internal reflection (eq:frs-tir-phase) for glass with
n = 1.5168 against air, from the critical angle 41.2 degrees to grazing incidence: delta_s (accent) and delta_p (ink)
rise from 0 to 180 degrees, and their difference Delta = delta_p - delta_s (grey) rises to 46.4 degrees at 51.1
degrees and falls back to 0. Its values near 45 degrees differ by less than 1.5 degrees, too little to see on a scale
of 180 degrees, so a second frame on the right enlarges Delta from 44 to 47 degrees: there the dot at the top marks
the largest value 46.4 at 51.1 degrees, and the two dots on the dotted line at 45 degrees mark the crossings at 47.9
and 55.2 degrees (all asserted in _e3_06b). The dots at 50 degrees are the example ex:frs-tir-phase: delta_s = 62.5,
delta_p = 108.8 and Delta = 46.3 degrees.
"""

import numpy as np

from _e3_06 import CRITICAL, W
from _e3_06b import CROSS45, DELTA_MAX, DELTA_MAX_AT, tir_phases
from phb.figlib import figure, style
from phb.figlib import physics as ph

assert round(CRITICAL, 1) == 41.2
assert abs(tir_phases(CRITICAL)[0]) < 1e-6 and abs(tir_phases(90.0)[0] - 180) < 1e-9
assert abs(tir_phases(90.0)[1] - 180) < 1e-9
TS = np.concatenate([CRITICAL + (41.6 - CRITICAL) * np.linspace(0, 1, 60) ** 2, np.linspace(41.6, 90, 300)[1:]])
DS, DP, DD = np.array([tir_phases(t) for t in TS]).T

ALT = ("A graph of the phase shifts of total internal reflection in glass, from 0 to 180 degrees, against the angle "
       "of incidence, from the critical angle 41.2 degrees to 90 degrees. Delta s and delta p both rise from 0 to "
       "180 degrees, delta p always above delta s. Their difference, capital Delta, rises to a broad top near 45 "
       "degrees and falls back to 0. Dots at 50 degrees mark delta s = 62.5, delta p = 108.8 and Delta = 46.3 "
       "degrees. A second, enlarged frame shows Delta from 44 to 47 degrees: it reaches 46.4 degrees at 51.1 degrees "
       "and crosses the line at 45 degrees at 47.9 and at 55.2 degrees.")


@figure("e3-06-tir-phase", size=(W(1.0), 2.5), alt=ALT)
def tir_phase(c):
    f = ph.Frame(c, (40, 90), (0, 180), box=(0, 0, 2.9, 2.4))
    f.axes(r"\theta_1", r"\delta", r"^\circ", r"^\circ", xticks=[40, 50, 60, 70, 80, 90],
           yticks=[0, 45, 90, 135, 180])
    c.segment(f(40, 45), f(90, 45), color="muted", width=style.CONSTR, dash="dotted")
    f.curve((TS, DD), color="muted", width=style.CURVE)
    f.curve((TS, DP), color="ink", width=style.CURVE)
    f.curve((TS, DS), color="accent", width=style.CURVE)
    c.label(f(64, tir_phases(64)[0]), r"\delta_\mathrm{s}", pos="below right", color="accent", gap=3)
    c.label(f(56, tir_phases(56)[1]), r"\delta_\mathrm{p}", pos="above left", gap=3)
    c.label(f(75, tir_phases(75)[2]), r"\Delta", pos="above right", gap=3)
    ds, dp, dd = tir_phases(50.0)
    for v, col in ((ds, "accent"), (dp, "ink"), (dd, "muted")):
        f.point(50.0, v, r=2.2, color=col)
    c.label(f(50.0, ds), f"{ds:.1f}^\\circ", pos="right", gap=4, color="accent")
    c.label(f(50.0, dp), f"{dp:.1f}^\\circ", pos="left", gap=4)
    f.point(CRITICAL, 0.0, r=2.2)
    c.label(f(CRITICAL, 0.0), f"{CRITICAL:.1f}^\\circ", pos="above right", gap=3)
    # ------------------------------------------------------------------------------- the enlarged Delta
    g = ph.Frame(c, (46, 58), (44, 46.6), box=(4.05, 0, 5.45, 2.4))
    g.axes(r"\theta_1", r"\Delta", r"^\circ", r"^\circ", xticks=[46, 50, 54, 58], yticks=[44, 45, 46])
    c.segment(g(46, 45), g(58, 45), color="muted", width=style.CONSTR, dash="dotted")
    sel = (TS >= 46) & (TS <= 58) & (DD >= 44)
    g.curve((TS[sel], DD[sel]), color="muted", width=style.CURVE)
    g.point(DELTA_MAX_AT, DELTA_MAX, r=2.2)
    c.label(g(DELTA_MAX_AT, DELTA_MAX), f"{DELTA_MAX:.1f}^\\circ", pos="above", gap=4)
    c.segment(g(DELTA_MAX_AT, 44), g(DELTA_MAX_AT, DELTA_MAX), color="muted", width=style.CONSTR, dash="dotted")
    c.label(g(DELTA_MAX_AT, 44.35), f"{DELTA_MAX_AT:.1f}^\\circ", pos="right", gap=2)
    for t in CROSS45:
        g.point(t, 45.0, r=2.2)
    # the left crossing: right of its dot and below the dotted 45 line, clear of the curve and the 51.1 line
    c.label(g(48.12, 44.84), f"{CROSS45[0]:.1f}^\\circ", pos="right", gap=0)
    c.label(g(CROSS45[1], 45.0), f"{CROSS45[1]:.1f}^\\circ", pos="above right", gap=3)
    g.point(50.0, dd, r=2.2, color="muted")
