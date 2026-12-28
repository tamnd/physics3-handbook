"""B2, Chapter 1, fig:enu-chain, Section 3 (primary, final, useful). The chain from coal to hot water as a Sankey
diagram, to scale, for 100 units of the chemical energy of coal: a power station of 38 percent sends out 38.0, a grid
that loses 6 percent brings 35.7 to the socket, and a kettle of 87 percent puts 31.1 into the water. The losses
62.0, 2.3 and 4.6 leave downwards. The efficiencies are the model values of ex:enu-chain."""

import math

import numpy as np

from phb.figlib import figure

ETA = (0.38, 0.94, 0.87)
FLOW = [100.0]
for e in ETA:
    FLOW.append(FLOW[-1] * e)
LOSS = [a - b for a, b in zip(FLOW, FLOW[1:])]
assert [round(f, 1) for f in FLOW] == [100.0, 38.0, 35.7, 31.1] and [round(x, 1) for x in LOSS] == [62.0, 2.3, 4.6]
assert abs(sum(LOSS) + FLOW[-1] - 100) < 1e-9
NODES = (1.2, 2.6, 3.8)
END = 5.0
R = 0.1
DOWN = -0.75

ALT = ("A Sankey diagram drawn to scale. A wide band labelled coal, 100, enters from the left. At the power station "
       "the lower part, 62.0, turns down as a loss, and a band of 38.0 goes on. At the grid a thin band of 2.3 "
       "turns down, and 35.7 goes on to the kettle. At the kettle 4.6 turns down, and 31.1 leaves at the right as "
       "hot water. The words primary, final and useful stand under the coal, under the band between the grid and the "
       "kettle, and under the band after the kettle.")


def turn(x: float, y_in: float, w: float) -> list:
    """A band of width w that enters at x between y_in and y_in + w and turns down, round a centre below it."""
    cx, cy = x, y_in - R
    a = np.linspace(math.pi / 2, 0, 20)
    outer = [(cx + (R + w) * math.cos(t), cy + (R + w) * math.sin(t)) for t in a]
    inner = [(cx + R * math.cos(t), cy + R * math.sin(t)) for t in a[::-1]]
    return outer + [(cx + R + w, DOWN), (cx + R, DOWN)] + inner


@figure("b2-01-chain", size=(5.0, 2.3), aspect="equal", alt=ALT)
def chain(c):
    top = 1.0
    xs = (0.0,) + NODES + (END,)
    for k in range(4):
        w = FLOW[k] / 100
        c.region([(xs[k], top - w), (xs[k + 1], top - w), (xs[k + 1], top), (xs[k], top)], color="series1",
                 k=0.55, edge="series1", width=0.4)
    c.region([(END, top), (END + 0.18, top - FLOW[3] / 200), (END, top - FLOW[3] / 100)], color="series1",
             k=0.55, edge="series1", width=0.4)
    for k, x in enumerate(NODES):
        w = LOSS[k] / 100
        y_in = top - FLOW[k] / 100
        c.region(turn(x, y_in, max(w, 0.012)), color="ink", k=0.75, edge="ink", width=0.3)
        c.text((x + R + w / 2, DOWN), f"{LOSS[k]:.1f}", pos="below")
        c.segment((x, top), (x, top + 0.08), width=0.5)
    c.text((NODES[0], top + 0.08), "power station", pos="above")
    c.text((NODES[1], top + 0.08), "grid", pos="above")
    c.text((NODES[2], top + 0.08), "kettle", pos="above")
    c.text((0.55, 0.5), "coal, 100", pos="center")
    c.text(((NODES[0] + NODES[1]) / 2, top - 0.19), f"{FLOW[1]:.1f}", pos="center")
    c.text(((NODES[1] + NODES[2]) / 2, top - 0.18), f"{FLOW[2]:.1f}", pos="center")
    c.text((END + 0.2, top - FLOW[3] / 200), f"hot water, {FLOW[3]:.1f}", pos="right")
    c.text((0.55, -0.02), "primary", pos="below")
    c.text(((NODES[1] + NODES[2]) / 2 + 0.1, top - FLOW[2] / 100 - 0.02), "final", pos="below")
    c.text(((NODES[2] + END) / 2 + 0.1, top - FLOW[3] / 100 - 0.02), "useful", pos="below")
    c.text((NODES[0] + R + LOSS[0] / 200, (DOWN - 0.1) / 2), "lost", pos="center")
