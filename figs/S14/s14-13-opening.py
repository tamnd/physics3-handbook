"""S14, Chapter 13, fig:nla-opening (index). Two bottles of water on one string over two pulleys that hang from a broom
handle, as in the lab of the chapter (lab:nla-atwood-bottles), seen from the front, not to scale. The heavier bottle 2
falls and the lighter bottle 1 rises. Pale images show bottle 2 at equal intervals of time after the start, as a
strobe photograph would: the drops from the start grow as 1, 4, 9, 16 (x = a t^2 / 2), STEP drawing units for the
first one, so the gaps grow as 3, 5, 7.
Bottle 1 started on the cushion and is drawn at its last position, with a pale image at the start. A metre stick
stands beside the path of bottle 2.
"""

from _s14_03a import acc_arrow
from _s14_13a import bottle

from phb.figlib import figure, style
from phb.figlib import physics as ph

ALT = ("A broom handle lies across the tops of two tall supports. Two small pulleys hang from it, and one string "
       "runs over both. On the left the string holds a bottle of water, marked bottle 1, high up, with a thin "
       "arrow beside it pointing up, marked a. A pale image of the same bottle stands on a cushion at the bottom. "
       "On the right the string holds a second bottle of water, marked bottle 2, low down above the cushion, with "
       "a thin arrow beside it pointing down, marked a. Above it are three pale images of bottle 2, with gaps "
       "between them that grow from top to bottom. A metre stick stands upright beside the path of bottle 2.")

STEP = 0.12              # the drop of bottle 2 in the first interval
H = 0.36                 # the height of a bottle
BW = 0.19                # the width of a bottle
YC = 0.12                # the top of the cushion
YR = 3.0                 # the broom handle
XP, RP = 0.45, 0.09      # the pulleys
XB = XP + RP             # the strings and the bottles
X_STICK = 1.08


@figure("s14-13-opening", size=(4.6, 3.4), alt=ALT)
def opening(c):
    ph.ground(c, -1.72, 1.72, 0.0)
    # the supports and the broom handle
    for x in (-1.58, 1.58):
        c.path([(x - 0.03, 0.0), (x + 0.03, 0.0), (x + 0.03, YR), (x - 0.03, YR)], color="ink",
               width=style.VECTOR, closed=True, fill="muted!20")
    c.rounded_rect(-1.66, YR, 1.66, YR + 0.09, 0.04, color="ink", width=style.VECTOR, fill="muted!40")
    c.text((-0.9, YR + 0.09), "broom handle", pos="above", gap=3)
    # the cushion
    c.rounded_rect(-0.85, 0.0, 0.85, YC, 0.05, color="ink", width=style.VECTOR, fill="muted!25")
    c.text((-0.85, YC), "cushion", pos="above left", gap=3)
    # the pale images first, so that the string and the bottles go over them
    start2 = YR - 0.55
    tops2 = [start2 - STEP * k * k for k in range(1, 5)]
    for y in tops2[:3]:
        bottle(c, (XB, y), w=BW, h=H, ghost=True)
    top1_start = YC + 0.02 + H
    top1 = top1_start + (start2 - tops2[3])
    bottle(c, (-XB, top1_start), w=BW, h=H, ghost=True)
    # the pulleys, the string and the bottles at the last image
    left = ph.pulley(c, (-XP, YR - 0.25), r=RP, support=(-XP, YR))
    right = ph.pulley(c, (XP, YR - 0.25), r=RP, support=(XP, YR))
    ytop = YR - 0.25 + RP
    ph.rope_over(c, left, (-XB, top1), (XP, ytop))
    ph.rope_over(c, right, (-XP, ytop), (XB, tops2[3]))
    m1, _ = bottle(c, (-XB, top1), w=BW, h=H)
    m2, b2 = bottle(c, (XB, tops2[3]), w=BW, h=H)
    c.text((-XB - 0.1, m1[1]), "bottle 1", pos="left", gap=3)
    c.text((XB - 0.1, m2[1]), "bottle 2", pos="left", gap=3)
    acc_arrow(c, (-0.28, m1[1] - 0.2), (-0.28, m1[1] + 0.2))
    c.label((-0.28, m1[1]), "a", pos="right", gap=3)
    acc_arrow(c, (0.83, m2[1] + 0.3), (0.83, m2[1] - 0.1))
    c.label((0.83, m2[1] + 0.1), "a", pos="right", gap=3)
    # the metre stick
    c.path([(X_STICK - 0.04, 0.0), (X_STICK + 0.04, 0.0), (X_STICK + 0.04, 2.6), (X_STICK - 0.04, 2.6)],
           color="ink", width=style.VECTOR, closed=True, fill="white")
    for k in range(26):
        y = 0.1 * k
        c.path([(X_STICK - 0.04, y), (X_STICK - 0.04 + (0.05 if k % 5 == 0 else 0.025), y)], color="ink",
               width=style.CONSTR)
    c.text((X_STICK, 2.6), "metre stick", pos="above", gap=3)
    c.view(-1.75, 1.75, -0.1, YR + 0.3)
