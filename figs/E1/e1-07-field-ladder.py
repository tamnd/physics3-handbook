"""E1, Chapter 7, fig:mag-field-ladder. Magnetic fields on one scale of powers of ten.

Typical sizes in tesla, as in the text of section 7.1: the heart at the chest about 1e-10 T (some tens of
picotesla); the Earth 25 to 65 microtesla; a refrigerator magnet some millitesla (5 mT drawn); a neodymium magnet
0.5 T; a scanner for magnetic resonance imaging 1.5 T and 3 T; the strongest steady laboratory field 45 T; neutron
stars 1e8 T and more (a range up to 1e11 T, the magnetars).
"""

import math

from phb.figlib import FULL, figure, style

ITEMS = [  # (log10 of the field, the words, the height of the label, its side)
    (math.log10(1e-10), "heart", 0.3, "above"),
    (math.log10(5e-3), "refrigerator magnet", 0.55, "above left"),
    (math.log10(0.5), "neodymium magnet", 0.8, "above left"),
    (math.log10(2.1), "MRI scanner", 0.55, "above right"),
    (math.log10(45), "strongest lab magnet", 0.3, "above right"),
]
EARTH = (math.log10(25e-6), math.log10(65e-6))
STARS = (8.0, 11.0)

ALT = ("A horizontal scale of magnetic field from ten to the minus ten tesla to ten to the eleven tesla, in powers "
       "of ten. Marks from the left: the heart near ten to the minus ten; the Earth, a short bar from 25 to 65 "
       "microtesla; a refrigerator magnet near five millitesla; a neodymium magnet at half a tesla; a scanner for "
       "magnetic resonance imaging near two tesla; the strongest laboratory magnet at 45 tesla; and neutron stars, "
       "a bar from ten to the eight tesla and up.")

S = 0.22      # drawing units per power of ten


@figure("e1-07-field-ladder", size=(FULL * 0.88, 1.8), alt=ALT)
def ladder(c):
    x = lambda e: S * e
    c.path([(x(-11), 0), (x(12), 0)], color="ink", width=style.AXIS, arrow="->")
    for e in range(-10, 12, 2):
        c.tick((x(e), 0), (0, 1), length=3.0)
        c.label((x(e), 0), f"10^{{{e}}}", pos="below", size="footnotesize", gap=3, tick=True)
    c.label((x(12), 0), r"B\ (\mathrm{T})", pos="right", gap=3)
    for e, words, h, pos in ITEMS:
        c.point((x(e), 0), color="accent", r=2.2)
        c.segment((x(e), 0), (x(e), h), color="muted", width=style.CONSTR)
        c.text((x(e), h), words, pos=pos, size="small")
    c.path([(x(EARTH[0]), 0), (x(EARTH[1]), 0)], color="accent", width=3.0)
    # all the leaders go up, so that none crosses the numbers under the axis
    c.segment((x(sum(EARTH) / 2), 0), (x(sum(EARTH) / 2), 0.3), color="muted", width=style.CONSTR)
    c.text((x(sum(EARTH) / 2), 0.3), "Earth", pos="above left", size="small")
    c.path([(x(STARS[0]), 0), (x(STARS[1]), 0)], color="accent", width=3.0)
    c.segment((x(9.5), 0), (x(9.5), 0.8), color="muted", width=style.CONSTR)
    c.text((x(9.5), 0.8), "neutron stars", pos="above", size="small")
