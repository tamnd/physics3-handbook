"""S14, Chapter 3, fig:acc-stopping-bars. The typical stopping distances of the Highway Code at six speeds as bars.

Each bar is the stopping distance at one speed, cut into the thinking distance (grey) and the braking distance
(shaded), in metres, from data/S14/highway-code-stopping (through _s14_03b). The thinking distance grows in step with
the speed; the braking distance grows faster, as the square of the speed. The moving figure acc-stopping lets the
reader choose the speed.
"""

from _s14_03b import HC_BRAKE, HC_MPH, HC_STOP, HC_THINK

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert [t + b for t, b in zip(HC_THINK, HC_BRAKE)] == HC_STOP

ALT = ("A bar chart of the stopping distances of a car at six speeds, 20, 30, 40, 50, 60 and 70 mph, one bar under "
       "the other. Each bar has a grey part, the thinking distance, and a shaded part, the braking distance, and its "
       "total is written at its end: 12, 23, 36, 53, 73 and 96 m. The grey parts grow from 6 m to 21 m, and the "
       "shaded parts grow faster, from 6 m to 75 m. An axis under the bars gives the distance d from 0 to 100 m.")

H = 0.56


def row_y(i):
    return 5.6 - 0.95 * i


@figure("s14-03-stopping-bars", size=(5.1, 2.4), aspect="auto", alt=ALT)
def bars(c):
    f = ph.Frame(c, (0, 112), (0.45, 6.3))
    f.axes("d", "", "m", "", xticks=range(0, 101, 20), yticks=[], over=(3, 0))
    for i, (mph, t, b) in enumerate(zip(HC_MPH, HC_THINK, HC_BRAKE)):
        y = row_y(i)
        c.polygon([f(0, y), f(t, y), f(t, y + H), f(0, y + H)], color="ink", width=style.CTRL, fill="muted!55")
        c.polygon([f(t, y), f(t + b, y), f(t + b, y + H), f(t, y + H)], color="ink", width=style.CTRL,
                  fill="accent!60")
        c.text(f(0, y + H / 2), f"{mph} mph", pos="left", gap=4)
        c.label(f(t + b, y + H / 2), rf"{t + b}\,\mathrm{{m}}", pos="right", gap=3)
    # the key
    for k, (fill, words) in enumerate((("muted!55", "thinking distance"), ("accent!60", "braking distance"))):
        y = 5.75 - 0.75 * k
        c.polygon([f(58, y), f(64, y), f(64, y + 0.4), f(58, y + 0.4)], color="ink", width=style.CTRL, fill=fill)
        c.text(f(64, y + 0.2), words, pos="right", gap=4)
