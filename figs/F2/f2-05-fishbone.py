"""F2, Chapter 5, fig:bdg-fishbone. A cause-and-effect (fishbone) diagram of the phone pendulum.

A horizontal spine ends at a box labelled g. Five slanted branches meet the spine, three above and two below, each
named by its family of causes: the instrument, the method, the object, the surroundings and the person. Short
horizontal lines carry the causes of each family, as the caption of the chapter lists them.
"""

from phb.figlib import FULL, figure, style, tint

BRANCHES = [
    ("instrument", ["class of the tape", "reading of the tape", "clock", "sampling of the gyroscope"], 1.55, 1),
    ("method", ["amplitude", "size of the phone", "air", "pivot", "damping"], 3.25, 1),
    ("object", ["centre of mass", "shape of the phone", "mass of the thread", "stretch of the thread"], 4.95, 1),
    ("surroundings", ["temperature of the tape", "draughts", "tides"], 2.0, -1),
    ("person", ["reading of the ends of the thread", "release of the swing"], 5.0, -1),
]
assert sum(len(b[1]) for b in BRANCHES) == 18

ALT = ("A fishbone diagram. A horizontal spine runs to a box labelled g on the right. Three slanted branches meet it "
       "from above: the instrument, with class of the tape, reading of the tape, clock and sampling of the "
       "gyroscope; the method, with amplitude, size of the phone, air, pivot and damping; and the object, with "
       "centre of mass, shape of the phone, mass of the thread and stretch of the thread. Two branches meet it from "
       "below: the surroundings, with temperature of the tape, draughts and tides; and the person, with reading of "
       "the ends of the thread and release of the swing.")

H, SL = 1.45, 0.45          # the height of a branch and its slant


@figure("f2-05-fishbone", size=(FULL, 3.0), alt=ALT)
def fishbone(c):
    c.arrow((-0.2, 0), (5.45, 0), color="ink", width=style.CURVE)
    c.rounded_rect(5.5, -0.18, 5.85, 0.18, 0.05, color="ink", width=style.VECTOR, fill=tint("accent", 0.8))
    c.label((5.675, 0), "g", pos="center")
    for name, causes, x, s in BRANCHES:
        tip = (x - SL, s * H)
        c.segment(tip, (x, 0), color="accent", width=style.VECTOR)
        c.label(tip, r"\text{" + name + "}", pos="above" if s > 0 else "below", gap=3, color="accent")
        n = len(causes)
        for j, cause in enumerate(causes):
            f = (j + 0.75) / (n + 0.3)                    # from the tip towards the spine
            y = s * H * (1 - f)
            xb = x - SL * (1 - f)
            c.segment((xb - 0.22, y), (xb, y), color="muted", width=style.CTRL)
            c.label((xb - 0.22, y), r"\text{" + cause + "}", pos="left", gap=2)
