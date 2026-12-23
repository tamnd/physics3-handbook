"""F1, Chapter 5, fig:bpi-lab-setup. The bottle of lab:bpi-draining-bottles: a plastic bottle with its bottom cut off,
held upside down over a bowl, with a hole of diameter d in the centre of its cap. Two marks on the straight part of
the bottle are at the heights h_1 and h_2 above the hole; D is the inner diameter. A phone at the side runs a
stopwatch. Not to scale.
"""

from phb.figlib import WIDE, figure, style, tint

XC, W = 1.2, 0.42                  # the axis and the half width of the straight part
Y_CAP, Y_NECK, Y_SHOULDER, Y_TOP = 0.75, 0.95, 1.35, 2.55
Y1, Y2 = 2.25, 1.6

ALT = ("A plastic bottle drawn upside down, with its bottom cut off so that it is open at the top. Its cap is at "
       "the bottom, with a small hole in the centre marked d, and a thin stream of water falls from the hole into a "
       "bowl. The water in the bottle is shaded. Two short lines on the straight part are marked start and stop. A "
       "double arrow across the straight part is marked D. Two double arrows at the right run from the level of the "
       "hole up to the two lines, marked h 1 and h 2. A phone at the right shows a stopwatch.")


@figure("f1-05-lab-setup", size=(WIDE, 2.9), alt=ALT)
def lab_setup(c):
    rn = 0.13
    outline = [(XC - W, Y_TOP), (XC - W, Y_SHOULDER), (XC - rn, Y_NECK), (XC - rn, Y_CAP), (XC + rn, Y_CAP),
               (XC + rn, Y_NECK), (XC + W, Y_SHOULDER), (XC + W, Y_TOP)]
    c.region([(XC - W, Y1 + 0.1), (XC - W, Y_SHOULDER), (XC - rn, Y_NECK), (XC - rn, Y_CAP), (XC + rn, Y_CAP),
              (XC + rn, Y_NECK), (XC + W, Y_SHOULDER), (XC + W, Y1 + 0.1)], color="accent", k=0.75)
    c.path(outline, color="ink", width=0.9)
    c.path([(XC - rn - 0.03, Y_CAP), (XC + rn + 0.03, Y_CAP), (XC + rn + 0.03, Y_CAP + 0.14),
            (XC - rn - 0.03, Y_CAP + 0.14)], color="ink", width=0.7, closed=True, fill=tint("ink", 0.7))
    c.path([(XC, Y_CAP), (XC, 0.25)], color="accent", width=1.2)
    c.path([(XC - 0.45, 0.35), (XC - 0.38, 0.0), (XC + 0.38, 0.0), (XC + 0.45, 0.35)], color="ink", width=0.8)
    c.text((XC - 0.45, 0.18), "bowl", pos="left", gap=3)
    c.label((XC - 0.03, Y_CAP), "d", pos="below left", gap=2)
    for y, word in ((Y1, "start"), (Y2, "stop")):
        c.path([(XC - W - 0.08, y), (XC - W + 0.1, y)], color="ink", width=1.0)
        c.text((XC - W - 0.08, y), word, pos="left", gap=3)
    c.arrow((XC - W, 1.9), (XC + W, 1.9), both=True, width=0.6)
    c.label((XC, 1.9), "D", pos="above", gap=2)
    c.path([(XC + rn + 0.05, Y_CAP), (XC + W + 0.55, Y_CAP)], color="muted", width=style.CTRL, dash="dashed")
    for x, y, name in ((XC + W + 0.2, Y2, "h_2"), (XC + W + 0.45, Y1, "h_1")):
        c.path([(XC + W, y), (x + 0.05, y)], color="muted", width=style.CTRL, dash="dashed")
        c.arrow((x, Y_CAP), (x, y), both=True, width=0.6)
        c.label((x, (Y_CAP + y) / 2), name, pos="right", gap=2)
    c.rounded_rect(2.75, 0.9, 3.3, 1.9, 0.07, color="ink", width=0.7, fill="white")
    c.rounded_rect(2.8, 1.0, 3.25, 1.8, 0.03, color="muted", width=0.4, fill=tint("accent", 0.9))
    c.text((3.025, 1.4), "0:47", pos="center")
