"""S14, Chapter 12, fig:spr-lab-setup (lab:spr-wire-modulus). A side view of the set-up, not to scale: a hook in
the top of a doorframe (hatched), close to one side post; the fishing line hangs from it to the handle of a bucket
with bags of water; a dot on the line about 2 m below the hook; a ruler taped upright to the side post beside the
dot; the bucket hangs low over a cushion on the floor. A double arrow marks the length L from the hook to the dot.
"""

from phb.figlib import figure, style
from phb.figlib import physics as ph

YT = 3.0                 # the top of the doorframe
XP = -0.75               # the side post
YD = 1.25                # the dot
YH = 2.88                # the knot under the hook
YB = 0.85                # the line ends at the handle of the bucket
RT, RB, BT, BB = 0.30, 0.22, 0.72, 0.30      # the bucket: half widths and heights of its rim and bottom
XR = 0.45                # the leaders end here

ALT = ("A side view of the set-up, not to scale. At the top is a hatched beam, the top of a doorframe, with a "
       "side post down the left, marked doorframe. A small hook under the beam, marked hook, holds a thin line, "
       "marked fishing line, that hangs straight down to the handle of a bucket. A dot on the line, marked dot, "
       "lies beside a ruler taped upright to the post, marked ruler. A double arrow from the hook to the dot is "
       "marked L. The bucket holds three bags and is marked bucket with bags of water. It hangs a little above a "
       "cushion on the floor, marked cushion.")


@figure("s14-12-lab-setup", size=(3.4, 3.1), aspect="equal", alt=ALT)
def lab_setup(c):
    ph.ceiling(c, XP, 0.6, YT)
    ph.ground(c, XP - 0.15, 0.95)
    c.path([(XP, 0.0), (XP, YT)], color="ink", width=style.VECTOR)
    c.text((XP, 2.4), "doorframe", pos="left", gap=3)
    # the hook and the line
    c.path([(0.0, YT), (0.0, YT - 0.05)], color="ink", width=style.CTRL)
    c.circle((0.0, YT - 0.085), 0.035, color="ink", width=style.CTRL)
    c.path([(0.0, YH), (0.0, YB)], color="ink", width=style.CTRL)
    # the ruler on the post, and the dot
    c.path([(XP, 0.95), (XP + 0.13, 0.95), (XP + 0.13, 1.55), (XP, 1.55)], color="ink", width=style.CTRL,
           closed=True, fill="muted!20")
    for k in range(1, 12):
        y = 0.95 + 0.05 * k
        c.path([(XP + 0.13, y), (XP + 0.13 - (0.07 if k % 2 == 0 else 0.04), y)], color="ink", width=style.GRID)
    c.text((XP + 0.02, 0.95), "ruler", pos="below right", gap=3)
    c.point((0.0, YD), color="ink", r=2.0)
    ph.dimension(c, (-0.25, YD), (-0.25, YH), None)
    c.label((-0.25, 0.5 * (YD + YH)), "L", pos="left", gap=4)
    # the bucket with three bags
    c.path([(-RB, BB), (RB, BB), (RT, BT), (-RT, BT)], color="ink", width=style.CTRL, closed=True, fill="muted!30")
    for x, y in ((-0.12, 0.42), (0.12, 0.42), (0.0, 0.58)):
        c.rounded_rect(x - 0.1, y - 0.07, x + 0.1, y + 0.07, 0.04, color="ink", width=style.GRID, fill="accent!35")
    c.path([(-RT, BT), (0.0, YB), (RT, BT)], color="ink", width=style.CTRL)
    # the cushion
    c.rounded_rect(-0.42, 0.0, 0.42, 0.15, 0.06, color="ink", width=style.CTRL, fill="muted!20")
    # the leaders on the right
    for y, at, words in ((YT - 0.085, 0.04, "hook"), (2.1, 0.0, "fishing line"), (YD, 0.0, "dot"),
                         (0.5, RT - 0.05, "bucket with bags of water"), (0.075, 0.42, "cushion")):
        c.path([(at + 0.04, y), (XR, y)], color="muted", width=style.GRID)
        c.text((XR, y), words, pos="right", gap=2)
