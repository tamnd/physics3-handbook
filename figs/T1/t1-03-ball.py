"""T1, Chapter 3, fig:hwk-ball. The energy accounts of a bouncing ball.

A tennis ball of m = 0.057 kg falls from h0 = 1.00 m, with g = 9.81 m/s^2, so E = m g h0 = 0.559 J. At each bounce it
keeps the fraction e = 0.55 of its height, so at the top after bounce n its potential energy is E e^n and the internal
energy gained by the ball, the floor and the air is E (1 - e^n). Stacked bars: kinetic, potential, internal. Stages:
the release, just before the first hit, the tops after bounces 1, 2, 3, and at rest. Asserted: E, the tops and the
sum of each bar.
"""

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

M, G, H0, EF = 0.057, 9.81, 1.00, 0.55
E = M * G * H0
assert round(E, 3) == 0.559
TOPS = [E * EF**n for n in (1, 2, 3)]
assert [round(t, 3) for t in TOPS] == [0.308, 0.169, 0.093]
# (name, kinetic, potential, internal)
STAGES = [("release", 0.0, E, 0.0), ("hit 1", E, 0.0, 0.0)]
STAGES += [(f"top {n}", 0.0, t, E - t) for n, t in zip((1, 2, 3), TOPS, strict=True)]
STAGES += [("at rest", 0.0, 0.0, E)]
assert all(abs(k + p + u - E) < 1e-12 for _, k, p, u in STAGES)
assert round(STAGES[-2][3], 3) == 0.466

SHADE = {"kinetic": 0.15, "potential": 0.5, "internal": 0.85}

ALT = ("A stacked bar chart of the energy of a tennis ball dropped from 1 metre, in joules, at six stages. At the "
       "release the bar is all potential energy, 0.559 joules. Just before the first hit it is all kinetic energy. "
       "At the tops after bounces 1, 2 and 3 the potential energy is 0.308, 0.169 and 0.093 joules, and the internal "
       "energy is 0.252, 0.390 and 0.466 joules. At rest it is all internal energy. A dashed line at 0.559 joules "
       "shows that every bar has the same total.")


@figure("t1-03-ball", size=(FULL, 2.6), alt=ALT)
def ball(c):
    f = ph.Frame(c, (0, 6.2), (0, 0.6), box=(0, 0, 3.7, 2.0))
    f.axes("", "E", "", "J", xticks=[], yticks=[0, 0.2, 0.4, 0.6], yticklabels=["0", "0.2", "0.4", "0.6"],
           over=(0.0, 0.1), grid=False)
    for i, (name, *parts) in enumerate(STAGES):
        x = i + 0.6
        y = 0.0
        for part, v in zip(SHADE, parts, strict=True):
            if v > 1e-12:
                c.polygon([f(x - 0.3, y), f(x + 0.3, y), f(x + 0.3, y + v), f(x - 0.3, y + v)],
                          fill=tint("accent", SHADE[part]), color="ink", width=style.CTRL)
            y += v
        c.text(f(x, 0.0), name, pos="below", gap=3)
    c.path([f(0.1, E), f(6.0, E)], color="ink", width=style.VECTOR, dash="dashed")
    c.label(f(6.0, E), r"0.559\ \mathrm{J}", pos="right", gap=3)
    # the legend
    for j, part in enumerate(SHADE):
        x0, y0 = 4.0, 1.25 - 0.32 * j
        c.polygon([(x0, y0), (x0 + 0.2, y0), (x0 + 0.2, y0 + 0.2), (x0, y0 + 0.2)],
                  fill=tint("accent", SHADE[part]), color="ink", width=style.CTRL)
        c.text((x0 + 0.28, y0 + 0.1), part, pos="right", gap=1)
