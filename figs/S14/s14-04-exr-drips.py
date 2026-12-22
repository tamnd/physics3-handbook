"""S14, Chapter 4, fig:ffa-exr-drips (exr:ffa-drips). Drops leave a tap at equal times of 0.10 s and fall with no
air. At the instant a drop leaves, the four drops below it have fallen for 0.1, 0.2, 0.3 and 0.4 s, so they are
4.9, 19.6, 44.1 and 78.5 cm below the tap. The bottom of the sink is 90 cm below the tap. Drawn to scale, 0.022 in per
cm.
"""

from _s14_04a import G

from phb.figlib import figure, style
from phb.figlib import physics as ph

K = 0.022
TOP = 2.3
X = 1.0
DROPS = [100 * 0.5 * G * (0.1 * k) ** 2 for k in range(5)]
SINK = 90.0

ALT = ("A tap at the top with a drop just leaving it, and four more drops in a vertical line below it, with gaps "
       "that grow downward. The drops are marked A at the tap, then B, C, D and E. At the bottom is the floor of a "
       "sink, with a double arrow from the tap to it marked 90 cm.")


def drop(c, p, s=0.06):
    x, y = p
    c.path([(x, y + 1.6 * s), (x + 0.7 * s, y + 0.2 * s), (x + 0.5 * s, y - 0.6 * s), (x, y - 0.85 * s),
            (x - 0.5 * s, y - 0.6 * s), (x - 0.7 * s, y + 0.2 * s)], color="ink", width=style.CTRL, closed=True,
           fill="accent!60")


@figure("s14-04-exr-drips", size=(2.6, 2.7), alt=ALT)
def exr_drips(c):
    c.rounded_rect(X - 0.6, TOP + 0.12, X + 0.06, TOP + 0.24, 0.03, color="ink", width=style.VECTOR, fill="muted!40")
    c.rounded_rect(X - 0.06, TOP + 0.02, X + 0.06, TOP + 0.24, 0.02, color="ink", width=style.VECTOR, fill="muted!40")
    for d, name in zip(DROPS, "ABCDE"):
        p = (X, TOP - 0.06 - K * d)
        drop(c, p)
        c.label(p, name, pos="right", gap=6, math=False)
    ph.ground(c, X - 0.7, X + 0.7, TOP - K * SINK)
    ph.dimension(c, (X + 0.55, TOP + 0.02), (X + 0.55, TOP - K * SINK), r"90\,\mathrm{cm}", offset=-0.0)
