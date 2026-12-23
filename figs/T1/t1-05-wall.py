"""T1, Chapter 5, fig:htr-wall. The temperature through a brick wall, bare and with 10 cm of glass wool outside.

The walls are those of ex:htr-room-wall: 22 cm of brick with k = 0.72 W/(m K) and 10 cm of glass wool with k = 0.038,
and the air layers of ISO 6946 at the faces (from _t1_05). The room is at 20 and the night at 0 degrees C. The borders
of the bare wall are at 14.5 and 1.7 degrees, those of the insulated one at 19.2, 17.2 and 0.3. The air layers are
drawn 1.5 cm thick, which is not to scale.
"""

from _t1_05 import BRICK, WOOL, rect

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

AIR = 1.5
assert [round(t, 1) for t in BRICK] == [20.0, 14.5, 1.7, 0.0]
assert [round(t, 1) for t in WOOL] == [20.0, 19.2, 17.2, 0.3, 0.0]
ALT = ("Two graphs of the temperature against the position, from a room at 20 degrees to a night at 0 degrees. (a) "
       "Through a bare brick wall: the inner face is at 14.5 degrees, and the temperature falls along a straight line "
       "to 1.7 degrees at the outer face. (b) Through the same wall with glass wool outside: the inner face is at 19.2 "
       "degrees, the brick falls only to 17.2 degrees, and the glass wool takes the fall to 0.3 degrees.")


def panel(c, widths, temps, fills, names):
    f = ph.Frame(c, (-7, 41), (0, 22), box=(0, 0, 2.15, 1.55))
    x = 0.0
    for w, fill, name in zip(widths, fills, names):
        if fill:  # the word stands left of the middle, clear of the falling line
            rect(c, *f(x, 0), *f(x + w, 22), fill=fill, color="muted", width=style.CONSTR)
            c.text(f(x + 0.4 * w, 1.0), name, pos="above", gap=2)
        x += w
    f.axes("x", "T", "", r"^\circ\mathrm{C}", xticks=[], yticks=[0, 5, 10, 15, 20], over=0.15)
    xs, ts = [-7.0, 0.0], [20.0, 20.0]
    x = 0.0
    for w, t in zip(widths, temps[1:]):
        x += w
        xs.append(x)
        ts.append(t)
    xs.append(41.0)
    ts.append(0.0)
    f.curve((xs, ts), color="accent")
    return f


@figure("t1-05-wall", size=(FULL, 2.45), panels=2, share=False, alt=ALT)
def wall(a, b):
    brick, wool = tint("muted", 0.6), tint("muted", 0.85)
    fa = panel(a, [AIR, 22, AIR], BRICK, [None, brick, None], ["", "brick", ""])
    a.point(fa(AIR, BRICK[1]), color="accent", r=2.0)
    a.label(fa(AIR, BRICK[1]), r"14.5\ {}^\circ\mathrm{C}", pos="right", gap=6)
    a.caption = "bare brick"
    fb = panel(b, [AIR, 22, 10, AIR], WOOL, [None, brick, wool, None], ["", "brick", "wool", ""])
    b.point(fb(AIR + 22, WOOL[2]), color="accent", r=2.0)
    b.label(fb(AIR + 22, WOOL[2]), r"17.2\ {}^\circ\mathrm{C}", pos="below left", gap=4)
    b.caption = "brick and glass wool"
