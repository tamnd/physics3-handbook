"""S14, Chapter 10, fig:frc-mis-heavy (mis:frc-heavy-slides). One book of 0.80 kg and two such books on the board of
the lab (L = 1.000 m) at a height h = 0.300 m, so d = 0.954 m, with mu_s = 0.35 for wood (HV of _s14_10b). For each
load two bars: the part of the weight along the slope, F_g h / L (2.35 N and 4.71 N), and the limit of static
friction, mu_s F_g d / L (2.62 N and 5.24 N), each with its value at its top. Both double with the load.
"""

from _s14_10b import HV

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert [f"{p:.2f} {q:.2f}" for _, p, q in HV] == ["2.35 2.62", "4.71 5.24"]
GROUPS = ["one book", "two books"]
FILLS = (ph.FORCES["weight"] + "!45", ph.FORCES["friction"] + "!45")
KEYS = ("part of the weight along the slope", "limit of static friction")
W = 0.32

ALT = ("A bar chart of force in newtons, from 0 to 6, with two pairs of bars: one book and two books. In each pair "
       "the left bar is the part of the weight along the slope and the right bar is the limit of static friction. "
       "For one book the bars are 2.35 N and 2.62 N. For two books they are 4.71 N and 5.24 N, twice as tall. A key "
       "at the top names the two kinds of bar.")


@figure("s14-10-mis-heavy", size=(4.0, 2.3), aspect="auto", alt=ALT)
def mis_heavy(c):
    f = ph.Frame(c, (0.3, 2.7), (0, 7.4))
    f.axes("", "F", "", "N", xticks=[], yticks=range(0, 7), grid=False, over=(0.1, 0.3))
    for i, ((_, p, q), name) in enumerate(zip(HV, GROUPS)):
        x = i + 1
        for k, (v, fill) in enumerate(zip((p, q), FILLS)):
            xa = x - W - 0.02 if k == 0 else x + 0.02
            c.polygon([f(xa, 0), f(xa + W, 0), f(xa + W, v), f(xa, v)], color="ink", width=style.CTRL, fill=fill)
            c.label(f(xa + W / 2, v), rf"{v:.2f}\,\mathrm{{N}}", pos="above", gap=2)
        c.text(f(x, 0), name, pos="below", gap=4)
    for k, (fill, words) in enumerate(zip(FILLS, KEYS)):
        y = 7.0 - 0.75 * k
        c.polygon([f(0.7, y), f(0.8, y), f(0.8, y + 0.4), f(0.7, y + 0.4)], color="ink", width=style.CTRL,
                  fill=fill)
        c.text(f(0.8, y + 0.2), words, pos="right", gap=4)
