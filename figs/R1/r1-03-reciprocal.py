"""R1, Chapter 3, fig:tdl-reciprocal and ex:tdl-train. One trip of a train clock in two frames, at 0.6c.

Each panel has two rows: the moment the train clock passes A (start) and the moment it reaches B (end).
(a) The frame of the platform. A and B are 1.80 km apart and agree. The trip takes 10.0 us on A and B, and the train
clock advances 8.0 us.
(b) The frame of the train. The platform moves to the left at 0.6c and is 1.44 km from A to B. B starts 3.6 us ahead
of A (the lag Lv/c^2), the clocks of the platform advance 6.4 us during the 8.0 us of the trip, and B reads 10.0 us
when it reaches the train clock (_r1_03). Both panels use one scale and one window.
"""

from _r1_03 import D_TRAIN, G_T, LAG_T, T_ADV, T_TRAIN, T_TRIP

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

K = 1.15                          # inches of drawing per km
XB = K * D_TRAIN / 1e3            # B in the frame of the platform
XC = K * D_TRAIN / G_T / 1e3      # A to B in the frame of the train
Y0, Y1 = 0.85, 0.0                # the rows: start and end
WIN = (-XC - 0.75, XB + 0.45, -0.8, Y0 + 0.5)
US = r"\ \mu\mathrm{s}"
assert round(XC / K, 2) == 1.44
READ = {k: f"{v * 1e6:.1f}" for k, v in (("trip", T_TRIP), ("train", T_TRAIN), ("lag", LAG_T), ("adv", T_ADV))}
assert READ == {"trip": "10.0", "train": "8.0", "lag": "3.6", "adv": "6.4"}

ALT = ("Two panels, one above the other, each with two rows: the start of the trip above and its end below. In the "
       "first, the frame of the platform, clocks A and B stand 1.80 kilometres apart. At the start the train clock "
       "is at A and moves to the right at 0.6 c, and A, B and the train clock all read 0. At the end the train clock "
       "is at B. A and B read 10.0 microseconds and the train clock 8.0. In the second, the frame of the train, the "
       "train clock stays in the middle and the platform moves to the left at 0.6 c, 1.44 kilometres from A to B. At "
       "the start A is at the train clock and both read 0, while B reads 3.6 microseconds. At the end B is at the "
       "train clock. The train clock reads 8.0 microseconds, B 10.0 and A 6.4.")


def platform(c, x0, x1, y, clocks):
    """A stretch of platform from x0 to x1 at height y, with its clocks: (x, name, reading)."""
    c.segment((x0 - 0.2, y), (x1 + 0.2, y), color="ink", width=ph.PART)
    for x, name, read in clocks:
        c.point((x, y), color="ink", r=2.6)
        c.label((x, y), r"\mathrm{" + name + r"}:\ " + read, pos="below", gap=5)


def train(c, x, y, read):
    """The train clock at x, just above the platform at height y, with its reading."""
    c.point((x, y + 0.17), color="accent", r=3.4)
    c.label((x, y + 0.17), read, pos="above", color="accent", gap=5)


@figure("r1-03-reciprocal", size=(FULL, 3.6), panels=2, cols=1, alt=ALT)
def reciprocal(a, b):
    for c in (a, b):
        c.view(*WIN)
        c.text((WIN[0], Y0), "start", pos="right")
        c.text((WIN[0], Y1), "end", pos="right")
    # (a) the frame of the platform
    platform(a, 0.0, XB, Y0, ((0.0, "A", "0"), (XB, "B", "0")))
    train(a, 0.0, Y0, "0")
    a.arrow((0.15, Y0 + 0.17), (0.7, Y0 + 0.17), color="accent", width=style.VECTOR, label=r"0.6c", pos="right")
    platform(a, 0.0, XB, Y1, ((0.0, "A", READ["trip"] + US), (XB, "B", READ["trip"] + US)))
    train(a, XB, Y1, READ["train"] + US)
    ph.dimension(a, (0.0, -0.45), (XB, -0.45), r"1.80\ \mathrm{km}", offset=-0.0001, ext=False)
    a.caption = "the frame of the platform"
    # (b) the frame of the train
    platform(b, 0.0, XC, Y0, ((0.0, "A", "0"), (XC, "B", READ["lag"] + US)))
    train(b, 0.0, Y0, "0")
    b.arrow((XC + 0.1, Y0 + 0.2), (XC - 0.45, Y0 + 0.2), color="ink", width=style.VECTOR, label=r"0.6c", pos="left")
    platform(b, -XC, 0.0, Y1, ((-XC, "A", READ["adv"] + US), (0.0, "B", READ["trip"] + US)))
    train(b, 0.0, Y1, READ["train"] + US)
    ph.dimension(b, (-XC, -0.45), (0.0, -0.45), r"1.44\ \mathrm{km}", offset=-0.0001, ext=False)
    b.caption = "the frame of the train"
