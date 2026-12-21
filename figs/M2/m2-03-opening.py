"""M2, Chapter 3, fig:rsn-opening. The two bridges of the chapter.

(a) The London Millennium Bridge seen from above, after [@dallard2001]: spans of 81 m (north), 144 m (centre) and
108 m (south), a deck 4 m wide. On 10 June 2000 a crowd of up to 2000 walkers made the deck sway sideways: the central
span at a little under 0.5 Hz and 1.0 Hz (its first and second lateral modes), the south span at about 0.8 Hz. The
dashed outline is the first lateral mode of the central span and of the south span, drawn with a sway far larger than
the real one (tens of millimetres) so that it shows.
(b) A section across the deck of the Tacoma Narrows bridge on 7 November 1940, after [@fuller2000]: a deck 39 ft
(11.9 m) between the cables, with plate girders 8 ft (2.4 m) high at its edges, twisted by 35 degrees in a wind of 40
to 45 miles an hour (about 70 km/h), 12 twists a minute.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style

SPANS = (81.0, 144.0, 108.0)     # m, north, centre, south [dallard2001]
WIDTH = 4.0                      # m, the deck
DECK_FT, GIRDER_FT = 39.0, 8.0   # Tacoma [fuller2000]
TWIST = 35.0                     # degrees each way
FT = 0.3048
assert round(DECK_FT * FT, 1) == 11.9 and round(GIRDER_FT * FT, 1) == 2.4

ALT = ("Two drawings. The first is the Millennium Bridge seen from above: a long thin deck over three spans of 81, "
       "144 and 108 metres, crowded with walkers. It crosses the river from the north bank to the south bank. A "
       "dashed outline shows the deck bowed sideways in the central span, at a little under 0.5 and at 1.0 hertz, "
       "and in the south span, at 0.8 hertz. The second is a section across the deck of the Tacoma Narrows bridge, "
       "11.9 metres wide with a girder 2.4 metres high at each edge. The deck is tilted 35 degrees from the "
       "horizontal, with the wind blowing at it from the left at about 70 kilometres an hour.")


@figure("m2-03-opening", size=(FULL, 2.3), panels=2, ratios=(1.75, 1.0), share=False, alt=ALT)
def opening(a, b):
    s = 1 / 40.0                                     # drawing units per metre along the bridge
    w = 0.32                                         # half width of the deck in the drawing (not to scale)
    xs = np.cumsum((0.0,) + SPANS) * s               # piers and banks
    L = xs[-1]
    # the river flows across the bridge; the banks are at its two ends, north on the left
    for x0, x1 in ((-0.9, 0.0), (L, L + 0.9)):
        a.region([(x0, -1.2), (x1, -1.2), (x1, 1.2), (x0, 1.2)], color="muted", k=0.85)
    a.text((-0.45, 1.2), "north bank", pos="above")
    a.text((L + 0.45, 1.2), "south bank", pos="above")
    a.text((xs[1] / 2 + 0.05, -0.78), "river Thames")
    a.polygon([(0, -w), (L, -w), (L, w), (0, w)], color="ink", width=style.CURVE)
    for x in xs[1:-1]:
        a.polygon([(x - 0.06, -w - 0.12), (x + 0.06, -w - 0.12), (x + 0.06, w + 0.12), (x - 0.06, w + 0.12)],
                  fill="light", color="ink", width=style.AXIS)
    # the sway: first lateral mode of the centre and of the south span, much enlarged
    amp = 0.3
    for i in (1, 2):
        x0, x1 = xs[i], xs[i + 1]
        t = np.linspace(0, 1, 60)
        dy = amp * np.sin(math.pi * t)
        top = np.stack([x0 + (x1 - x0) * t, w + dy], axis=1)
        bot = np.stack([x0 + (x1 - x0) * t, -w + dy], axis=1)
        a.path(top, color="accent", width=style.VECTOR, dash="dashed")
        a.path(bot, color="accent", width=style.VECTOR, dash="dashed")
        xm = (x0 + x1) / 2
        a.arrow((xm, -w - 0.1), (xm, -w - 0.5), color="accent", width=style.VECTOR, both=True)
    a.label(((xs[1] + xs[2]) / 2, -w - 0.5), r"0.48\ \text{Hz},\ 1.0\ \text{Hz}", pos="below", color="accent")
    a.label(((xs[2] + xs[3]) / 2, -w - 0.5), r"0.8\ \text{Hz}", pos="below", color="accent")
    rng = np.random.default_rng(7)
    for _ in range(90):
        x = rng.uniform(0.08, L - 0.08)
        y = rng.uniform(-0.7 * w, 0.7 * w)
        a.point((x, y), r=0.9, color="ink")
    for i, sp in enumerate(SPANS):
        a.label(((xs[i] + xs[i + 1]) / 2, w + 0.34), rf"{sp:.0f}\ \text{{m}}", pos="above")
    a.view(-1.0, L + 1.0, -1.3, 1.55)
    a.caption = "the Millennium Bridge, 10 June 2000"
    # (b) the Tacoma deck, twisted
    half, g = DECK_FT * FT / 2, GIRDER_FT * FT
    th = math.radians(TWIST)
    R = np.array([[math.cos(th), -math.sin(th)], [math.sin(th), math.cos(th)]])
    def rot(p):
        return R @ np.asarray(p, float)
    b.segment((-half - 1.5, 0), (half + 1.5, 0), color="muted", width=style.CTRL, dash="dashed")
    deck = [rot(p) for p in ((-half, 0.0), (half, 0.0))]
    b.path(deck, color="ink", width=2.2)
    for sgn in (-1, 1):
        b.path([rot((sgn * half, g / 2)), rot((sgn * half, -g / 2))], color="ink", width=2.2)
    b.angle((0, 0), (half + 1, 0), rot((half + 1, 0)), label=r"35^\circ", r=26)
    for y in (-2.5, 0.0, 2.5):
        b.arrow((-half - 4.2, y + 1.0), (-half - 2.2, y + 1.0), color="muted", width=style.VECTOR)
    b.text((-half - 3.2, 5.0), "wind, 70 km/h", pos="center")
    b.view(-half - 4.6, half + 1.8, -5.0, 5.6)
    b.caption = "Tacoma Narrows, 7 November 1940"
