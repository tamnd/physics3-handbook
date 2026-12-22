"""S14, Chapter 4, fig:ffa-exr-ruler (exr:ffa-reaction-ruler). The ruler test of reaction time: a friend holds a
30 cm ruler above its top mark; your thumb and finger wait open at the 0 mark at its bottom. The friend lets go, and
you close your fingers as soon as you see it move. Not to scale.
"""

from phb.figlib import figure, style

K = 0.07
BOTTOM = 0.3
X = 1.2
W = 0.22

ALT = ("An upright ruler, marked in centimetres from 0 near the bottom to 30 near the top. Above the top mark, a "
       "thumb and a finger drawn as two short thick lines pinch it, marked friend lets go. At the 0 mark, an open "
       "thumb and finger wait on both sides of it, marked you catch.")


def fingers(c, y, gap, words):
    c.path([(X - gap - 0.22, y + 0.06), (X - gap, y)], color="ink", width=style.CURVE * 1.6)
    c.path([(X + W + gap + 0.22, y + 0.06), (X + W + gap, y)], color="ink", width=style.CURVE * 1.6)
    c.text((X - gap - 0.26, y + 0.06), words, pos="left")


@figure("s14-04-exr-ruler", size=(2.8, 2.9), alt=ALT)
def exr_ruler(c):
    top = BOTTOM + 30 * K
    c.path([(X, BOTTOM - 0.12), (X + W, BOTTOM - 0.12), (X + W, top + 0.32), (X, top + 0.32)], color="ink",
           width=style.CTRL, closed=True, fill="white")
    for cm in range(0, 31):
        y = BOTTOM + cm * K
        long = cm % 5 == 0
        c.path([(X, y), (X + (0.6 if long else 0.35) * W, y)], color="ink", width=style.AXIS)
        if long:
            c.label((X + W, y), str(cm), pos="right", size="footnotesize", tick=True, gap=2)
    c.text((X + W + 0.3, BOTTOM + 15 * K), "cm", pos="right")
    fingers(c, top + 0.2, 0.01, "friend lets go")
    fingers(c, BOTTOM, 0.12, "you catch")
