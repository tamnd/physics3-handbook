"""B2, Chapter 1, fig:enu-llnl, Section 4 (flows). The energy of the United States in 2024, after the Sankey diagram
of LLNL and the US Department of Energy (refs/llnl2026flow, LLNL-MI-410527, drawn in July 2026 from the State Energy
Data System of the EIA), in quads: each bar splits the input of a node into energy services (for generation, the
electricity sent out) and rejected energy. The values are typed from the chart; LLNL rounds each one, so the parts
may not add to the total in the last digit. Credit: Lawrence Livermore National Laboratory and the US DOE."""

from phb.figlib import figure
from phb.figlib import physics as ph

# (name, energy services or electricity sent out, rejected), quads, from the chart of 2024
ROWS = [("United States, all", 32.34, 62.27), ("electricity generation", 13.56, 19.21), ("homes", 7.30, 3.93),
        ("commerce", 6.17, 3.32), ("industry", 12.93, 13.46), ("transport", 5.94, 22.35)]
assert abs(32.34 + 62.27 - 94.6) < 0.02 and abs(13.56 + 19.21 - 32.77) < 0.01
assert abs(sum(r[1] for r in ROWS[2:]) - 32.34) < 0.01
assert abs(sum(r[2] for r in ROWS[1:]) - 62.27) < 0.01
assert round(62.27 / 94.6, 3) == 0.658

ALT = ("A bar chart of the energy of the United States in 2024 in quads, with an axis from 0 to 100. Six "
       "horizontal bars are each split into a coloured part, energy services or electricity sent out, and a grey "
       "part, rejected energy. United States, all: 32.34 and 62.27. Electricity generation: 13.56 and 19.21. Homes: "
       "7.30 and 3.93. Commerce: 6.17 and 3.32. Industry: 12.93 and 13.46. Transport: 5.94 and 22.35. "
       "A legend above names the two parts.")


@figure("b2-01-llnl", size=(4.8, 2.7), aspect="auto", alt=ALT)
def llnl(c):
    ph.plot_frame(c, 0, 100, 0, 7.2, x="E", y="", xunit="quad", yunit="", xticks=[0, 20, 40, 60, 80, 100],
                  yticks=[], grid=False)
    for i, (name, good, lost) in enumerate(ROWS):
        y = 5.6 - i * 0.95 - (0.25 if i else 0.0)
        c.region([(0, y - 0.3), (good, y - 0.3), (good, y + 0.3), (0, y + 0.3)], color="accent", k=0.55,
                 edge="accent", width=0.3)
        c.region([(good, y - 0.3), (good + lost, y - 0.3), (good + lost, y + 0.3), (good, y + 0.3)],
                 color="muted", k=0.7, edge="muted", width=0.3)
        c.text((-1, y), name, pos="left")
        c.text((good + lost + 1, y), f"{good:.2f} + {lost:.2f}", pos="right")
    c.region([(2, 6.7), (5, 6.7), (5, 6.95), (2, 6.95)], color="accent", k=0.55, edge="accent", width=0.3)
    c.text((5.8, 6.82), "energy services, or electricity sent out", pos="right")
    c.region([(2, 6.25), (5, 6.25), (5, 6.5), (2, 6.5)], color="muted", k=0.7, edge="muted", width=0.3)
    c.text((5.8, 6.37), "rejected energy", pos="right")
