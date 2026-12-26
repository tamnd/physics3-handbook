"""E3, Chapter 7, fig:ifr-lab-setup. The kitchen-table Michelson seen from above, not to scale.

A red laser and a short lens send a spreading beam to the beam splitter BS, set at 45 degrees on a heavy board. BS
sends half the light up to the mirror M2, which a screw moves along the beam, and lets half through to the mirror M1,
stuck to the near end of an aluminium rod of length L; the far end of the rod (far from BS) is clamped to the board,
so that M1 moves towards BS by alpha L Delta T as the rod cools. The two returning beams leave BS downwards and make
the rings on a white card; a phone lies against the card with its light sensor at the centre of the rings. The probe
of a thermometer is taped to the middle of the rod. The rays are the centre of the beam; reflection at the 45 degree
splitter turns the direction (dx, dy) into (dy, dx) (asserted).
"""

import numpy as np

from _e3_07 import W, ray
from phb.figlib import figure, style
from phb.figlib import physics as ph
from phb.figlib.tikz import BACK

BS = np.array([1.7, 0.0])          # the centre of the beam splitter
HB = 0.27                          # half its length
M2Y = 1.25                         # the drawn height of M2 above BS
M1X = 3.0                          # the drawn x of M1
L_END = 4.75                       # the drawn x of the clamped end of the rod
ROD_H = 0.08                       # half the drawn width of the rod
CARD_Y = -1.5                      # the drawn y of the card


def reflect(d):
    """The direction after reflection at the splitter, whose face runs along (1, 1)."""
    n = np.array([1.0, -1.0]) / np.sqrt(2)
    d = np.asarray(d, float)
    return d - 2 * (d @ n) * n


assert np.allclose(reflect((1, 0)), (0, 1)) and np.allclose(reflect((-1, 0)), (0, -1))

ALT = ("A sketch, from above and not to scale, of a Michelson interferometer on a heavy board. A laser and a short "
       "lens send the beam to a beam splitter BS at 45 degrees. One beam goes up to the mirror M 2, which a screw "
       "moves. The other beam goes straight on to the mirror M 1, on the end of an aluminium rod of length L. The far "
       "end of the rod is clamped to the board, and a thermometer is taped to its middle. The returning beams go down "
       "to a white card. A phone lies against the card with its light sensor at the centre of the rings.")


def mirror(c, p, along, depth=0.07, half=0.24, back=(0.0, 1.0)):
    """A small mirror at p, its face along `along`, with a thin grey back on the side `back`."""
    p, u, v = np.asarray(p, float), np.asarray(along, float), np.asarray(back, float)
    c.path([p - half * u, p + half * u, p + half * u + depth * v, p - half * u + depth * v], color="ink",
           width=style.CTRL, fill="muted!45", closed=True)
    c.segment(p - half * u, p + half * u, color="ink", width=1.6)


@figure("e3-07-lab-setup", size=(W(1.0), 2.8), alt=ALT)
def lab_setup(c):
    # the board
    c.rounded_rect(1.05, -1.15, 5.15, 2.05, 0.08, color="ink", width=style.CTRL, fill="muted!12", layer=BACK)
    c.text((5.1, -1.1), "board", pos="above left", gap=2)
    # the laser and the lens
    c.path([(-0.55, -0.13), (0.25, -0.13), (0.25, 0.13), (-0.55, 0.13)], color="ink", width=style.VECTOR,
           fill="muted!45", closed=True)
    c.text((-0.15, 0.13), "laser", pos="above", gap=3)
    lx = 0.6
    ys = np.linspace(-0.2, 0.2, 21)
    lens = [(lx + 0.06 * (1 - (y / 0.2) ** 2), y) for y in ys] + [(lx - 0.06 * (1 - (y / 0.2) ** 2), y) for y in ys[::-1]]
    c.region(lens, color="muted", k=0.7, edge="ink", width=style.CTRL)
    c.text((lx, 0.2), "lens", pos="above", gap=3)
    # the beam splitter: a thin plate at 45 degrees
    u = np.array([1.0, 1.0]) / np.sqrt(2)
    nn = np.array([1.0, -1.0]) / np.sqrt(2)
    plate = [BS - HB * u, BS + HB * u, BS + HB * u + 0.05 * nn, BS - HB * u + 0.05 * nn]
    c.region(plate, color="muted", k=0.6, edge="ink", width=style.CTRL)
    c.label(BS + (-0.1, 0.06), r"\mathrm{BS}", pos="above left", gap=2)
    # M2 above BS, with its screw
    m2 = BS + (0.0, M2Y)
    mirror(c, m2, (1.0, 0.0), back=(0.0, 1.0))
    c.label(m2 - (0.24, 0.0), "M_2", pos="left", gap=3)
    mount = [m2 + (-0.16, 0.07), m2 + (0.16, 0.07), m2 + (0.16, 0.22), m2 + (-0.16, 0.22)]
    c.path(mount, color="ink", width=style.CTRL, fill="muted!25", closed=True)
    c.segment(m2 + (0.0, 0.22), m2 + (0.0, 0.58), color="ink", width=1.4)
    for k in range(6):
        y = 0.27 + 0.05 * k
        c.segment(m2 + (-0.05, y), m2 + (0.05, y + 0.03), color="ink", width=style.CONSTR)
    c.path([m2 + (-0.14, 0.58), m2 + (0.14, 0.58), m2 + (0.14, 0.68), m2 + (-0.14, 0.68)], color="ink",
           width=style.CTRL, fill="muted!45", closed=True)
    c.text(m2 + (0.14, 0.45), "screw", pos="right", gap=4)
    # M1 on the rod, the clamp at the far end
    m1 = np.array([M1X, 0.0])
    mirror(c, m1, (0.0, 1.0), back=(1.0, 0.0))
    c.label(m1 + (0.0, 0.24), "M_1", pos="above", gap=3)
    c.path([(M1X + 0.07, -ROD_H), (L_END, -ROD_H), (L_END, ROD_H), (M1X + 0.07, ROD_H)], color="ink",
           width=style.CTRL, fill="muted!30", closed=True)
    c.text((M1X + 0.45, -ROD_H), "rod", pos="below", gap=3)
    c.path([(L_END - 0.2, -0.22), (L_END + 0.12, -0.22), (L_END + 0.12, 0.22), (L_END - 0.2, 0.22)], color="ink",
           width=style.VECTOR, fill="muted!55", closed=True)
    c.text((L_END - 0.04, 0.22), "clamp", pos="above", gap=3)
    ph.dimension(c, (M1X, -0.62), (L_END, -0.62), "L")
    for x in (M1X, L_END):
        c.segment((x, -0.25), (x, -0.7), color="muted", width=style.CONSTR, dash="dotted")
    # the thermometer, its probe taped to the middle of the rod
    xm = 0.5 * (M1X + L_END)
    c.path([(xm - 0.07, -0.12), (xm + 0.07, -0.12), (xm + 0.07, 0.12), (xm - 0.07, 0.12)], color="ink",
           width=style.CONSTR, fill="white", closed=True)
    c.path([(xm, 0.12), (xm, 0.5), (xm + 0.3, 0.75)], color="ink", width=style.CTRL)
    box = [(xm + 0.3, 0.62), (xm + 0.75, 0.62), (xm + 0.75, 0.9), (xm + 0.3, 0.9)]
    c.path(box, color="ink", width=style.VECTOR, fill="white", closed=True)
    c.text((xm + 0.75, 0.9), "thermometer", pos="above left", gap=3)
    # the rays: in to BS, up to M2 and back, on to M1 and back, out to the card
    ray(c, (0.25, 0.0), (lx - 0.06, 0.0), width=style.VECTOR, arrow=False)
    ray(c, (lx + 0.06, 0.0), BS, width=style.VECTOR, at=0.55)
    ray(c, BS + (-0.04, 0.0), m2 + (-0.04, 0.0), width=style.VECTOR, at=0.55)
    ray(c, m2 + (0.04, 0.0), BS + (0.04, 0.0), width=style.VECTOR, at=0.55)
    ray(c, BS + (0.0, 0.04), m1 + (0.0, 0.04), width=style.VECTOR, at=0.55)
    ray(c, m1 + (0.0, -0.04), BS + (0.0, -0.04), width=style.VECTOR, at=0.55)
    # the spreading light on the card, the card and the phone
    cone = [BS + (-0.03, -0.1), BS + (0.03, -0.1), (BS[0] + 0.42, CARD_Y + 0.05), (BS[0] - 0.42, CARD_Y + 0.05)]
    c.region(cone, color="accent", k=0.85)
    ray(c, BS + (0.0, -0.05), (BS[0], CARD_Y + 0.15), width=style.VECTOR, at=0.6)
    c.path([(BS[0] - 0.7, CARD_Y), (BS[0] + 0.7, CARD_Y), (BS[0] + 0.7, CARD_Y - 0.05), (BS[0] - 0.7, CARD_Y - 0.05)],
           color="ink", width=style.CTRL, fill="white", closed=True)
    c.text((BS[0] - 0.7, CARD_Y - 0.03), "card", pos="left", gap=3)
    phone = [(BS[0] - 0.1, CARD_Y + 0.15), (BS[0] + 0.75, CARD_Y + 0.15), (BS[0] + 0.75, CARD_Y),
             (BS[0] - 0.1, CARD_Y)]
    c.path(phone, color="ink", width=style.VECTOR, fill="muted!45", closed=True)
    c.point((BS[0], CARD_Y + 0.15), color="accent", r=1.8)
    c.text((BS[0] + 0.75, CARD_Y + 0.07), "phone", pos="right", gap=3)
    c.text((5.15, -1.55), "not to scale", pos="left", gap=2)
