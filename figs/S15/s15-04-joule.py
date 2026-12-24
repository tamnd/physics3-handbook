"""S15, Chapter 4, fig:cen-joule (xp:cen-joule, sec:cen-friction). Joule's apparatus of 1850, simplified from his
description [joule1850] and drawn not to scale: a copper can of water on the floor, cut open to show the paddle
wheel: arms on the upright axle (turning) between fixed vanes that reach in from the wall. The axle rises to a drum
above the can. A cord leaves each side of the drum, runs level to a pulley on a post, over it and down to a lead
weight; a short arrow beside each weight shows that it falls. A thermometer dips into the water. Words name the
parts. Only grey and the blue tint of the water: no force and no store colour is meant.
"""

from phb.figlib import figure, style
from phb.figlib import physics as ph

W = 0.62                       # the half width of the can
H = 1.0                        # the height of the can
YD = 1.62                      # the middle of the drum
XP = 1.75                      # the pulleys
RP = 0.14
YP = YD + 0.12 - RP            # the axles of the pulleys: the cords leave the top of the drum level

ALT = ("A side view of Joule's apparatus, not to scale. In the middle a can of water stands on the floor, drawn cut "
       "open. An upright axle runs down its middle, carrying three levels of arms that reach almost to the wall; "
       "between them, two levels of fixed vanes reach in from the wall. Above the can the axle carries a drum. From "
       "each side of the drum a cord runs level to a pulley, passes over it and hangs down to a weight. Each pulley turns on a level arm at the top of a post. "
       "A short arrow beside each weight points down. A thermometer dips into the water. Labels name the drum, a "
       "pulley, a weight, the arms, a fixed vane, the water and the thermometer.")


@figure("s15-04-joule", size=(5.0, 2.6), alt=ALT)
def joule(c):
    ph.ground(c, -XP - 0.55, XP + 0.55, 0.0)
    # the can, cut open, and the water
    c.path([(-W, 0.0), (W, 0.0), (W, H), (-W, H)], color=None, fill="series1!12")
    c.path([(-W, 0.86), (W, 0.86)], color="series1", width=style.CTRL)
    c.path([(-W, H), (-W, 0.0), (W, 0.0), (W, H)], color="ink", width=style.CURVE)
    c.path([(-W - 0.04, H), (W + 0.04, H)], color="ink", width=style.VECTOR)
    # the axle, the arms and the fixed vanes
    c.path([(0.0, 0.08), (0.0, YD + 0.22)], color="ink", width=style.CURVE)
    for y in (0.2, 0.46, 0.72):
        c.path([(-W + 0.08, y - 0.03), (W - 0.08, y - 0.03), (W - 0.08, y + 0.03), (-W + 0.08, y + 0.03)],
               color="ink", width=style.CTRL, closed=True, fill="muted!60")
    for y in (0.33, 0.59):
        for s in (-1, 1):
            c.path([(s * W, y - 0.025), (s * 0.16, y - 0.025), (s * 0.16, y + 0.025), (s * W, y + 0.025)],
                   color="ink", width=style.CTRL, closed=True, fill="white")
    # the drum and the cords to the pulleys and the weights
    c.path([(-0.13, YD - 0.12), (0.13, YD - 0.12), (0.13, YD + 0.12), (-0.13, YD + 0.12)], color="ink",
           width=style.VECTOR, closed=True, fill="muted!35")
    for s in (-1, 1):
        cx = s * XP
        xq = cx - s * 0.32       # the post stands inside the pulley; a level arm holds the axle
        c.path([(xq, 0.0), (xq, YP), (cx, YP)], color="ink", width=style.VECTOR)
        ph.pulley(c, (cx, YP), r=RP)
        ph.rope(c, [(s * 0.13, YD + 0.12), (cx, YP + RP)])
        c.arc((cx, YP), RP, 90, 0 if s > 0 else 180, color="ink", width=style.VECTOR)
        xw = cx + s * RP
        yw = 0.62
        ph.rope(c, [(xw, YP), (xw, yw + 0.3)])
        c.path([(xw - 0.13, yw), (xw + 0.13, yw), (xw + 0.13, yw + 0.3), (xw - 0.13, yw + 0.3)], color="ink",
               width=style.VECTOR, closed=True, fill="muted!70")
        c.arrow((xw + s * 0.25, yw + 0.28), (xw + s * 0.25, yw - 0.02), color="ink", width=style.VECTOR)
    # the thermometer
    c.path([(0.36, 0.82), (0.36, 1.38)], color="ink", width=style.VECTOR)
    c.path([(0.4, 0.82), (0.4, 1.38)], color="ink", width=style.VECTOR)
    c.circle((0.38, 0.8), 0.04, color="ink", width=style.VECTOR, fill="muted!80")
    # the words
    c.text((0.2, YD + 0.05), "drum", pos="right")
    c.text((-XP, YP + RP + 0.04), "pulley", pos="above")
    c.text((-XP - RP, 0.58), "weight", pos="below")
    c.text((XP + RP, 0.58), "weight", pos="below")
    c.text((0.44, 1.3), "thermometer", pos="right")
    c.text((-W - 0.06, 0.72), "arms", pos="left")
    c.text((-W - 0.06, 0.33), "fixed vane", pos="left")
    c.text((W + 0.06, 0.2), "water", pos="right")
