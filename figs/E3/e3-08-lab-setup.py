"""E3, Chapter 8, fig:coh-lab-setup. The set-up of lab:coh-led-coherence seen from above, not to scale.

The Michelson of the kitchen-table lab of Chapter 7 (fig:ifr-lab-setup, drawn in the same way): a red LED of 5 mm
shines through a pinhole pricked in kitchen foil and a short lens onto the beam splitter BS, set at 45 degrees. BS
sends half the light up to the mirror M2, which the screw of the kit moves along the beam (1 um for each division),
and lets half through to the fixed mirror M1 on its mount. The two returning beams leave BS downwards and make the
fringes on a white card; a phone lies against the card with its light sensor at the centre of the fringes. A laser
pointer, drawn dashed below the LED, can take the place of the LED. The rays are the centre of the beam; reflection
at the 45 degree splitter turns the direction (dx, dy) into (dy, dx) (asserted).
"""

import numpy as np

from _e3_07 import W, ray
from phb.figlib import figure, style

BS = np.array([1.25, 0.0])         # the centre of the beam splitter
HB = 0.27                          # half its length
M2Y = 1.15                         # the drawn height of M2 above BS
M1X = 2.6                          # the drawn x of M1
CARD_Y = -1.4                      # the drawn y of the card
LED_X = -1.15                      # the drawn x of the tip of the LED
FOIL_X = -0.75                     # the drawn x of the foil
LENS_X = -0.3                      # the drawn x of the lens


def reflect(d):
    """The direction after reflection at the splitter, whose face runs along (1, 1)."""
    n = np.array([1.0, -1.0]) / np.sqrt(2)
    d = np.asarray(d, float)
    return d - 2 * (d @ n) * n


assert np.allclose(reflect((1, 0)), (0, 1)) and np.allclose(reflect((-1, 0)), (0, -1))

ALT = ("A sketch, from above and not to scale, of a Michelson interferometer lit by an LED. The LED shines through a "
       "pinhole in kitchen foil and a short lens onto a beam splitter BS at 45 degrees. A laser pointer, drawn dashed "
       "below the LED, can take its place. One beam goes up to the mirror M 2, which the screw of the kit moves along "
       "the beam. The other beam goes straight on to the fixed mirror M 1. The returning beams go down to a white "
       "card, where a phone lies with its light sensor at the centre of the fringes.")


def mirror(c, p, along, depth=0.07, half=0.24, back=(0.0, 1.0)):
    """A small mirror at p, its face along `along`, with a thin grey back on the side `back`."""
    p, u, v = np.asarray(p, float), np.asarray(along, float), np.asarray(back, float)
    c.path([p - half * u, p + half * u, p + half * u + depth * v, p - half * u + depth * v], color="ink",
           width=style.CTRL, fill="muted!45", closed=True)
    c.segment(p - half * u, p + half * u, color="ink", width=1.6)


def box(c, x0, y0, x1, y1, **kw):
    kw.setdefault("color", "ink")
    kw.setdefault("width", style.CTRL)
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, **kw)


@figure("e3-08-lab-setup", size=(W(1.0), 2.6), alt=ALT)
def lab_setup(c):
    # the LED: two leads, a body and a round dome
    for y in (-0.04, 0.04):
        c.segment((LED_X - 0.55, y), (LED_X - 0.3, y), color="ink", width=style.CTRL)
    t = np.linspace(-np.pi / 2, np.pi / 2, 19)
    dome = [(LED_X - 0.1 + 0.1 * np.cos(a), 0.1 * np.sin(a)) for a in t]
    c.path([(LED_X - 0.3, 0.1), (LED_X - 0.3, -0.1)] + dome, color="ink", width=style.VECTOR, fill="accent!25",
           closed=True)
    c.text((LED_X - 0.2, 0.1), "LED", pos="above", gap=3)
    # the laser pointer, dashed: it can take the place of the LED
    box(c, LED_X - 0.75, -0.78, LED_X, -0.66, width=style.VECTOR, dash="dashed")
    c.text((LED_X - 0.75, -0.78), "laser pointer (in place of the LED)", pos="below right", gap=3)
    # the foil with its pinhole
    for s in (1, -1):
        c.segment((FOIL_X, 0.035 * s), (FOIL_X, 0.24 * s), color="ink", width=1.4)
    c.text((FOIL_X, -0.24), "pinhole in foil", pos="below", gap=3)
    # the lens
    ys = np.linspace(-0.2, 0.2, 21)
    lens = ([(LENS_X + 0.06 * (1 - (y / 0.2) ** 2), y) for y in ys]
            + [(LENS_X - 0.06 * (1 - (y / 0.2) ** 2), y) for y in ys[::-1]])
    c.region(lens, color="muted", k=0.7, edge="ink", width=style.CTRL)
    c.text((LENS_X, 0.2), "lens", pos="above", gap=3)
    # the beam splitter: a thin plate at 45 degrees
    u = np.array([1.0, 1.0]) / np.sqrt(2)
    nn = np.array([1.0, -1.0]) / np.sqrt(2)
    plate = [BS - HB * u, BS + HB * u, BS + HB * u + 0.05 * nn, BS - HB * u + 0.05 * nn]
    c.region(plate, color="muted", k=0.6, edge="ink", width=style.CTRL)
    c.label(BS + (-0.1, 0.06), r"\mathrm{BS}", pos="above left", gap=2)
    # M2 above BS, on the screw of the kit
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
    # M1, fixed on its mount
    m1 = np.array([M1X, 0.0])
    mirror(c, m1, (0.0, 1.0), back=(1.0, 0.0))
    box(c, M1X + 0.07, -0.16, M1X + 0.22, 0.16, fill="muted!25")
    c.label(m1 + (0.0, 0.24), "M_1", pos="above", gap=3)
    # the rays: LED to BS, up to M2 and back, on to M1 and back, out to the card
    ray(c, (LED_X, 0.0), (FOIL_X, 0.0), width=style.VECTOR, arrow=False)
    ray(c, (FOIL_X, 0.0), (LENS_X - 0.06, 0.0), width=style.VECTOR, arrow=False)
    ray(c, (LENS_X + 0.06, 0.0), BS, width=style.VECTOR, at=0.55)
    ray(c, BS + (-0.04, 0.0), m2 + (-0.04, 0.0), width=style.VECTOR, at=0.55)
    ray(c, m2 + (0.04, 0.0), BS + (0.04, 0.0), width=style.VECTOR, at=0.55)
    ray(c, BS + (0.0, 0.04), m1 + (0.0, 0.04), width=style.VECTOR, at=0.55)
    ray(c, m1 + (0.0, -0.04), BS + (0.0, -0.04), width=style.VECTOR, at=0.55)
    # the spreading light on the card, the card and the phone with its light sensor
    cone = [BS + (-0.03, -0.1), BS + (0.03, -0.1), (BS[0] + 0.35, CARD_Y + 0.05), (BS[0] - 0.35, CARD_Y + 0.05)]
    c.region(cone, color="accent", k=0.85)
    ray(c, BS + (0.0, -0.05), (BS[0], CARD_Y + 0.15), width=style.VECTOR, at=0.6)
    box(c, BS[0] - 0.7, CARD_Y - 0.05, BS[0] + 0.7, CARD_Y, fill="white")
    c.text((BS[0] - 0.7, CARD_Y - 0.03), "card", pos="left", gap=3)
    box(c, BS[0] - 0.1, CARD_Y, BS[0] + 0.75, CARD_Y + 0.15, width=style.VECTOR, fill="muted!45")
    c.point((BS[0], CARD_Y + 0.15), color="accent", r=1.8)
    c.text((BS[0] + 0.75, CARD_Y + 0.07), "phone with light sensor", pos="right", gap=3)
    c.text((M1X + 0.5, CARD_Y - 0.35), "not to scale", pos="left", gap=2)
