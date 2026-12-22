"""S14, Chapter 5, fig:tdm-two-balls (moving figure tdm-two-balls). Two balls leave the edge of a table 0.80 m high at
the same instant, with no air: ball A drops from rest, ball B leaves horizontally at 1.5 m/s. Both are pictured at
the flashes of a strobe, every 0.05 s from 0 to 0.40 s (nine pictures; the balls land at 0.4039 s).

LAUNCH of _s14_05b: at each flash both balls have fallen g t^2 / 2 = 0, 1.2, 4.9, 11.0, 19.6, 30.7, 44.1, 60.1 and
78.5 cm, and ball B is 1.5 t = 7.5 cm further across at each flash. The two balls start at the same point, so the
first pictures overlap. The dashed lines join the two balls at each flash. Drawn to scale, 3.2 in per metre; the
centre of each ball falls the 0.80 m from one radius above the table top to one radius above the floor.
"""

from _s14_02a import open_arrow
from _s14_04a import ball
from _s14_05b import FLASH_TS, LAUNCH_H, LAUNCH_V, launch_x, launch_y, table

from phb.figlib import figure, style
from phb.figlib import physics as ph

K = 3.2           # in per metre
R = 0.05          # the radius of a ball in the drawing
TOP = K * LAUNCH_H
U = 0.25          # in per m/s for the velocity arrow

ALT = ("A side view of a table on the left, 0.80 m high, with two balls at its right edge. Ball A falls straight "
       "down beside the edge, and its nine pictures get farther apart on the way down. Ball B starts at the same "
       "point with an open arrow to the right marked 1.5 m/s, and its nine pictures lie on a curve that bends "
       "down to the right, equally spaced across. Horizontal dashed lines join the two balls at each flash. The "
       "flashes at 0.1 s, 0.2 s, 0.3 s and 0.4 s are marked beside ball B.")


@figure("s14-05-two-balls", size=(4.2, 3.2), alt=ALT)
def two_balls(c):
    ph.ground(c, -1.2, 2.75, y=0.0)
    table(c, 0.0, TOP, -1.1)
    ph.dimension(c, (-1.3, 0.0), (-1.3, TOP), label=r"0.80\,\mathrm{m}", offset=0.0, color="ink")
    for t in FLASH_TS:
        y = R + K * launch_y(t)
        xb = R + K * launch_x(t)
        if t > 0:
            c.path([(R, y), (xb, y)], color="muted", width=style.CONSTR, dash="dashed")
        ball(c, (R, y), r=R, fill="muted!40")
        ball(c, (xb, y), r=R, fill="accent!60")
        if t in (0.1, 0.2, 0.3, 0.4):
            c.label((xb + R, y), rf"{t:g}\,\mathrm{{s}}", pos="right", gap=3)
    y0 = TOP + R
    open_arrow(c, (R, y0 + 2.4 * R), (R + U * LAUNCH_V, y0 + 2.4 * R), w=0.03, head=0.1)
    c.label((R + U * LAUNCH_V, y0 + 2.4 * R), r"1.5\,\mathrm{m/s}", pos="right", gap=3)
    c.label((R, R + K * launch_y(0.4)), "A", pos="left", gap=4)
    c.label((R + K * launch_x(0.4), R + K * launch_y(0.4)), "B", pos="above", gap=4)
