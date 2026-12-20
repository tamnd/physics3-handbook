"""E1, Chapter 9, fig:mmt-predict. A strong magnet and five small objects hung on threads at the same distance from
it: an iron paper clip, a copper coin, a ball of aluminium foil, a grape and a gold ring. The
reader predicts which are pulled, which are pushed and which do not move. The figure does not give the answers."""

import numpy as np
from _e1_09 import magnet

from phb.figlib import WIDE, figure, style, tint

ALT = ("A large magnet stands at the bottom, north face up. Above it, five small objects hang on threads at the same "
       "height: an iron paper clip, a copper coin, a ball of aluminium foil, a grape and a gold ring. Each "
       "has a question mark.")

XS = [-3.2, -1.6, 0.0, 1.6, 3.2]
Y = 1.2


@figure("e1-09-predict", size=(WIDE, 2.0), alt=ALT)
def predict(c):
    c.view(-4.3, 4.3, -1.25, 3.0)
    magnet(c, -3.9, -1.0, 3.9, 0.2, north_up=True)
    c.path([(-4.1, 2.85), (4.1, 2.85)], color="ink", width=style.VECTOR)
    for x in XS:
        c.segment((x, 2.85), (x, Y + 0.35), color="muted", width=style.GRID)
    grey = tint("muted", 0.55)
    # iron clip
    x = XS[0]
    clip = [(x - 0.12, Y + 0.35), (x - 0.12, Y - 0.25), (x + 0.12, Y - 0.25), (x + 0.12, Y + 0.25),
            (x - 0.05, Y + 0.25), (x - 0.05, Y - 0.12)]
    c.path(clip, color="ink", width=style.VECTOR)
    # copper coin, seen edge on as a flat disc
    x = XS[1]
    c.path([(x - 0.35, Y + 0.35), (x + 0.35, Y + 0.35), (x + 0.35, Y + 0.25), (x - 0.35, Y + 0.25)], color="ink",
           width=style.CTRL, closed=True, fill=tint("accent", 0.6))
    # aluminium foil ball
    x = XS[2]
    t = np.linspace(0, 2 * np.pi, 13)[:-1]
    r = 0.2 * (1 + 0.18 * np.cos(3 * t) + 0.1 * np.sin(5 * t))
    c.path(np.column_stack([x + r * np.cos(t), Y + 0.15 + r * np.sin(t)]), color="ink", width=style.CTRL,
           closed=True, fill=tint("muted", 0.8))
    # grape
    x = XS[3]
    c.circle((x, Y + 0.12), 0.24, color="ink", width=style.CTRL, fill=grey)
    # gold ring, seen face on
    x = XS[4]
    c.circle((x, Y + 0.12), 0.22, color="ink", width=style.CURVE + 1.0)
    c.circle((x, Y + 0.12), 0.22, color=tint("muted", 0.5), width=style.CURVE)
    names = ["iron clip", "copper coin", "aluminium", "grape", "gold ring"]
    for x, n in zip(XS, names):
        c.text((x, Y - 0.42), n, pos="below", color="mutedtext")
        c.label((x + 0.42, Y + 0.2), "?", pos="center", color="accent", gap=0, math=False)
