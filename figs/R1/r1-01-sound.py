"""R1, Chapter 1, fig:gal-sound and ex:gal-sound-wind. An echo over 1000 m. (a) Still air: 343 m/s each way, 5.831 s.
(b) A wind of 10 m/s from the whistle toward the wall: 353 m/s out, 333 m/s back, 5.836 s.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

D, CS, WIND = 1000.0, 343.0, 10.0
T0 = 2 * D / CS
T1 = D / (CS + WIND) + D / (CS - WIND)
assert round(T0, 3) == 5.831 and round(T1, 3) == 5.836

ALT = ("Two drawings of a whistle on the left and a wall on the right, 1 kilometre apart, with an arrow for the "
       "pulse going out and an arrow for the echo coming back. In still air both arrows are marked 343 metres per "
       "second and the round trip takes 5.831 seconds. In a wind of 10 metres per second blowing toward the wall, "
       "the outgoing arrow is marked 353 and the returning arrow 333 metres per second, and the round trip takes "
       "5.836 seconds.")


def panel(c, out, back, total, wind):
    ph.ground(c, -0.3, 4.3, 0.0)
    ph.wall(c, 4.0, 0.0, 1.5, side="right")
    c.polygon([(0.0, 0.0), (0.25, 0.0), (0.25, 0.5), (0.0, 0.5)], color="ink", width=ph.PART, fill="white")
    c.text((0.12, 0.5), "whistle", pos="above")
    c.arrow((0.4, 1.0), (3.85, 1.0), color="accent", width=1.1)
    c.label((2.1, 1.0), out, pos="above", color="accent")
    c.arrow((3.85, 0.5), (0.4, 0.5), color="accent", width=1.1)
    c.label((2.1, 0.5), back, pos="below", color="accent")
    ph.dimension(c, (0.25, -0.35), (4.0, -0.35), r"1\ \mathrm{km}")
    c.label((2.1, -0.75), total, pos="below")
    if wind:
        for x in (0.8, 2.3):
            c.arrow((x, 1.55), (x + 0.6, 1.55), color="muted", width=style.CTRL)
        c.text((2.9, 1.55), "wind", pos="right", color="mutedtext")


@figure("r1-01-sound", size=(FULL, 1.9), panels=2, alt=ALT)
def sound(a, b):
    panel(a, r"343\ \mathrm{m/s}", r"343\ \mathrm{m/s}", r"5.831\ \mathrm{s}", False)
    a.caption = "still air"
    panel(b, r"353\ \mathrm{m/s}", r"333\ \mathrm{m/s}", r"5.836\ \mathrm{s}", True)
    b.caption = r"wind $10\ \mathrm{m/s}$"
