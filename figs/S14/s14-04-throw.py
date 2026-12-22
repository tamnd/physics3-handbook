"""S14, Chapter 4, fig:ffa-throw (moving figure ffa-throw). A ball thrown straight up at 12 m/s, with no air: its
places at equal steps of time, a quarter of the time to the top (12/g/4 = 0.3058 s), on the way up (left column),
at the top (middle) and on the way down (right column). The axis y points up, with its origin at the hand.

THROW of _s14_04a: v_y = 12, 9, 6, 3 and 0 m/s on the way up, at the heights 0, 3.21, 5.50, 6.88 and 7.34 m, and
-3, -6, -9 and -12 m/s at the same heights on the way down. The open arrows are the velocities, 0.06 in per m/s; the
thin solid arrows are the acceleration, the same at each place. Heights to scale, 0.32 in per metre.
"""

from _s14_02a import open_arrow
from _s14_03a import acc_arrow
from _s14_04a import G, THROW_V0, THROW_VS, ball, key

from phb.figlib import figure, style

K = 0.32            # in per metre
U = 0.06            # in per m/s
Y0 = 0.25
XUP, XTOP, XDOWN = 1.0, 2.0, 3.0
HEIGHTS = [(THROW_V0 ** 2 - v * v) / (2 * G) for v in THROW_VS]
assert [f"{h:.2f}" for h in HEIGHTS] == ["0.00", "3.21", "5.50", "6.88", "7.34"]

ALT = ("A vertical axis y on the left, from 0 to 8 m, with a tick every 2 m. Nine balls show a ball "
       "thrown straight up. A left column has four balls at 0, 3.2, 5.5 and 6.9 m with open arrows up beside them, marked 12, "
       "9, 6 and 3, that get shorter. A ball at the top, at 7.3 m, has no velocity arrow and is marked v_y = 0. A "
       "right column has four balls at 6.9, 5.5, 3.2 and 0 m with open arrows down beside them, marked -3, -6, -9 and -12, that "
       "get longer. Beside every ball a thin solid arrow points down, all of the same length. A key at the lower "
       "right names the open arrow velocity and the thin arrow acceleration.")


@figure("s14-04-throw", size=(4.6, 3.3), alt=ALT)
def throw(c):
    c.path([(0.2, Y0), (0.2, Y0 + 8.3 * K)], color="ink", width=style.AXIS, arrow="->")
    c.label((0.2, Y0 + 8.3 * K), "y", pos="above", gap=2)
    for m in range(0, 9, 2):
        c.path([(0.15, Y0 + m * K), (0.25, Y0 + m * K)], color="ink", width=style.AXIS)
        c.label((0.15, Y0 + m * K), str(m), pos="left", size="footnotesize", tick=True, gap=2)
    c.text((0.2, Y0 - 0.12), "m", pos="below")
    for x, sign in ((XUP, 1), (XDOWN, -1)):
        for v, h in zip(THROW_VS[:4], HEIGHTS[:4]):
            y = Y0 + K * h
            ball(c, (x, y), r=0.07)
            xa = x - 0.17
            open_arrow(c, (xa, y), (xa, y + sign * U * v), w=0.03, head=min(0.13, 0.6 * U * v))
            c.label((xa, y + sign * U * v / 2), f"{sign * v:g}", pos="left", gap=7, size="footnotesize", tick=True)
            acc_arrow(c, (x + 0.2, y + 0.15), (x + 0.2, y - 0.15))
    ytop = Y0 + K * HEIGHTS[4]
    ball(c, (XTOP, ytop), r=0.07)
    acc_arrow(c, (XTOP + 0.2, ytop + 0.15), (XTOP + 0.2, ytop - 0.15))
    c.label((XTOP, ytop), "v_y = 0", pos="left", gap=6)
    key(c, (XDOWN + 0.45, Y0 + 0.75))
