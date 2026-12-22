"""A1, Chapter 4, fig:tel-exr-mercury-orbit (exr:tel-mercury). The orbit of Mercury to scale, with the Sun at a focus:
0.307 au from the Sun at perihelion and 0.467 au at aphelion (data/A1/planet-orbits; JPL, Standish and Williams).
"""

from phb.figlib import HALF, figure, style
from phb.figlib import physics as ph

import _a1_04 as t

M = next(p for p in t.planets() if p["planet"] == "Mercury")
assert round(M["perihelion_au"], 3) == 0.307 and round(M["aphelion_au"], 3) == 0.467
assert abs(M["perihelion_au"] - M["a_au"] * (1 - M["e"])) < 1e-5

ALT = ("The orbit of Mercury drawn to scale: an ellipse with the Sun at one focus, off centre to the left. The "
       "nearest point, perihelion, is on the left, 0.307 astronomical units from the Sun; the farthest point, "
       "aphelion, is on the right, 0.467 astronomical units from the Sun.")


@figure("a1-04-exr-mercury-orbit", size=(HALF, 2.0), alt=ALT)
def mercury_orbit(c):
    o = ph.orbit(c, a=M["a_au"], e=M["e"], focus=(0, 0), angle=180.0, color="ink", sun="", foci=False)
    c.segment(o.focus, o.peri, color="muted", width=style.CONSTR)
    c.segment(o.focus, o.apo, color="muted", width=style.CONSTR)
    c.label((o.focus + o.peri) / 2, r"0.307\ \mathrm{au}", pos="above", gap=2, size="footnotesize")
    c.label((o.focus + o.apo) / 2, r"0.467\ \mathrm{au}", pos="above", gap=2, size="footnotesize")
    c.text(o.peri, "perihelion", pos="below", gap=4, size="footnotesize")
    c.text(o.apo, "aphelion", pos="below", gap=4, size="footnotesize")
    c.text(o.focus, "Sun", pos="below", gap=4, size="footnotesize")
