"""R1, Chapter 3, fig:tdl-lab-setup and lab:tdl-muons. The kit and the two places of the lab, as a sketch.

(a) Two CosmicWatch detectors, one on the other, each a slab of plastic scintillator 5 x 5 x 1 cm in its case. A
cable joins them, so that they count only a muon that crosses both, and a power bank runs each of them.
(b) The two places: the roof of a building 100 m tall, away from its edge, and open ground at its foot, away from
the walls. Between them a muon crosses 100 m of air, 12 g/cm^2 (_r1_03b).
"""

from phb.figlib import FULL, figure, style, tikz
from phb.figlib import physics as ph

ALT = ("Two panels. The first is the kit: two flat boxes, one on the other, each holding a slab of plastic "
       "scintillator. A muon comes down through both slabs. A short cable joins the two boxes on one side, and "
       "two more cables run from a power bank, one to each box. The second panel shows a building 100 metres tall. A detector stands on "
       "its roof, away from the edge, and another on open ground some way from its foot. Muons come down through "
       "the sky to both.")


def box(c, x0, y0, w=1.1, h=0.36):
    """A detector in its case, with the slab of scintillator inside."""
    c.rounded_rect(x0, y0, x0 + w, y0 + h, 0.04, color="ink", width=ph.PART, fill="white")
    c.rounded_rect(x0 + 0.12, y0 + 0.1, x0 + w - 0.12, y0 + h - 0.1, 0.01, color="ink", width=style.CTRL,
                   fill=tikz.tint("accent", 0.8))


def unit(c, x, y):
    """A small detector on the ground or the roof."""
    c.rounded_rect(x - 0.13, y, x + 0.13, y + 0.16, 0.02, color="ink", width=style.CTRL,
                   fill=tikz.tint("accent", 0.7))


@figure("r1-03-lab-setup", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def lab_setup(a, b):
    # (a) the kit
    a.view(-0.2, 3.0, -0.35, 2.15)
    box(a, 0.2, 0.25)
    box(a, 0.2, 0.75)
    a.arrow((0.55, 1.95), (0.85, 0.02), color="accent", width=style.VECTOR)
    a.label((0.55, 1.95), r"\mu", pos="left", color="accent", gap=3)
    a.text((1.3, 1.11), "scintillator", pos="right", gap=4)
    a.path([(1.3, 0.93), (1.55, 0.93), (1.55, 0.43), (1.3, 0.43)], color="ink", width=style.CTRL)
    a.text((1.55, 0.86), "cable", pos="right", gap=4)
    a.path([(0.2, 0.4), (0.0, 0.4), (0.0, -0.1), (1.9, -0.1), (1.9, 0.05)], color="ink", width=style.CTRL)
    a.path([(0.2, 0.9), (-0.1, 0.9), (-0.1, -0.2), (2.1, -0.2), (2.1, 0.05)], color="ink", width=style.CTRL)
    a.rounded_rect(1.75, 0.05, 2.55, 0.35, 0.04, color="ink", width=ph.PART, fill="white")
    a.text((2.15, 0.35), "power bank", pos="above", gap=4)
    a.caption = "the kit"
    # (b) the two places
    b.view(-1.4, 3.6, -0.35, 2.4)
    ph.ground(b, -0.9, 3.1, 0.0)
    b.polygon([(0.0, 0.0), (0.9, 0.0), (0.9, 1.8), (0.0, 1.8)], fill=tikz.tint("ink", 0.85), color="ink",
              width=ph.PART)
    unit(b, 0.45, 1.8)
    b.text((0.25, 2.12), "roof", pos="left", gap=3)
    unit(b, 2.3, 0.0)
    b.text((2.5, 0.35), "foot", pos="right", gap=3)
    ph.dimension(b, (-0.45, 0.0), (-0.45, 1.8), r"100\;\mathrm{m}", offset=0.0001, ext=False)
    for (x0, y0), (x1, y1) in (((0.85, 2.36), (0.55, 2.0)), ((2.75, 2.36), (2.5, 1.95)), ((1.85, 2.36), (1.65, 1.9))):
        b.arrow((x0, y0), (x1, y1), color="accent", width=style.VECTOR)
    b.arrow((2.05, 0.95), (2.24, 0.22), color="accent", width=style.VECTOR)
    b.caption = "the two places"
