"""F2, Chapter 5, fig:bdg-exr-spring (exr:bdg-spring). The spring lab of Chapter 2, in side view and not to scale. A
phone in a zip bag hangs from a coiled spring fixed to a support and bobs up and down. Labels mark the mass of the
phone m, the mass of the spring m_s and the period T of the motion, drawn as a double arrow beside the phone. The
figure holds no numbers to check; the assert keeps the drawn spring between its support and the bag.
"""

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

TOP, BAG_TOP = 2.0, 0.85
assert 0 < BAG_TOP < TOP

ALT = ("A side view. A support across the top, hatched above. A coiled spring hangs from it, labelled m_s. A phone in "
       "a bag hangs from the lower end of the spring, labelled m. A vertical double arrow beside the phone, labelled "
       "T, shows that it moves up and down.")


@figure("f2-05-exr-spring", size=(3.7, 2.3), alt=ALT)
def exr_spring(c):
    ph.ceiling(c, -1.4, 1.4, TOP)
    ph.spring(c, (0, TOP), (0, BAG_TOP + 0.05), coils=9, width=0.2)
    c.label((0.12, 0.5 * (TOP + BAG_TOP)), r"m_\mathrm{s}", pos="right", gap=5)
    c.segment((0, BAG_TOP + 0.05), (0, BAG_TOP), color="ink", width=style.CTRL)
    c.rounded_rect(-0.28, BAG_TOP - 0.75, 0.28, BAG_TOP, 0.05, color="muted", width=style.CTRL,
                   fill=tint("muted", 0.9))
    c.rounded_rect(-0.2, BAG_TOP - 0.68, 0.2, BAG_TOP - 0.08, 0.04, color="ink", width=style.CURVE, fill="white")
    c.label((-0.28, BAG_TOP - 0.38), "m", pos="left", gap=5)
    c.arrow((0.55, BAG_TOP - 0.62), (0.55, BAG_TOP - 0.12), color="accent", width=style.VECTOR, both=True)
    c.label((0.55, BAG_TOP - 0.37), "T", pos="right", gap=4)
