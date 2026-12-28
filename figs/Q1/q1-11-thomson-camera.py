"""Q1, Chapter 11, fig:dbw-thomson-camera. The camera of G. P. Thomson (Proc. R. Soc. A 117, 600, 1928), redrawn
as a schematic, not to scale, with the letters of his figure: A the discharge bulb with its cathode, B the fine tube
(0.23 mm bore, 6 cm long), C the thin film, D the photographic plate 32.5 cm behind the film, and E the screen that
shows the beam before an exposure (data/Q1/thomson1927). The cone from C to D stands for the diffracted beams. The
program checks the two distances that the drawing prints.
"""

from _q1_01 import rows

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A schematic, not to scale, of a horizontal camera. At the left, a round bulb labelled A with a cathode "
       "inside; the word cathode stands to its left. A narrow tube labelled B, 6 cm long, leads to a thin vertical "
       "film labelled C. From C, a narrow cone opens to the right and reaches a vertical plate labelled D at the far "
       "right; a dimension line from C to D is marked L equals 32.5 cm. A small screen labelled E sits below the "
       "path just in front of the plate.")

SETUP = {r["quantity"]: r["value"] for r in rows("thomson1927", "setup")}
L_CM = float(SETUP["film to plate"])
B_CM = float(SETUP["fine tube length"])
assert (L_CM, B_CM) == (32.5, 6.0)


@figure("q1-11-thomson-camera", size=(FULL, 1.9), alt=ALT)
def thomson_camera(c):
    c.circle((-0.9, 0), 0.6, fill="light", color="ink", width=style.CTRL)
    c.segment((-1.2, -0.25), (-1.2, 0.25), color="ink", width=2.0)
    c.text((-1.5, 0), "cathode", pos="left", size="footnotesize", gap=3)
    c.label((-0.9, 0.6), r"\mathrm{A}", pos="above", size="footnotesize", gap=3)
    c.polygon([(-0.3, -0.07), (1.2, -0.07), (1.2, 0.07), (-0.3, 0.07)], fill="light", color="ink", width=style.CTRL)
    c.label((0.45, 0.07), r"\mathrm{B}", pos="above", size="footnotesize", gap=3)
    ph.dimension(c, (-0.3, -0.35), (1.2, -0.35), r"6\ \mathrm{cm}")
    c.segment((-1.0, 0), (1.5, 0), color="accent", width=style.VECTOR)
    c.segment((1.5, -0.3), (1.5, 0.3), color="ink", width=2.0)
    c.label((1.5, 0.3), r"\mathrm{C}", pos="above", size="footnotesize", gap=3)
    xd = 5.6
    c.region([(1.5, 0), (xd, 0.55), (xd, -0.55)], color="accent", k=0.85)
    for s in (1, -1):
        c.segment((1.5, 0), (xd, s * 0.55), color="accent", width=style.CTRL)
    c.segment((1.5, 0), (xd, 0), color="accent", width=style.CTRL, dash="dashed")
    c.segment((xd, -0.8), (xd, 0.8), color="ink", width=2.2)
    c.label((xd, 0.8), r"\mathrm{D}", pos="above", size="footnotesize", gap=3)
    c.segment((xd - 0.45, -1.0), (xd - 0.45, -0.65), color="ink", width=2.0)
    c.label((xd - 0.45, -1.0), r"\mathrm{E}", pos="below", size="footnotesize", gap=3)
    ph.dimension(c, (1.5, 1.05), (xd, 1.05), r"L = 32.5\ \mathrm{cm}")
