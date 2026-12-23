"""F2, Chapter 9, fig:lsq-lab-setup. The set-up of the pendulum lab (_f2_09, sec:lsq-pendulum-lengths-lab), side on.

(a) A shelf against a wall; a heavy book on the shelf holds the thread, which runs over the sharp edge of the shelf
and down to the phone in its zip bag. The pendulum is drawn at rest and again, faint, swung to one side, with an arc
for the swing. A tape hangs at the right of the thread from the level of the edge; dotted level lines join the edge and
the top of the bag to it, and a double arrow marks L between them. A cross marks the centre of mass of the phone, and a
double arrow between the bag and the tape marks c, from the top of the bag down to the cross. Not to scale. (b) The six
lengths PE_L, side by side and to one scale, as six threads from one edge, each with a small bag, labelled with its
length in m.
"""

import math

from _f2_09 import PE_L

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

assert PE_L == [0.300, 0.540, 0.780, 1.020, 1.260, 1.500]
assert all(abs((b - a) - 0.240) < 1e-12 for a, b in zip(PE_L, PE_L[1:]))
TOP = 2.0                                            # the top of the shelf, the edge at x = 0
SLAB = 0.06
LD = 1.2                                             # L as drawn
BW, BH = 0.30, 0.46                                  # the zip bag
PW, PH = 0.20, 0.36                                  # the phone in it
CD = (BH - PH) / 2 + PH / 2                          # c as drawn: from the top of the bag to the cross
SWING = 20.0                                         # degrees, the faint copy
YB = TOP - LD                                        # the top of the bag
assert CD < BH / 2 + 0.01 and PH < BH and PW < BW

ALT = ("Two panels, side on, not to scale. (a) A shelf sticks out from a wall at the left. A book, labelled book, "
       "lies on the shelf, and a thread, labelled thread, runs from under the book along the shelf to its edge, "
       "labelled edge, and down to a phone in a bag, labelled phone in zip bag. A faint copy of the thread and bag "
       "is swung to the left, with a curved double arrow between the two. A tape, labelled tape, hangs at the right "
       "of the thread from the level of the edge; dotted level lines join the edge and the top of the bag to it, and "
       "a double arrow beside it, labelled L, runs between them. A cross in the middle of the phone marks its centre "
       "of mass, and a short double arrow between the bag and the tape, labelled c, runs from the top of the bag "
       "down to the level of the cross. (b) Six threads hang side by side from one edge, each with a small bag, "
       "their lengths growing from left to right, under the words L (m). Each bag is labelled with its length: "
       "0.300, 0.540, 0.780, 1.020, 1.260 and 1.500.")


def rot(p, deg, o=(0.0, TOP)):
    a = math.radians(deg)
    x, y = p[0] - o[0], p[1] - o[1]
    return (o[0] + x * math.cos(a) - y * math.sin(a), o[1] + x * math.sin(a) + y * math.cos(a))


def pendulum(c, deg, faint):
    col = "muted" if faint else "ink"
    w = style.CONSTR if faint else style.VECTOR
    c.path([rot((0, TOP), deg), rot((0, YB), deg)], color=col, width=w)
    bag = [(-BW / 2, YB), (BW / 2, YB), (BW / 2, YB - BH), (-BW / 2, YB - BH)]
    c.polygon([rot(p, deg) for p in bag], color=col, width=w, fill="white" if faint else tint("muted", 0.85))
    y0 = YB - (BH - PH) / 2
    ph_ = [(-PW / 2, y0), (PW / 2, y0), (PW / 2, y0 - PH), (-PW / 2, y0 - PH)]
    c.polygon([rot(p, deg) for p in ph_], color=col, width=w, fill="white" if faint else "muted")


def setup(c):
    ph.wall(c, -1.35, TOP - 0.5, TOP + 0.45, side="left")
    c.polygon([(-1.35, TOP - SLAB), (0, TOP - SLAB), (0, TOP), (-1.35, TOP)], color="ink", width=style.VECTOR,
              fill="light")
    c.polygon([(-1.05, TOP), (-0.55, TOP), (-0.55, TOP + 0.22), (-1.05, TOP + 0.22)], color="ink",
              width=style.VECTOR, fill=tint("accent", 0.6))
    c.label((-0.8, TOP + 0.22), r"\text{book}", pos="above", gap=3)
    c.path([(-0.8, TOP + 0.004), (0, TOP + 0.004)], color="ink", width=style.VECTOR)
    c.label((-0.3, TOP), r"\text{thread}", pos="above", gap=3)
    c.label((0, TOP), r"\text{edge}", pos="above right", gap=3)
    pendulum(c, -SWING, True)
    pendulum(c, 0.0, False)
    r = LD - 0.08                                     # the swing, an arc below the edge
    c.arc((0, TOP), r, 270 - SWING + 3.5, 266.5, color="accent", width=style.CTRL, arrow="<->")
    c.label((0.25, YB - BH), r"\text{phone in zip bag}", pos="below", gap=4)
    cm = (0.0, YB - CD)
    for d in ((1, 1), (1, -1)):
        c.segment((cm[0] - 0.05 * d[0], cm[1] - 0.05 * d[1]), (cm[0] + 0.05 * d[0], cm[1] + 0.05 * d[1]),
                  color="accent", width=style.VECTOR)
    xt, tw = 0.48, 0.07                               # the tape, hanging from the level of the edge
    c.polygon([(xt, YB - 0.05), (xt + tw, YB - 0.05), (xt + tw, TOP), (xt, TOP)], color="ink", width=style.CTRL,
              fill="white")
    for k in range(1, 12):
        y = TOP - 0.1 * k
        c.segment((xt, y), (xt + (0.04 if k % 5 == 0 else 0.025), y), color="ink", width=style.CONSTR)
    c.segment((0, TOP), (xt, TOP), color="muted", width=style.CTRL, dash="dotted")
    c.segment((BW / 2, YB), (xt, YB), color="muted", width=style.CTRL, dash="dotted")
    xl = xt - 0.08                                    # L on the left of the tape, its name on the right: the
    ph.dimension(c, (xl, YB), (xl, TOP), None, color="ink")    # vi words of edge and tape are long
    c.label((xl, (YB + TOP) / 2), "L", pos="left", gap=3)
    c.label((xt + tw, (YB + TOP) / 2), r"\text{tape}", pos="right", gap=4)
    xc = BW / 2 + 0.12                                # c, between the bag and the tape
    c.segment((BW / 2, YB - CD), (xc + 0.04, YB - CD), color="muted", width=style.CONSTR, dash="dotted")
    ph.dimension(c, (xc, YB - CD), (xc, YB), None, color="ink")
    c.label((xc, YB - CD / 2), "c", pos="right", gap=3)


def lengths(c):
    s = 1.0                                           # to one scale, in m
    c.polygon([(-0.2, TOP - SLAB), (1.75, TOP - SLAB), (1.75, TOP), (-0.2, TOP)], color="ink", width=style.VECTOR,
              fill="light")
    for k, ln in enumerate(PE_L):
        x = 0.1 + 0.3 * k
        yb = TOP - SLAB - s * ln
        c.path([(x, TOP - SLAB), (x, yb)], color="ink", width=style.VECTOR)
        c.polygon([(x - 0.06, yb), (x + 0.06, yb), (x + 0.06, yb - 0.17), (x - 0.06, yb - 0.17)], color="ink",
                  width=style.CTRL, fill="muted")
        c.label((x, yb - 0.17), f"{ln:.3f}", pos="below", gap=3)
    c.label((1.75, TOP), r"L\ (\mathrm{m})", pos="above left", gap=3)


@figure("f2-09-lab-setup", size=(5.2, 2.6), panels=2, share=False, ratios=(1.1, 1), alt=ALT)
def lab_setup(a, b):
    setup(a)
    lengths(b)
