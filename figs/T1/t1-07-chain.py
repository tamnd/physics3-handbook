"""T1, Chapter 7, fig:sdl-chain. A chain of reversible engines, and why the scale has a bottom.

The first engine takes 100 J at 400 K. Each engine gives out the same work, 20 J, and hands its heat to the next
reservoir down. Since Q/T is the same for every reservoir of the chain, 100/400 = 0.25 J/K, equal works mean equal
steps of temperature, 20/0.25 = 80 K: the reservoirs are at 320, 240, 160 and 80 K and take 80, 60, 40 and 20 J.
A fifth engine would have to give out the last 20 J as work and reject nothing, to a reservoir at 0 K: it is drawn
dashed. The arrows are as wide as their energies. Asserted: the temperatures, the heats, Q/T along the chain, and
that the fifth reservoir is at 0 K.
"""

from _t1_07 import COLDR, HOTR, MIDR, flow, joule, machine, reservoir

from phb.figlib import WIDE, figure, style

T1, Q1, W = 400.0, 100.0, 20.0
K = Q1 / T1
STEP = W / K
TS = [T1 - i * STEP for i in range(6)]
QS = [K * t for t in TS]
assert STEP == 80 and TS == [400, 320, 240, 160, 80, 0] and QS == [100, 80, 60, 40, 20, 0]
assert all(abs(QS[i] - QS[i + 1] - W) < 1e-12 for i in range(5))

SW, R, H = 0.004, 0.14, 0.12        # the width for each joule, the radius of an engine, the height of a reservoir

ALT = ("A column of six reservoirs, one above the other, at 400, 320, 240, 160, 80 and 0 kelvins, with an engine "
       "between each two. The first engine takes 100 joules from the reservoir at 400 kelvins and gives 80 joules "
       "to the one at 320. The next ones give 60, 40 and 20 joules to the reservoirs below. Each engine sends 20 "
       "joules of work to the right. The arrows of heat get narrower down the column. The fifth engine, and the "
       "reservoir at 0 kelvins below it, are dashed.")


@figure("t1-07-chain", size=(WIDE, 3.5), alt=ALT)
def chain(c):
    for i, t in enumerate(TS):
        y = 4.0 - i
        temp = f"{t:g}" + r"\,\mathrm{K}"
        if i == 5:
            reservoir(c, -0.8, 0.8, y - H / 2, y + H / 2, temp=None, dash="dashed")
        else:
            reservoir(c, -0.8, 0.8, y - H / 2, y + H / 2, HOTR if i == 0 else COLDR if i == 4 else MIDR)
        c.label((0.8, y), temp, pos="right", gap=4)
    for i in range(4):
        y = 3.5 - i
        flow(c, (0, y + 0.5 - H / 2), (0, y + R - 0.02), QS[i], "hot" if i == 0 else "cold", False, s=SW,
             length=0.1)
        # the label stands clear of the arrowhead, which is 1.6 times as wide as the arrow
        c.label((-0.8 * SW * QS[i] - 0.03, y + 0.25), joule(QS[i]), pos="left", gap=2)
        flow(c, (0, y - R + 0.02), (0, y - 0.5 + H / 2), QS[i + 1], "cold", False, s=SW, length=0.1)
        if i == 3:
            c.label((-0.8 * SW * QS[4] - 0.03, y - 0.25), joule(QS[4]), pos="left", gap=2)
        flow(c, (R - 0.02, y), (0.7, y), W, "work", False, s=SW, length=0.1)
        c.label((0.7, y), joule(W), pos="right", gap=6)
        machine(c, 0, y, r=R)
    # a fifth engine would take the last 20 J and need a cold reservoir at 0 K
    c.path([(0, -H / 2), (0, -0.5 + R)], color="ink", width=style.CTRL, dash="dashed")
    machine(c, 0, -0.5, r=R, dash="dashed")
    c.path([(0, -0.5 - R), (0, -1.0 + H / 2)], color="ink", width=style.CTRL, dash="dashed")
    c.text((-0.25, -0.5), "a fifth engine", pos="left", gap=2)
