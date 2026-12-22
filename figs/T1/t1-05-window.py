"""T1, Chapter 5, fig:htr-window. The temperature from the room to the night, through one pane and through two.

The temperatures are those of ex:htr-window (from _t1_05): 20, 5.0, 4.6 and 0 for the single pane, and 20, 12.5, 12.3,
2.5, 2.3 and 0 for the double one. The glass is 4 mm thick, the gap 15 mm. The layer of air at a face is drawn with the
thickness R k of still air (k = 0.0263 W/(m K)): 3.4 mm indoors, 1.1 mm outdoors. Both panels have the same scale.
"""

from _t1_05 import DOUBLE, K_AIR, R_IN, R_OUT, SINGLE, rect

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

DI, DO = 1000 * R_IN * K_AIR, 1000 * R_OUT * K_AIR
assert round(DI, 1) == 3.4 and round(DO, 1) == 1.1
GLASS = tint("series1", 0.7)
ALT = ("Two graphs of the temperature against the position, from a room at 20 degrees to a night at 0 degrees. (a) "
       "Through a single pane: the temperature falls steeply from 20 to 5.0 degrees in a thin layer of air in front of "
       "the glass, stays nearly level in the glass, and falls steeply to 0 in a thin layer behind it. (b) Through a "
       "double pane: it falls to 12.5 degrees in front of the first pane, slopes down across the air gap to 2.5 "
       "degrees, and falls to 0 behind the second pane.")


def panel(c, widths, temps, glass, words):
    f = ph.Frame(c, (-8, 36), (0, 22), box=(0, 0, 2.15, 1.55))
    x = 0.0
    for i, w in enumerate(widths):
        if i in glass:
            rect(c, *f(x, 0), *f(x + w, 22), fill=GLASS, color="muted", width=style.CONSTR)
        x += w
    f.axes("x", "T", "", r"^\circ\mathrm{C}", xticks=[], yticks=[0, 5, 10, 15, 20], over=0.15)
    xs, ts = [-8.0, 0.0], [20.0, 20.0]
    x = 0.0
    for w, t in zip(widths, temps[1:]):
        x += w
        xs.append(x)
        ts.append(t)
    xs.append(36.0)
    ts.append(0.0)
    f.curve((xs, ts), color="accent")
    for i in glass:
        x0 = sum(widths[:i])
        c.text(f(x0 + widths[i] / 2, 22), "glass", pos="above", gap=3)
    if words:
        c.text(f(DI + 4 + 7.5, 1.0), "air", pos="above", gap=2)
    return f


@figure("t1-05-window", size=(FULL, 2.45), panels=2, share=False, alt=ALT)
def window(a, b):
    fa = panel(a, [DI, 4, DO], SINGLE, [1], False)
    a.point(fa(DI, SINGLE[1]), color="accent", r=2.0)
    a.label(fa(DI, SINGLE[1]), r"5.0\ {}^\circ\mathrm{C}", pos="left", gap=5)
    a.text(fa(22, 8), "night", pos="center")
    a.caption = "a single pane"
    fb = panel(b, [DI, 4, 15, 4, DO], DOUBLE, [1, 3], True)
    b.point(fb(DI, DOUBLE[1]), color="accent", r=2.0)
    b.label(fb(DI, DOUBLE[1]), r"12.5\ {}^\circ\mathrm{C}", pos="below left", gap=4)
    b.caption = "a double pane"
