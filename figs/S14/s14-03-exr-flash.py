"""S14, Chapter 3, fig:acc-exr-flash. A ball on a ramp photographed every 0.50 s from rest, for exr:acc-flash
(made up; _s14_03b.FLASH).

The ball starts from rest at 0 and is at 0.10, 0.40, 0.90 and 1.60 m after 0.5, 1.0, 1.5 and 2.0 s (a = 0.80 m/s^2).
A scale in metres runs under the balls. The ramp is drawn level, to show only the distances along it.
"""

from _s14_03b import FLASH_DT, FLASH_X

from phb.figlib import figure, style

K = 2.4    # units of the drawing per metre

ALT = ("Five images of a ball on a straight line, above a scale in metres from 0 to 1.8 with a mark each 0.1 m. The "
       "balls are at 0, 0.10, 0.40, 0.90 and 1.60 m, and are marked 0 s, 0.5 s, 1.0 s, 1.5 s and 2.0 s above them.")


@figure("s14-03-exr-flash", size=(4.6, 1.1), alt=ALT)
def flash(c):
    c.path([(-0.1, 0.0), (1.8 * K + 0.1, 0.0)], color="ink", width=style.VECTOR)
    for k in range(19):
        x = 0.1 * k * K
        c.path([(x, 0.0), (x, -0.07 if k % 2 else -0.12)], color="ink", width=style.CTRL)
        if k % 2 == 0:
            c.label((x, -0.12), f"{0.1 * k:.1f}", pos="below", gap=2)
    c.text((1.8 * K + 0.1, -0.12), "m", pos="below right", gap=2)
    for k, x in enumerate(FLASH_X):
        c.circle((x * K, 0.1), 0.09, color="ink", width=style.CTRL, fill="accent!50")
        where = {0: "above left", 1: "above right"}.get(k, "above")    # the first two balls are close together
        c.label((x * K, 0.19), rf"{FLASH_DT * k:.1f}\,\mathrm{{s}}", pos=where, gap=2)
