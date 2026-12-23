"""Q1, Chapter 5, fig:xry-compton-setup. The plan of Compton's experiment (1923), a view from above, not to scale: the
tube with its molybdenum target, the graphite scatterer, the angle theta of scattering from the dotted line of the
primary beam, two slits, the calcite crystal of the Bragg spectrometer and the ionization chamber. Drawn for
theta = 50 degrees and a glancing angle of 15 degrees at the crystal."""

import math

from phb.figlib import FULL, figure, style

ALT = ("A plan of an experiment seen from above. On the left, a box labelled X-ray tube, Mo target, sends a beam to "
       "the right onto a small block labelled graphite. From the block a second beam leaves downwards to the right "
       "at an angle labelled theta from the dotted line that continues the first beam. The second beam passes "
       "through two narrow slits and falls on a crystal labelled calcite. From the crystal a reflected beam goes to "
       "a box labelled ionization chamber.")

TH = 50.0           # degrees, the scattering angle of the drawing
GL = 15.0           # degrees, the glancing angle at the crystal
G = (-2.0, 0.0)     # the graphite


def polar(p, r: float, deg: float) -> tuple[float, float]:
    return p[0] + r * math.cos(math.radians(deg)), p[1] + r * math.sin(math.radians(deg))


def box(p, r0: float, r1: float, w: float, deg: float):
    """The corners of a rectangle along the direction deg from p, from the distance r0 to r1, of half width w."""
    u, n = polar((0, 0), 1, deg), polar((0, 0), 1, deg + 90)
    return [(p[0] + r * u[0] + s * w * n[0], p[1] + r * u[1] + s * w * n[1])
            for r, s in ((r0, -1), (r1, -1), (r1, 1), (r0, 1))]


@figure("q1-05-compton-setup", size=(FULL, 2.3), alt=ALT)
def compton_setup(c):
    c.rounded_rect(-6.2, -0.4, -4.6, 0.4, 0.08, color="ink", width=style.VECTOR)
    c.text((-5.4, -0.4), "X-ray tube, Mo target", pos="below", gap=4)
    c.segment((-4.6, 0.0), G, color="accent", width=style.VECTOR)
    c.polygon(box(G, -0.2, 0.2, 0.3, 0), color="ink", width=style.VECTOR, fill="white")
    c.text((G[0], 0.3), "graphite", pos="above", gap=3)
    c.segment((G[0] + 0.2, 0.0), (1.6, 0.0), color="ink", width=style.CTRL, dash="dotted")
    k = polar(G, 2.9, -TH)                      # the crystal
    c.segment(polar(G, 0.2, -TH), k, color="accent", width=style.VECTOR)
    c.angle(G, polar(G, 1, -TH), (G[0] + 1, 0.0), r=40, label=r"\theta")
    for r in (1.0, 1.9):
        for s in (-1, 1):
            a, b = polar(polar(G, r, -TH), 0.07 * s, 90 - TH), polar(polar(G, r, -TH), 0.32 * s, 90 - TH)
            c.segment(a, b, color="ink", width=1.6)
    c.polygon(box(k, -0.45, 0.45, 0.06, -TH + GL), color="ink", width=style.VECTOR, fill="white")
    c.text(polar(k, 0.45, -TH + GL + 180), "calcite", pos="left", gap=4)
    out = -TH + 2 * GL
    c.segment(k, polar(k, 1.3, out), color="accent", width=style.VECTOR)
    c.polygon(box(k, 1.3, 2.7, 0.22, out), color="ink", width=style.VECTOR)
    m = polar(k, 2.0, out)
    c.text((m[0], m[1] - 0.45), "ionization chamber", pos="below", gap=3)
