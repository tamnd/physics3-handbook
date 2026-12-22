"""A1, Chapter 5, fig:spc-exr-mystery-lamp. The bright lines of a lamp that holds two of the elements of
fig:spc-element-strips (exr:spc-mystery-lamp): the lines of mercury (data/Q1/nist-hg-lines) and of helium
(data/A1/nist-lines) from 380 nm to 700 nm, wavelengths in air, drawn as in fig:spc-element-strips but all at one
height, on an axis with a tick every 10 nm, so that the reader can find each line to about 2 nm.
"""

from _a1_05 import element_lines, hg_lines
from _a1_05 import wl_colour_b as wl_colour

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

LINES = sorted([w for w, _ in hg_lines()] + [w for w, _ in element_lines("He I")])
assert len(LINES) == 16 and round(LINES[0], 1) == 388.9

ALT = ("A strip of bright lines from 380 nm to 700 nm above a wavelength axis with a tick every 10 nm and numbers "
       "every 50 nm. There are sixteen lines, among them a violet pair near 405 and 408 nm, lines near 389, 403, 436, "
       "447 and 502 nm, a green line near 546 nm, yellow lines near 568, 577, 579, 580 and 588 nm, and red lines near "
       "668, 672 and 691 nm.")


@figure("a1-05-exr-mystery-lamp", size=(WIDE, 1.2), aspect="auto", alt=ALT)
def exr_mystery_lamp(c):
    g = ph.Frame(c, (380, 700), (0, 1), box=(0, 0, 8.0, 1.5))
    c.region([g(380, 0.25), g(700, 0.25), g(700, 1.0), g(380, 1.0)], color="ink", k=0.92)
    for w in LINES:
        c.segment(g(w, 0.25), g(w, 1.0), color=wl_colour(w), width=1.2)
    c.path([g(380, 0), g(700, 0) + (0.25, 0)], color="ink", width=style.AXIS, arrow="->")
    for w in range(380, 701, 10):
        c.tick(g(w, 0), (0, 1), length=3.0 if w % 50 == 0 else 1.8)
        if w % 50 == 0:
            c.label(g(w, 0), str(w), pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label(g(700, 0) + (0.25, 0), r"\lambda\ (\mathrm{nm})", pos="right", gap=3)
