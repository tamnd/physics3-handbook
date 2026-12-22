"""S14, Chapter 6, fig:inr-coin-card. Inertia with a coin. (a) A coin rests on a playing card that lies on a glass,
and a finger is about to flick the card (the arrow of the flick). (b) The card flies off to the right, tilting; the coin
keeps its velocity of zero along the table and drops straight down into the glass (its first place dashed, its path
dotted). A sketch from the side, no scale.
"""

from _s14_06a import card, coin, glass, open_arrow

from phb.figlib import figure, style
from phb.figlib import physics as ph

GW, GH = 0.55, 0.75     # the glass
CL = 1.0                # the card

ALT = ("Two panels. (a) A glass stands on a table with a playing card on top of it and a coin on the card, above the "
       "opening. An arrow on the left marks the flick of a finger on the edge of the card. (b) The card flies off to "
       "the right with an open arrow for its velocity, and the coin falls straight down into the glass. A dashed "
       "outline shows where the coin was.")


@figure("s14-06-coin-card", size=(5.2, 1.8), panels=2, alt=ALT)
def coin_card(a, b):
    for c in (a, b):
        ph.ground(c, -1.15, 1.75, 0.0)
        glass(c, 0.0, 0.0, w=GW, h=GH)
    # (a)
    card(a, -CL / 2, CL / 2, GH)
    coin(a, 0.0, GH + 0.025)
    a.arrow((-1.05, GH + 0.012), (-CL / 2 - 0.04, GH + 0.012), color="ink", width=ph.FORCE)
    a.text((-0.85, GH + 0.05), "flick", pos="above")
    a.text((0.12, GH + 0.08), "coin", pos="above right")
    a.text((CL / 2, GH + 0.03), "card", pos="right")
    a.text((GW / 2 + 0.02, 0.35), "glass", pos="right")
    # (b)
    card(b, 0.95, 0.95 + CL, GH - 0.12, angle=-12.0)
    open_arrow(b, (1.05, GH + 0.18), (1.6, GH + 0.18), w=0.03, head=0.13)
    b.path([(-0.09, GH + 0.025), (0.09, GH + 0.025), (0.09, GH + 0.065), (-0.09, GH + 0.065)], color="muted",
           width=style.CONSTR, closed=True, dash="dashed")
    coin(b, 0.0, GH * 0.45)
    b.path([(0.0, GH + 0.0), (0.0, GH * 0.45 + 0.07)], color="muted", width=style.CONSTR, dash="dotted")
