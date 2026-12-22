"""B1, Chapter 4, fig:bdy-met-chart, Section 2 (metabolic rate). MET values of 16 activities from the 2024 Adult
Compendium of Physical Activities (pacompendium.com, read 2026-12-22), as horizontal bars, with the codes:
07030 sleeping 1.0; 07040 standing quietly 1.3; 05040 cleaning, light 2.5; 17170 walking 2.5 mph 3.0;
17200 walking 3.5 to 3.9 mph 4.8; 08050 digging 5.0; 18240 freestyle laps, slow 5.8; 17131 stairs, general 6.8;
01020 cycling 10 to 11.9 mph 6.8; 12020 jogging 7.5; 15040 basketball game 8.0; 12050 running 6 to 6.3 mph 9.3;
15605 soccer, competitive 9.5; 12090 running 8 mph 12.0; 15550 rope jumping 120 to 160 per min 12.3;
12120 running 10 mph 14.8. Speeds are converted to km/h (1 mph = 1.609 km/h) and rounded. The dashed lines at 3 and
6 MET are the limits of moderate and vigorous activity of the Compendium."""

from phb.figlib import figure
from phb.figlib import physics as ph

ACTS = [("sleeping", 1.0), ("standing", 1.3), ("cleaning, light", 2.5), ("walking, 4.0 km/h", 3.0),
        ("walking, 5.6 to 6.3 km/h", 4.8), ("digging", 5.0), ("swimming, slow", 5.8), ("stairs", 6.8),
        ("cycling, 16 to 19 km/h", 6.8), ("jogging", 7.5), ("basketball game", 8.0),
        ("running, 9.7 to 10.1 km/h", 9.3), ("soccer, competitive", 9.5), ("running, 12.9 km/h", 12.0),
        ("rope jumping, fast", 12.3), ("running, 16.1 km/h", 14.8)]
assert round(2.5 * 1.609, 1) == 4.0 and round(8 * 1.609, 1) == 12.9 and round(10 * 1.609, 1) == 16.1

ALT = ("A horizontal bar chart of the MET values of 16 activities, on an axis from 0 to 15. From the top: sleeping 1.0, "
       "standing 1.3, cleaning, light 2.5, walking at 4.0 kilometres per hour 3.0, walking at 5.6 to 6.3 kilometres "
       "per hour 4.8, digging 5.0, swimming, slow 5.8, stairs 6.8, cycling at 16 to 19 kilometres per hour 6.8, "
       "jogging 7.5, basketball game 8.0, running at 9.7 to 10.1 kilometres per hour 9.3, soccer, competitive 9.5, "
       "running at 12.9 kilometres per hour 12.0, rope jumping, fast 12.3, and running at 16.1 kilometres per hour "
       "14.8. Dashed vertical lines stand at 3 and 6.")


@figure("b1-04-met-chart", size=(4.4, 3.6), aspect="auto", alt=ALT)
def met_chart(c):
    k = len(ACTS)
    ph.plot_frame(c, 0, 15, 0, k, x="n", y="", xticks=[0, 3, 6, 9, 12, 15], yticks=[])
    for x in (3, 6):
        c.segment((x, 0), (x, k), color="muted", width=0.5, dash="dashed")
    for i, (name, n) in enumerate(ACTS):
        y = k - i - 0.5
        c.path([(0, y - 0.32), (n, y - 0.32), (n, y + 0.32), (0, y + 0.32)], color="accent", width=0.4, closed=True,
               fill="accent!35")
        c.text((0, y), name, pos="left")
        if any(n < x < n + 0.9 for x in (3, 6)):
            c.label((n, y), f"{n:.1f}", pos="left")
        else:
            c.label((n, y), f"{n:.1f}", pos="right")
