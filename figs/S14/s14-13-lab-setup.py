"""S14, Chapter 13, fig:nla-lab-setup (lab:nla-atwood-bottles). The set-up seen from the front, not to scale: a broom
handle across the tops of two tall supports (about 1.8 m up); two pulleys hang from it; one string runs from the cap
of the light bottle 1, which stands on a cushion, up over the first pulley, across to the second and down to the cap
of the heavy bottle 2, which hangs 0.80 m above the cushion (FALL of _s14_13d). A metre stick is taped upright to the
right support beside the path of bottle 2. The phone, which stands about 2 m in front of the bottles on a stack of
books, is drawn at the left side.
"""

from phb.figlib import figure, style
from phb.figlib import physics as ph

YR = 1.80                # the broom handle
XS = 0.80                # the inner faces of the supports
XP, YP, RP = 0.17, 1.66, 0.05        # the pulleys
XB, HW = XP + RP, 0.045              # the bottles: x of their middles, half width
YC = 0.10                # the top of the cushion
B1, B2 = YC, YC + 0.80   # the bottoms of the bottles
BH = 0.31                # the height of a bottle

ALT = ("A front view of the set-up, not to scale. A broom handle, marked broom handle, lies across the tops of two "
       "tall supports; the left one is marked support. Two small wheels, each marked pulley, hang from the handle "
       "on short bars. A string, marked string, runs from the cap of a bottle on a cushion, marked bottle 1, up "
       "over the left pulley, across to the right pulley and down to the cap of a second bottle, marked bottle 2, "
       "which hangs high above the cushion. A metre stick, marked metre stick, is taped upright to the right "
       "support beside the path of bottle 2. The cushion is marked cushion. At the far left a phone, marked phone, "
       "stands on a stack of books.")


def bottle(c, x, y0):
    """A bottle of water standing upright with its bottom at height y0; gives back the top of its cap."""
    body = 0.24
    c.rounded_rect(x - HW, y0, x + HW, y0 + body, 0.015, color="ink", width=style.CTRL, fill="accent!30")
    c.path([(x - HW, y0 + body), (x - 0.015, y0 + body + 0.05), (x + 0.015, y0 + body + 0.05),
            (x + HW, y0 + body)], color="ink", width=style.CTRL, fill="accent!15", closed=True)
    c.rounded_rect(x - 0.018, y0 + body + 0.05, x + 0.018, y0 + BH, 0.005, color="ink", width=style.CTRL,
                   fill="muted!60")
    return y0 + BH


@figure("s14-13-lab-setup", size=(4.0, 3.2), aspect="equal", alt=ALT)
def lab_setup(c):
    ph.ground(c, -1.50, 1.00)
    # the supports and the broom handle
    for x0 in (-XS - 0.15, XS):
        c.path([(x0, 0.0), (x0 + 0.15, 0.0), (x0 + 0.15, YR - 0.03), (x0, YR - 0.03)], color="ink",
               width=style.CTRL, closed=True, fill="muted!25")
    c.text((-XS - 0.15, 1.40), "support", pos="left", gap=3)
    c.rounded_rect(-XS - 0.10, YR - 0.03, XS + 0.10, YR + 0.03, 0.03, color="ink", width=style.CTRL,
                   fill="muted!55")
    c.text((0.0, YR + 0.03), "broom handle", pos="above", gap=3)
    # the pulleys
    left = ph.pulley(c, (-XP, YP), RP, support=(-XP, YR - 0.03))
    right = ph.pulley(c, (XP, YP), RP, support=(XP, YR - 0.03))
    c.text((-XB, YP), "pulley", pos="left", gap=5)
    c.text((XB, YP), "pulley", pos="right", gap=5)
    # the cushion and the bottles
    c.rounded_rect(-0.40, 0.0, 0.40, YC, 0.04, color="ink", width=style.CTRL, fill="muted!20")
    c.text((0.40, 0.5 * YC), "cushion", pos="right", gap=4)
    top1 = bottle(c, -XB, B1)
    top2 = bottle(c, XB, B2)
    c.text((-XB + HW, B1 + 0.16), "bottle 1", pos="right", gap=4)
    c.text((XB - HW, B2 + 0.16), "bottle 2", pos="left", gap=4)
    # the string: up from bottle 1, over both pulleys, down to bottle 2
    ph.rope_over(c, left, (-XB, top1), (0.0, YP + RP))
    ph.rope_over(c, right, (0.0, YP + RP), (XB, top2))
    c.text((-XB, 1.05), "string", pos="left", gap=4)
    # the metre stick on the right support, its top level with the cap of bottle 2
    x1 = XS - 0.04
    c.path([(x1, top2 - 1.0), (XS, top2 - 1.0), (XS, top2), (x1, top2)], color="ink", width=style.CTRL,
           closed=True, fill="muted!10")
    for k in range(1, 10):
        y = top2 - 0.1 * k
        c.path([(XS, y), (XS - (0.03 if k % 5 == 0 else 0.018), y)], color="ink", width=style.GRID)
    c.text((x1, top2 - 0.55), "metre stick", pos="left", gap=4)
    # the phone on a stack of books, drawn at the side
    for k in range(4):
        c.rounded_rect(-1.42 + 0.01 * (k % 2), 0.15 * k, -1.12 - 0.01 * (k % 2), 0.15 * k + 0.14, 0.02,
                       color="ink", width=style.GRID, fill="muted!30")
    c.rounded_rect(-1.33, 0.60, -1.21, 0.82, 0.02, color="ink", width=style.CTRL, fill="muted!70")
    c.text((-1.27, 0.82), "phone", pos="above", gap=3)
