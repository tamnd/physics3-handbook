"""R1, Chapter 4, fig:lrt-fizeau-setup and sec:lrt-fizeau-lab. The plan of Fizeau's apparatus of 1851, after the
description on pages 351 and 352 of his paper (data/R1/fizeau-1851). Not to scale: the tubes were 1.487 m long and
5.3 mm wide.

Light from a source falls on an inclined glass plate, which sends it to a lens. The parallel light meets two slits,
one in front of each tube. At the far end a second lens brings both beams to its focus, where a mirror sends each
beam back through the other tube. The water flows to the right in the upper tube and to the left in the lower one.
The solid beam goes out through the upper tube and comes back through the lower one, so it moves with the flow in
both; the dashed beam moves against the flow in both. The returning beams pass the plate and meet in the eyepiece.
"""

import math

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

X0, X1 = 1.45, 4.55               # the ends of the tubes
YT = 0.42                         # the height of the axis of each tube
HT = 0.13                         # the half width of a tube
XL1, XL2 = 0.95, 4.85             # the two lenses
XM = 5.45                         # the mirror, at the focus of the second lens
XP = 0.35                         # the glass plate
XE = -0.35                        # the eyepiece
XS = 1.2                          # the slits
DY = 0.06                         # the solid beam runs DY outside the axis of a tube, the dashed one DY inside

ALT = ("A plan of Fizeau's apparatus. Two long tubes of water lie side by side, the water flowing to the right in "
       "the upper tube and to the left in the lower one. At the left, light from a source below the axis falls on "
       "an inclined glass plate and goes on to a lens, which makes it parallel; two slits let one beam into each "
       "tube. At the right, a second lens brings the beams to its focus, where a small mirror sends each beam back "
       "through the other tube. The beam drawn solid goes out through the upper tube and back through the lower "
       "one, with the flow both times. The beam drawn dashed goes out through the lower tube and back through the "
       "upper one, against the flow both times. Both return through the plate to an eyepiece on the axis at the "
       "left. A dimension line marks the length of a tube, 1.487 metres.")


def lens(c, x, h=0.72, w=0.07):
    """A thin converging lens at x, of half height h and half thickness w at its centre."""
    pts = [(x + w * math.cos(math.pi * k / 20 - math.pi / 2), h * math.sin(math.pi * k / 20 - math.pi / 2))
           for k in range(21)]
    pts += [(2 * x - px, py) for px, py in reversed(pts)]
    c.polygon(pts, color="ink", width=ph.PART, fill=tint("accent", 0.85))


@figure("r1-04-fizeau-setup", size=(FULL, 2.3), alt=ALT)
def fizeau_setup(c):
    c.view(-0.75, 6.0, -1.25, 1.2)
    # the tubes and the water
    for s, d in ((1, 1), (-1, -1)):
        y = s * YT
        c.rounded_rect(X0, y - HT, X1, y + HT, 0.03, color="ink", width=ph.PART, fill=tint("accent", 0.9))
        xa, xb = (2.6, 3.3) if d > 0 else (3.3, 2.6)
        c.arrow((xa, y + s * (HT + 0.12)), (xb, y + s * (HT + 0.12)), color="ink", width=style.VECTOR)
        c.text((3.3 if d > 0 else 2.6, y + s * (HT + 0.12)), "water", pos="right" if d > 0 else "left", gap=4)
    # the optics
    lens(c, XL1)
    lens(c, XL2)
    c.text((XL1, 0.72), "lens", pos="above", gap=3)
    c.text((XL2, 0.72), "lens", pos="above", gap=3)
    c.segment((XM, -0.2), (XM, 0.2), color="ink", width=2.2)
    c.text((XM, -0.2), "mirror", pos="below", gap=4)
    for y0, y1 in ((-0.75, -YT - 0.1), (-YT + 0.1, YT - 0.1), (YT + 0.1, 0.75)):
        c.segment((XS, y0), (XS, y1), color="ink", width=2.0)
    c.text((XS, -0.75), "slits", pos="below", gap=3)
    c.segment((XP - 0.22, -0.22), (XP + 0.22, 0.22), color="ink", width=1.6)
    c.text((XP - 0.1, 0.22), "glass plate", pos="above", gap=4)
    c.point((XP, -1.0), color="accent", r=3.0)
    c.text((XP, -1.0), "source", pos="left", gap=6)
    c.segment((XP, -1.0), (XP, 0.0), color="accent", width=style.CTRL)
    c.rounded_rect(XE - 0.25, -0.09, XE, 0.09, 0.02, color="ink", width=ph.PART, fill="white")
    c.text((XE - 0.12, -0.09), "eyepiece", pos="below", gap=4)
    c.segment((XE, 0.0), (XP, 0.0), color="accent", width=style.CTRL)
    # the two beams: out through one tube, back through the other
    for y_out, dash in ((YT + DY, None), (-(YT - DY), "dashed")):
        kw = {"color": "accent", "width": style.VECTOR}
        if dash:
            kw["dash"] = dash
        c.path([(XP, 0.0), (XL1, y_out), (XL2, y_out), (XM, 0.0), (XL2, -y_out), (XL1, -y_out), (XP, 0.0)], **kw)
        c.arrow((2.0, y_out), (2.3, y_out), color="accent", width=style.VECTOR)
        c.arrow((2.3, -y_out), (2.0, -y_out), color="accent", width=style.VECTOR)
    ph.dimension(c, (X0, -1.05), (X1, -1.05), r"1.487\ \mathrm{m}", offset=-0.0001, ext=False)
