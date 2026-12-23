"""B1, Chapter 9, fig:mus-exr-resonance-tube, exr:mus-resonance-tube. A tube open at the top stands in a tall jar
of water, with a ringing tuning fork held over its rim. The air column from the water in the tube to the rim has the
length ell; the node of pressure of the lowest mode lies e above the rim, so ell + e is a quarter wavelength. The
tube can be lifted to change ell. Not to scale."""

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("A tall jar of water with a narrower tube standing in it, open at the top. A tuning fork is held just above "
       "the rim of the tube. Inside the tube the water stands at the level of the water in the jar. A dimension "
       "line beside the tube from the water to the rim is labelled ell, and a short one from the rim up to a dotted "
       "line a little above it is labelled e. A double arrow beside the tube points up and down.")

JW, JH = 1.6, 3.4          # the jar
TW = 0.5                   # the width of the tube
WL = 1.4                   # the level of the water
TOP = 3.2                  # the rim of the tube
E = 0.3


@figure("b1-09-exr-resonance-tube", size=(2.8, 3.2), alt=ALT)
def exr_resonance_tube(c):
    j0, j1 = -JW / 2, JW / 2
    t0, t1 = -TW / 2, TW / 2
    c.region([(j0, 0.0), (j1, 0.0), (j1, WL), (j0, WL)], color="accent", k=0.8)
    c.polyline([(j0, JH * 0.75), (j0, 0.0), (j1, 0.0), (j1, JH * 0.75)], color="ink", width=1.3)
    c.segment((t0, 0.35), (t0, TOP), color="ink", width=1.1)
    c.segment((t1, 0.35), (t1, TOP), color="ink", width=1.1)
    c.segment((j0, WL), (j1, WL), color="accent", width=0.8)
    # the fork: two prongs over the rim, above the dotted line, and a stem
    c.segment((0.0, TOP + E + 0.85), (0.0, TOP + E + 1.15), color="ink", width=1.2)
    c.polyline([(-0.12, TOP + E + 0.12), (-0.12, TOP + E + 0.85), (0.12, TOP + E + 0.85), (0.12, TOP + E + 0.12)],
               color="ink", width=1.2)
    c.segment((t0 - 0.15, TOP + E), (t1 + 0.15, TOP + E), color="muted", width=0.6, dash="dotted")
    ph.dimension(c, (t1 + 0.25, WL), (t1 + 0.25, TOP))
    c.label((t1 + 0.25, (WL + TOP) / 2), r"\ell", pos="right")
    ph.dimension(c, (t0 - 0.25, TOP), (t0 - 0.25, TOP + E))
    c.label((t0 - 0.25, TOP + E / 2), "e", pos="left")
    c.arrow((t0 - 0.28, WL + 0.2), (t0 - 0.28, WL + 0.9), color="ink", width=1.0, both=True)
    c.view(j0 - 0.3, j1 + 0.3, -0.1, TOP + E + 1.25)
