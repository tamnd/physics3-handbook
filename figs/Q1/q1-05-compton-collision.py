"""Q1, Chapter 5, fig:xry-compton-collision. A photon of 17.4 keV meets a free electron at rest (before) and leaves at
theta = 60 degrees with the momentum p', while the electron leaves with p_e = p - p' at the angle phi on the other
side (after). The arrows are to scale: |p'|/|p| = lambda/lambda' by the Compton shift."""

import math
import sys

sys.path.insert(0, "figs/Q1")

from _q1_05 import HC, compton, wavy  # noqa: E402

from phb.figlib import FULL, figure, style  # noqa: E402

ALT = ("Two panels side by side. The left panel, labelled before, shows a wavy arrow labelled p coming from the left "
       "towards a dot labelled electron at rest. The right panel, labelled after, shows a wavy arrow labelled p prime "
       "leaving the same point upwards to the right at an angle theta above the dotted line of the first direction, "
       "and a straight arrow labelled p e leaving downwards to the right at an angle phi below the same line.")

TH = 60.0
LAM = HC / 17.4                         # pm, a photon of 17.4 keV (HC in eV nm is keV pm)
RATIO = LAM / compton(LAM, TH)          # |p'|/|p|
L = 2.0                                 # the length of p in the drawing
PX, PY = L * RATIO * math.cos(math.radians(TH)), L * RATIO * math.sin(math.radians(TH))
EX, EY = L - PX, -PY                    # p_e = p - p'
PHI = math.degrees(math.atan2(-EY, EX))

assert 0.98 < RATIO < 0.99 and 55 < PHI < 62


@figure("q1-05-compton-collision", size=(FULL, 2.0), alt=ALT)
def compton_collision(c):
    e = (-3.0, 0.0)
    c.text((-4.0, 1.75), "before", pos="right", gap=0)
    wavy(c, (e[0] - L - 0.3, 0.0), (e[0] - 0.3, 0.0), width=style.VECTOR)
    c.label((e[0] - 0.3 - L / 2, 0.15), r"\mathbf{p}", pos="above", gap=3)
    c.point(e, r=2.2, color="ink")
    c.text(e, "electron at rest", pos="below", gap=6)
    o = (1.2, 0.0)
    c.text((1.2, 1.75), "after", pos="right", gap=0)
    c.segment(o, (o[0] + 2.6, 0.0), color="ink", width=style.CTRL, dash="dotted")
    c.point(o, r=2.2, color="ink")
    wavy(c, o, (o[0] + PX, PY), width=style.VECTOR)
    c.label((o[0] + PX, PY), r"\mathbf{p}'", pos="right", gap=4)
    c.arrow(o, (o[0] + EX, EY), color="ink", width=style.VECTOR)
    c.label((o[0] + EX, EY), r"\mathbf{p}_\mathrm{e}", pos="right", gap=4)
    c.angle(o, (o[0] + 1, 0.0), (o[0] + PX, PY), r=30, label=r"\theta")
    c.angle(o, (o[0] + EX, EY), (o[0] + 1, 0.0), r=30, label=r"\varphi")
