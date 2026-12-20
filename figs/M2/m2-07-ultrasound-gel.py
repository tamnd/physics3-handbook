"""M2, Chapter 7, fig:trw-ultrasound-gel. Ultrasound at the skin, with an air gap and with a gel.

(a) A layer of air lies between the probe and the skin. Sound that reaches the skin from the air passes into the body
with 4 Z1 Z2/(Z1 + Z2)^2 = 1.0e-3 of its power (ex:trw-ultrasound, with Z/A = rho v: 412 and 1.63e6 kg/(m^2 s)).
(b) A gel of nearly the impedance of tissue (1.48e6 kg/(m^2 s)) fills the gap, and 0.998 of the power passes. The
widths of the arrows follow the powers, except that the thinnest arrow is drawn wider than its 0.1 percent so that it
shows.
"""

from phb.figlib import FULL, figure, style

ALT = ("Two drawings of a probe pressed on skin. (a) A thin gap of air between the probe and the skin. A wide "
       "arrow of sound comes down through the probe; a wide arrow bounces back up at the skin, and only a hair-thin "
       "arrow goes on into the body. (b) The gap is filled with gel. The wide arrow goes on into the body, and only "
       "a hair-thin arrow bounces back.")


def probe(c, gap_fill):
    c.rounded_rect(-0.45, 0.35, 0.45, 1.5, 0.1, color="ink", width=0.8, fill="light")
    c.text((0, 1.25), "probe", pos="center")
    if gap_fill:
        c.polygon([(-0.9, 0.2), (0.9, 0.2), (0.9, 0.35), (-0.9, 0.35)], fill="light", color="muted",
                  width=0.4)
    c.segment((-1.2, 0.2), (1.2, 0.2), color="ink", width=1.2)
    c.text((-1.2, 0.0), "skin", pos="right")


@figure("m2-07-ultrasound-gel", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def gel(a, b):
    probe(a, False)
    a.arrow((-0.12, 1.05), (-0.12, 0.3), color="accent", width=3.0)
    a.arrow((0.12, 0.3), (0.12, 1.05), color="accent", width=3.0)
    a.arrow((-0.12, 0.2), (-0.12, -0.5), color="accent", width=0.3)
    a.text((0.9, 0.45), "air", pos="center")
    a.caption = "with an air gap"
    probe(b, True)
    b.arrow((0, 1.05), (0, -0.5), color="accent", width=3.0)
    b.arrow((0.2, 0.3), (0.2, 0.9), color="accent", width=0.3)
    b.text((0.95, 0.45), "gel", pos="center")
    b.caption = "with a gel"
