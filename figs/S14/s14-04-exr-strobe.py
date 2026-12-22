"""S14, Chapter 4, fig:ffa-exr-strobe (exr:ffa-strobe-photo). A made-up strobe photo of a ball dropped from rest
beside a ruler, with a flash every 0.05 s and no air. The places are g t^2 / 2 for t = 0 to 0.25 s: 0, 1.23, 4.91,
11.04, 19.62 and 30.66 cm, drawn to the nearest 0.1 cm as read from the ruler: 0, 1.2, 4.9, 11.0, 19.6, 30.7 cm.
"""

from _s14_04a import G, ball, ruler

from phb.figlib import figure

DT = 0.05
PLACES = [round(100 * 0.5 * G * (k * DT) ** 2, 1) for k in range(6)]
assert PLACES == [0.0, 1.2, 4.9, 11.0, 19.6, 30.7]
K = 0.075          # in per cm
TOP = 2.55
X = 0.8

ALT = ("An upright ruler marked in centimetres from 0 at the top to 32, with a number every 5 cm. Six balls lie "
       "one under the other beside it, at 0, 1.2, 4.9, 11.0, 19.6 and 30.7 cm, each marked with its reading. The "
       "words over the ruler say: a flash every 0.05 s.")


@figure("s14-04-exr-strobe", size=(2.8, 2.9), alt=ALT)
def exr_strobe(c):
    ruler(c, X + 0.1, TOP, TOP - 32 * K, 1, 5, K, unit_label="cm", side="right")
    c.text((X + 0.2, TOP + 0.2), r"a flash every 0.05 s", pos="center")
    for d in PLACES:
        p = (X - 0.02, TOP - K * d)
        ball(c, p, r=0.04)
        c.label((X - 0.08, p[1]), f"{d:.1f}", pos="left", size="footnotesize", tick=True, gap=3)
