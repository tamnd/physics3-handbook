"""T1, Chapter 4, fig:cal-predict. The Predict of the chapter: a hot block of copper and one of aluminium in cold water.

Two panels with the same closed flask holding 1 kg of water at 20 °C. A block of 1 kg at 100 °C is lowered into each:
(a) copper, (b) aluminium. The final temperature is left as a question mark. With no heat to the flask, Section 2
finds 26.7 °C for copper (c = 385 J/(kg K)) and 34.1 °C for aluminium (c = 897 J/(kg K)), with c = 4186 J/(kg K) for
water. Asserted: those two values. The blocks are drawn as cubes of the right size: aluminium (2700 kg/m3) has
3.3 times the volume of copper (8960 kg/m3), so its side is 1.49 times as long.
"""

from phb.figlib import FULL, figure, style, tint

CW, CCU, CAL = 4186.0, 385.0, 897.0
SIDE = {"copper": 0.30, "aluminium": 0.30 * (8960 / 2700) ** (1 / 3)}
mix = lambda c: (c * 100 + CW * 20) / (c + CW)
assert round(mix(CCU), 1) == 26.7 and round(mix(CAL), 1) == 34.1

ALT = ("Two drawings of the same flask, each holding 1 kilogram of water at 20 degrees Celsius. Above each flask a "
       "block of 1 kilogram at 100 degrees Celsius hangs on a thread, ready to go in, with an arrow down. (a) The "
       "block is copper. (b) The block is aluminium, and it is larger, since aluminium is less dense. A question mark stands for the final temperature.")


def flask(c, metal):
    # a double wall: the outer and the inner wall of a vacuum flask, open at the top
    c.path([(0.0, 1.6), (0.0, 0.0), (1.4, 0.0), (1.4, 1.6)], color="ink", width=style.CURVE)
    c.path([(0.1, 1.6), (0.1, 0.1), (1.3, 0.1), (1.3, 1.6)], color="ink", width=style.VECTOR)
    c.polygon([(0.1, 0.1), (1.3, 0.1), (1.3, 1.1), (0.1, 1.1)], fill=tint("accent", 0.8), color=None)
    h = SIDE[metal]
    c.polygon([(0.7 - h / 2, 1.75), (0.7 + h / 2, 1.75), (0.7 + h / 2, 1.75 + h), (0.7 - h / 2, 1.75 + h)],
              fill=tint("muted", 0.4), color="ink", width=style.VECTOR)
    c.path([(0.7, 1.75 + h), (0.7, 2.5)], color="ink", width=style.CTRL)
    c.arrow((0.3, 2.0), (0.3, 1.45), color="ink", width=style.VECTOR)
    c.text((0.75 + h / 2, 1.9), metal, pos="right", gap=3)
    c.label((0.75 + h / 2, 1.9), r"1\ \mathrm{kg},\ 100\,^\circ\mathrm{C}", pos="below right", gap=6)
    c.text((0.7, 0.75), "water", pos="center")
    c.label((0.7, 0.45), r"1\ \mathrm{kg},\ 20\,^\circ\mathrm{C}", pos="center")
    c.label((1.45, 0.6), r"T_\mathrm{f} = ?", pos="right", gap=3)


@figure("t1-04-predict", size=(FULL, 2.3), panels=2, alt=ALT)
def predict(a, b):
    flask(a, "copper")
    a.caption = "copper"
    flask(b, "aluminium")
    b.caption = "aluminium"
