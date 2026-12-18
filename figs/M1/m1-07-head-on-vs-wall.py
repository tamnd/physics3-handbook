"""M1, Chapter 7, fig:head-on-vs-wall. (a) Two equal cars at 50 km/h head on; (b) one car at 50 km/h into a rigid wall,
with its mirror image behind the wall; (c) one car at 100 km/h into the wall. The kinetic energy that each car loses,
in units of (1/2) m (50 km/h)^2: 1, 1 and 4."""

from _m1_07 import car, ground, vel, wall

from phb.figlib import FULL, figure, style, tint

LOSS = (1.0, 1.0, (100 / 50) ** 2)
assert LOSS == (1.0, 1.0, 4.0)

ALT = ("Three rows. (a) Two equal cars drive toward each other at 50 kilometres per hour each. (b) One car drives "
       "at 50 kilometres per hour into a rigid hatched wall; a dashed outline behind the wall shows its mirror image "
       "driving the other way. (c) One car drives at 100 kilometres per hour into the wall. Bars on the right give "
       "the kinetic energy that each car loses, in units of one half m v squared at 50 kilometres per hour: 1, 1 "
       "and 4.")

KV = 0.014


@figure("m1-07-head-on-vs-wall", size=(FULL, 2.9), alt=ALT)
def headon(c):
    ys = (2.8, 1.4, 0.0)
    # (a)
    y = ys[0]
    ground(c, -0.2, 5.2, y)
    car(c, 1.2, y, fill=tint("accent", 0.8))
    car(c, 3.8, y, facing=-1, fill=tint("accent", 0.8))
    vel(c, (1.2, y + 0.75), 50, KV)
    vel(c, (3.8, y + 0.75), -50, KV)
    c.label((1.2 + 25 * KV, y + 0.75), r"50\ \mathrm{km/h}", pos="above")
    c.label((3.8 - 25 * KV, y + 0.75), r"50\ \mathrm{km/h}", pos="above")
    # (b) and (c)
    for y, v in ((ys[1], 50), (ys[2], 100)):
        ground(c, -0.2, 2.5, y)
        wall(c, 2.5, y, y + 0.9, side="right")
        car(c, 1.2 if v == 50 else 0.9, y, fill=tint("accent", 0.8))
        vel(c, ((1.2 if v == 50 else 0.9), y + 0.75), v, KV)
        c.label(((1.2 if v == 50 else 0.9) + v * KV / 2, y + 0.75), rf"{v}\ \mathrm{{km/h}}", pos="above")
        if v == 50:
            c.path([(3.2, y + 0.11), (4.4, y + 0.11), (4.4, y + 0.34), (4.2, y + 0.53), (3.6, y + 0.53),
                    (3.4, y + 0.34), (3.2, y + 0.34)], color="muted", width=style.CTRL, dash="dashed", closed=True)
            c.text((3.8, y + 0.75), "mirror image", pos="above", color="mutedtext")
    for y, tag in zip(ys, ("(a)", "(b)", "(c)")):
        c.text((-0.4, y + 0.3), tag, pos="left")
    # bars
    for y, L in zip(ys, LOSS):
        x = 6.0
        w = 0.4 * L
        c.polygon([(x, y + 0.1), (x + w, y + 0.1), (x + w, y + 0.5), (x, y + 0.5)], fill=tint("accent", 0.35),
                  color="accent", width=style.CTRL)
        c.label((x + w, y + 0.3), f"{L:g}", pos="right", gap=2)
        c.segment((x, y), (x, y + 0.6), color="ink", width=style.AXIS)
    c.text((6.0, 3.75), "loss per car", pos="right")
