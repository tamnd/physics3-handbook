"""S15, Chapter 3, fig:kpe-exr-hand (exr:kpe-hand-throw). Ana's throw, one unit of the drawing for each metre (HA_* of
_s15_03c.py): the ball in her cupped hand at the start of the push (solid), the hand and the ball 0.50 m higher as the
ball leaves the hand (the hand dashed grey), and the ball at the top, 1.91 m above the start, marked v = 0. A dashed
line joins the three, and a double arrow gives the push of 0.50 m. The rise after release is left for the reader.
"""

from _s15_03c import HA_D, HA_TOP

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert HA_D == 0.50 and f"{HA_TOP:.2f}" == "1.91"
R = 0.1

ALT = ("A ball rests in a cupped hand at the bottom, marked start of the push. A dashed grey hand holds the ball "
       "again 0.50 m higher, marked leaves the hand, with a double arrow of 0.50 m beside it. A dashed vertical line "
       "rises from there to a third ball at the top, marked v = 0.")


def hand(c, y, dashed=False):
    kw = {"color": "muted", "dash": "dashed"} if dashed else {"color": "ink"}
    c.arc((0.0, y + R), R + 0.06, 200, 340, width=style.CURVE, **kw)


@figure("s15-03-exr-hand", size=(3.0, 2.8), alt=ALT)
def hand_throw(c):
    c.path([(0.0, HA_D + 2 * R), (0.0, HA_TOP - R)], color="muted", width=style.CONSTR, dash="dashed")
    hand(c, 0.0)
    hand(c, HA_D, dashed=True)
    for y, k in ((0.0, 0.7), (HA_D, 0.7), (HA_TOP, 0.85)):
        ph.ball(c, (0.0, y + R), r=R, fill="muted", k=k)
    c.text((0.3, R), "start of the push", pos="right")
    c.text((0.3, HA_D + R), "leaves the hand", pos="right")
    c.label((0.0, HA_TOP + R), "v = 0", pos="right", gap=8)
    ph.dimension(c, (-0.35, HA_D), (-0.35, 0.0), r"0.50\,\mathrm{m}")
