"""M2, Chapter 3, fig:rsn-tacoma-modes. The two motions of the main span of the Tacoma Narrows bridge on 7 November
1940 [@fuller2000], side views between the towers, not to scale.

Top: the vertical motion of the morning, in nine segments (the report says eight or nine), 36 a minute (0.60 Hz),
with about 3 feet from top to bottom: the deck at rest (dashed) and at one extreme (solid), y = sin(9 pi x/L).
Bottom: the twist after 10 o'clock, in two segments with a node at mid-span, 14 and then 12 a minute (0.23 and
0.20 Hz), up to 35 degrees each way: the near edge (solid) at sin(2 pi x/L) and the far edge (dashed) opposite.
"""

import math

from phb.figlib import FULL, figure, style

L = 9.0

ALT = ("Two side views of the main span between its two towers, not to scale. Top: the deck moves up and down in "
       "nine segments, drawn as a wave with nine half waves over a dashed line at rest; 0.60 hertz. Bottom: the "
       "deck twists in two segments. Its near edge is drawn as one full wave, up in the first half and down in "
       "the second, and its far edge as the opposite wave, so the two edges cross at a node at mid-span; 0.20 "
       "hertz.")


def towers(c, y):
    for x in (0.0, L):
        c.segment((x, y - 0.7), (x, y + 0.8), color="ink", width=2.0)


@figure("m2-03-tacoma-modes", size=(FULL, 2.6), alt=ALT)
def tacoma_modes(c):
    c.view(-0.6, L + 0.6, -2.3, 1.2)
    y1, y2 = 0.3, -1.45
    towers(c, y1)
    c.segment((0, y1), (L, y1), color="muted", width=style.CTRL, dash="dashed")
    c.function(lambda x: y1 + 0.35 * math.sin(9 * math.pi * x / L), 0, L, n=400, color="series1")
    c.text((L / 2, y1 + 0.55), "up and down: 9 segments, 0.60 Hz", pos="above")
    towers(c, y2)
    c.function(lambda x: y2 + 0.45 * math.sin(2 * math.pi * x / L), 0, L, n=300, color="series1")
    c.function(lambda x: y2 - 0.45 * math.sin(2 * math.pi * x / L), 0, L, n=300, color="series2", dash="dashed")
    c.point((L / 2, y2), r=2.0)
    c.text((L / 2, y2 - 0.08), "node", pos="below", size="small")
    c.text((L / 4, y2 + 0.5), "near edge", pos="above", color="series1", size="small")
    c.text((L / 4, y2 - 0.5), "far edge", pos="below", color="series2", size="small")
    c.text((L / 2, y2 + 0.75), "twist: 2 segments, 0.20 Hz", pos="above")
