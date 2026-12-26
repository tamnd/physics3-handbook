"""Q1, Chapter 10, fig:stg-apparatus. The apparatus of Gerlach and Stern from the numbers of the first paper (1922,
data/Q1/gerlach-stern1922). (a) A side view, to scale along the beam (1 unit = 1 cm) but not across it: the oven hole
at 0, the first aperture 2.5 cm further, the slit 3.3 cm after that, at the entrance of the magnet, and the glass
plate at the end of the knife edge, 3.5 cm long. (b) The entrance of the magnet in cross section, to scale (1 unit =
1 mm): a knife edge of 64 degrees with its tip 1 mm above the flat face of the lower pole and a groove 1.5 mm wide in
that face (after Mostafaeipour and co-workers, 2024), and the slit, 0.8 mm long and 0.035 mm wide, centred 0.22 mm
below the tip, the distance of their simulation. The program checks the distances along the beam.
"""

import math

from _q1_01 import rows

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels. Panel a: a side view, to scale along the beam, of a horizontal line from an oven at the left "
       "through an aperture at 2.5 cm and a slit at 5.8 cm into a long magnet, 3.5 cm long, with a plate at its right "
       "end. Dimension lines mark 2.5 cm, 3.3 cm and 3.5 cm. Panel b: the cross section at the entrance of the magnet, "
       "to scale: a wedge labelled knife edge above a lower pole with a groove, and a thin horizontal slit, 0.8 mm "
       "long, a little below the tip of the wedge. A bar marks 0.5 mm.")

SETUP = {r["quantity"]: float(r["value"]) for r in rows("gerlach-stern1922", "setup")}
X_AP = SETUP["oven hole to first aperture"]
X_SL = X_AP + SETUP["first aperture to slit"]
LM = SETUP["knife edge length"]
X_PL = X_SL + LM
SLIT = SETUP["slit length"]
assert (X_AP, round(X_SL, 2), round(X_PL, 2)) == (2.5, 5.8, 9.3)
assert SLIT == 0.8


@figure("q1-10-apparatus", size=(FULL, 2.2), panels=2, ratios=(2.7, 1), share=False, alt=ALT)
def apparatus(a, b):
    a.polygon([(-1.4, -0.7), (0, -0.7), (0, 0.7), (-1.4, 0.7)], fill="light", color="ink", width=style.CTRL)
    a.text((-0.7, 0), "oven", size="footnotesize")
    a.segment((0, 0), (X_PL, 0), color="accent", width=style.VECTOR)
    for x, gap, name in ((X_AP, 0.06, "aperture"), (X_SL, 0.03, "slit")):
        a.segment((x, gap), (x, 0.55), color="ink", width=1.2)
        a.segment((x, -gap), (x, -0.55), color="ink", width=1.2)
        a.text((x, 0.55), name, pos="above" if name == "aperture" else "above left", size="footnotesize", gap=2)
    a.polygon([(X_SL + 0.05, 0.12), (X_PL, 0.12), (X_PL, 0.8), (X_SL + 0.05, 0.8)], fill="light", color="ink",
              width=style.CTRL)
    a.polygon([(X_SL + 0.05, -0.25), (X_PL, -0.25), (X_PL, -0.8), (X_SL + 0.05, -0.8)], fill="light", color="ink",
              width=style.CTRL)
    a.text(((X_SL + X_PL) / 2, 0.46), "magnet", size="footnotesize")
    a.segment((X_PL + 0.05, -0.6), (X_PL + 0.05, 0.6), color="ink", width=1.6)
    a.text((X_PL + 0.1, 0.6), "plate", pos="right", size="footnotesize", gap=2)
    for p, q in (((0, -1.0), (X_AP, -1.0)), ((X_AP, -1.0), (X_SL, -1.0)), ((X_SL, -1.0), (X_PL, -1.0))):
        ph.dimension(a, q, p, rf"{q[0] - p[0]:.1f}\ \mathrm{{cm}}", offset=0.0)
    a.caption = "side view"
    t = math.tan(math.radians(32))
    b.polygon([(0, 0), (1.3 * t, 1.3), (-1.3 * t, 1.3)], fill="light", color="ink", width=style.CTRL)
    b.polygon([(-1.3, -1.0), (-0.75, -1.0), (-0.75, -2.0), (0.75, -2.0), (0.75, -1.0), (1.3, -1.0), (1.3, -2.2),
               (-1.3, -2.2)], fill="light", color=None)
    b.path([(-1.3, -1.0), (-0.75, -1.0), (-0.75, -2.0), (0.75, -2.0), (0.75, -1.0), (1.3, -1.0)], color="ink",
           width=style.CTRL)
    b.polygon([(-SLIT / 2, -0.22 - 0.0175), (SLIT / 2, -0.22 - 0.0175), (SLIT / 2, -0.22 + 0.0175),
               (-SLIT / 2, -0.22 + 0.0175)], fill="accent", color="accent", width=style.CONSTR)
    b.text((SLIT / 2, -0.22), "slit", pos="right", size="footnotesize", gap=3)
    b.text((0.62, 0.75), "knife edge", pos="right", size="footnotesize", gap=3)
    b.text((0, -1.65), "groove", size="footnotesize")
    b.segment((0.3, -2.45), (0.8, -2.45), color="ink", width=style.VECTOR)
    b.label((0.55, -2.45), r"0.5\ \mathrm{mm}", pos="below", size="footnotesize", gap=2)
    b.caption = "entrance of the magnet"
