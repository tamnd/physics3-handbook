"""B1, Chapter 8, fig:srf-reynolds, Section 4 (when viscosity wins). The Reynolds numbers Re = rho v L / eta
(eq:srf-reynolds) of the text on a log axis from 1e-5 to 1e7: a bacterium 2.0 um long at 30 um/s (6.0e-5, as in
ex:srf-reynolds), a drop of fog of radius 10 um falling at 0.0120 m/s in air (0.016, ex:srf-fog-drop), a bee 1 cm
long at 3 m/s in air (near 2000), a fish 5 cm long at 10 cm/s (near 5000) and a swimmer 2.0 m long at 1.5 m/s
(3.0e6). The shaded band on the left, below Re = 1, is where viscosity rules; the band on the right, above
Re = 1000, is where the push of the moving fluid rules."""

import math

from phb.figlib import figure

ALT = ("A horizontal log axis of the Reynolds number from 10^-5 to 10^7. A shaded band from 10^-5 to 1 is "
       "labelled viscosity rules, and a shaded band from 1000 to 10^7 is labelled push of the fluid rules. Five "
       "dots on the axis are labelled: bacterium near 10^-4, drop of fog near 0.02, bee near 2000, fish near "
       "5000 and swimmer near 3 million.")

RHO_W, ETA_W, RHO_A, ETA_A = 998.2, 1.00e-3, 1.20, 1.81e-5
BACT = RHO_W * 30e-6 * 2.0e-6 / ETA_W
FOG = RHO_A * 0.0120 * 2.0e-5 / ETA_A
BEE = RHO_A * 3.0 * 0.01 / ETA_A
FISH = RHO_W * 0.10 * 0.05 / ETA_W
SWIM = RHO_W * 1.5 * 2.0 / ETA_W
assert round(BACT * 1e5, 1) == 6.0 and round(FOG, 3) == 0.016 and round(SWIM / 1e6, 1) == 3.0
assert round(BEE, -2) == 2000 and round(FISH, -3) == 5000
# each body: its Re, its name, the height of its label and the side of the leader on which the label sits
BODIES = [(BACT, "bacterium", 0.55, "above"), (FOG, "drop of fog", 0.55, "above"), (BEE, "bee", 0.55, "above left"),
          (FISH, "fish", 1.05, "above right"), (SWIM, "swimmer", 0.55, "above")]
LABELS = {-5: "10^{-5}", -3: "10^{-3}", -1: "10^{-1}", 0: "1", 1: "10", 3: "10^{3}", 5: "10^{5}", 7: "10^{7}"}


@figure("b1-08-reynolds", size=(4.4, 1.8), aspect="auto", alt=ALT)
def reynolds(c):
    c.region([(-5, 0), (0, 0), (0, 1.75), (-5, 1.75)], color="accent", k=0.85)
    c.region([(3, 0), (7, 0), (7, 1.75), (3, 1.75)], color="accent", k=0.7)
    c.text((-2.5, 1.5), "viscosity rules", pos="center")
    c.text((5.0, 1.5), "push of the fluid rules", pos="center")
    c.path([(-5.3, 0), (7.6, 0)], color="ink", width=0.8, arrow="->")
    for e in range(-5, 8):
        c.tick((e, 0), (0, 1))
        if e in LABELS:
            c.label((e, 0), LABELS[e], pos="below", size="footnotesize", tick=True)
    c.label((7.6, 0), r"\mathrm{Re}", pos="right", gap=3)
    for re_, name, h, pos in BODIES:
        x = math.log10(re_)
        c.segment((x, 0), (x, h), color="muted", width=0.5)
        c.point((x, 0), color="ink", r=2.0)
        c.text((x, h), name, pos=pos)
    c.view(-5.6, 8.2, -0.4, 1.8)
