"""S14, Chapter 4, fig:ffa-strobe-ruler (moving figure ffa-strobe). A ball dropped from rest beside a ruler,
pictured every 0.1 s, with no air. The ruler reads the distance fallen, from 0 at the release down to 130 cm.

The places are _s14_04a.STROBE_CM: 0, 4.9, 19.6, 44.1, 78.5 and 122.6 cm after 0 to 0.5 s, so the gaps in the five
equal times are 4.9, 14.7, 24.5, 34.3 and 44.1 cm. The axis y points up, with its origin at the release.
Drawn to scale, 0.022 in per cm.
"""

from _s14_04a import STROBE_CM, STROBE_GAPS, STROBE_TS, ball, ruler, y_axis

from phb.figlib import figure

K = 0.022       # in per cm
TOP = 3.0
X = 1.25

ALT = ("An upright ruler marked in centimetres from 0 at the top to 130 at the bottom, with a number every 20 cm. "
       "Beside it six balls lie one under the other, at 0, 4.9, 19.6, 44.1, 78.5 and 122.6 cm, marked on the left "
       "t = 0, 0.1 s, 0.2 s, 0.3 s, 0.4 s and 0.5 s. Braces on the right mark the gaps between them: 4.9 cm, "
       "14.7 cm, 24.5 cm, 34.3 cm and 44.1 cm. On the far left a short arrow from the top ball points up, marked y, "
       "with 0 at the ball.")


@figure("s14-04-strobe-ruler", size=(3.4, 3.4), alt=ALT)
def strobe(c):
    ruler(c, X + 0.12, TOP, TOP - 130 * K, 10, 20, K, side="right")
    c.text((X + 0.36, TOP + 0.14), "cm", pos="center")
    y_axis(c, (0.15, TOP), 0.45)
    for t, d in zip(STROBE_TS, STROBE_CM):
        p = (X, TOP - K * d)
        ball(c, p, r=0.05)
        pos = {0.0: "above left", 0.1: "below left"}.get(t, "left")
        c.label((X - 0.08, p[1]), "t = 0" if t == 0 else rf"t = {t:g}\,\mathrm{{s}}", pos=pos, gap=3)
    for d0, d1, gap in zip(STROBE_CM, STROBE_CM[1:], STROBE_GAPS):
        c.brace((X + 0.62, TOP - K * d0), (X + 0.62, TOP - K * d1), rf"{gap:.1f}\,\mathrm{{cm}}")
