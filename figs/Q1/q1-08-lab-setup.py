"""Q1, Chapter 8, fig:bhr-lab-setup. The two set-ups of lab:bhr-sun-and-flame, a sketch not to scale except for the
distance of 25 cm from the slit to the flame, which the steps name. (a) White paper flat in sunlight, the box of the
phone spectrometer in the shade beside it, its slit aimed down at the paper, the Sun behind the box. (b) A candle on a
plate, a salted skewer at the edge of its flame, the box aimed at the flame from the left, a glass of water beside the
plate.
"""

import math

from phb.figlib import FULL, figure, style

ALT = ("Two panels. Panel a: a sheet of paper labelled white paper lies flat on the ground in sunlight, with parallel "
       "rays coming down onto it from the upper left. A box, drawn as a long rectangle with a slit at its lower end, "
       "stands in a grey area labelled shade to the right and points down at the paper. Panel b: a candle on a plate "
       "with its flame. A skewer comes in from the right and its tip touches the edge of the flame. The box points at "
       "the flame from the left at a distance labelled 25 cm. A glass labelled water stands beside the plate.")

DIST = 25.0                                 # cm, from the slit to the flame
SCALE = 0.1                                 # units per cm in panel b
assert f"{DIST:.0f}" == "25"


def box(c, tip, angle_deg: float, length: float = 1.6, width: float = 0.45):
    """The box of the spectrometer: a long rectangle whose short end at tip carries the slit, pointing along angle."""
    u = (math.cos(math.radians(angle_deg)), math.sin(math.radians(angle_deg)))
    n = (-u[1], u[0])
    p = [(tip[0] + s * u[0] * -length + t * n[0] * width / 2, tip[1] + s * u[1] * -length + t * n[1] * width / 2)
         for s, t in ((0, -1), (1, -1), (1, 1), (0, 1))]
    c.polygon(p, fill="white", color="ink", width=style.VECTOR)
    c.segment((tip[0] - n[0] * 0.07, tip[1] - n[1] * 0.07), (tip[0] + n[0] * 0.07, tip[1] + n[1] * 0.07),
              color="accent", width=2.0)
    return p


@figure("q1-08-lab-setup", size=(FULL, 2.3), panels=2, share=True, alt=ALT)
def lab_setup(a, b):
    a.segment((0, 0), (5.0, 0), color="ink", width=style.VECTOR)
    a.region([(3.1, 0), (5.0, 0), (5.0, 2.8), (3.1, 2.8)], color="muted", k=0.8)
    a.text((4.05, 2.8), "shade", pos="below", size="footnotesize")
    a.region([(0.4, 0), (2.4, 0), (2.4, 0.08), (0.4, 0.08)], color="ink", k=0.95, edge="ink", width=style.CTRL)
    a.text((1.4, 0), "white paper", pos="below", size="footnotesize")
    for i in range(4):
        x0 = -0.3 + 0.55 * i
        a.arrow((x0, 2.6), (x0 + 1.25, 0.25), color="#D9A400", width=style.CTRL)
    box(a, (2.75, 0.75), -135)
    b.region([(0.0, 0), (5.0, 0), (5.0, 0.02), (0.0, 0.02)], color="ink", k=0.0)
    b.region([(2.2, 0.02), (3.8, 0.02), (3.7, 0.14), (2.3, 0.14)], color="muted", k=0.7, edge="ink",
             width=style.CTRL)
    b.region([(2.85, 0.14), (3.15, 0.14), (3.15, 1.0), (2.85, 1.0)], color="muted", k=0.95, edge="ink",
             width=style.CTRL)
    b.segment((3.0, 1.0), (3.0, 1.12), color="ink", width=style.CTRL)
    flame = [(3.0 + 0.14 * math.sin(math.pi * k / 40) ** 1.2 * (1 - 0.6 * k / 40), 1.1 + 0.6 * k / 40)
             for k in range(41)]
    left = [(6.0 - x, y) for x, y in reversed(flame)]
    b.polygon(flame + left, fill="#F2B233", color="ink", width=style.CTRL)
    b.segment((3.12, 1.3), (4.9, 1.75), color="ink", width=style.VECTOR)
    b.text((4.9, 1.75), "skewer", pos="above left", size="footnotesize")
    b.region([(4.2, 0.02), (4.65, 0.02), (4.7, 0.75), (4.15, 0.75)], color="accent", k=0.85, edge="ink",
             width=style.CTRL)
    b.text((4.42, 0.02), "water", pos="below", size="footnotesize")
    tip = (3.0 - DIST * SCALE, 1.35)
    box(b, tip, 0)
    b.path([(tip[0], 2.0), (3.0, 2.0)], color="ink", width=style.CTRL, arrow="<->")
    b.label((tip[0] / 2 + 1.5, 2.0), r"25\ \mathrm{cm}", pos="above", size="footnotesize", gap=2)
    b.segment((tip[0], 1.6), (tip[0], 2.1), color="muted", width=style.CONSTR)
    b.segment((3.0, 1.75), (3.0, 2.1), color="muted", width=style.CONSTR)
