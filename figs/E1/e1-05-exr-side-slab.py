"""E1, Chapter 5, fig:cap-exr-side-slab. Two horizontal plates in side view. A slab with kappa = 3.0 fills the left
half of the area from plate to plate (tinted); the right half has air."""

from phb.figlib import FULL, figure, tint

ALT = ("Two horizontal plates seen from the side. A tinted slab, labelled kappa equals 3.0, fills the space between "
       "them over the left half; the right half is empty and labelled air.")


@figure("e1-05-exr-side-slab", size=(0.6 * FULL, 1.0), alt=ALT)
def exr_side_slab(c):
    c.view(-0.6, 5.0, -0.35, 1.35)
    xa, xb, h = 0.0, 4.0, 1.0
    c.polygon([(xa, 0), ((xa + xb) / 2, 0), ((xa + xb) / 2, h), (xa, h)], fill=tint("accent", 0.8), color="muted",
              width=0.5)
    c.segment((xa, h), (xb, h), color="accent", width=2.4)
    c.segment((xa, 0), (xb, 0), color="ink", width=2.4)
    c.label((xb, h), "+Q", pos="right", color="accent")
    c.label((xb, 0), "-Q", pos="right")
    c.label((1.0, h / 2), r"\kappa = 3.0", pos="center")
    c.text((3.0, h / 2), "air", pos="center")
