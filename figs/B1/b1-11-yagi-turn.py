"""B1, Chapter 11, fig:wth-yagi-turn, Section 5 (fronts and storms). The wind at Noi Bai as Typhoon Yagi passed, from
6:00 on 7 September to 6:00 on 8 September 2024, local time (_b1_11.REPORTS): an arrow every two hours that points
where the wind blows to (its direction plus 180°), with a length in step with the mean speed. The wind turned
clockwise, from 290° (north-west) through 350° and 50° to 120° (south-east), and its speed peaked near 15 m/s in the
evening of 7 September."""

import math

from phb.figlib import figure

from _b1_11 import local_span

RUN = [r for r in local_span("2024-09-07T06:00", "2024-09-08T06:00") if r["local"].hour % 2 == 0
       and r["local"].minute == 0]
assert len(RUN) == 13 and all(r["dir"] is not None and r["wind"] is not None for r in RUN)
DIRS = [r["dir"] for r in RUN]
assert DIRS == [290, 300, 290, 310, 300, 310, 330, 350, 50, 100, 100, 110, 120]
AT = {r["local"].strftime("%d %H"): r for r in local_span("2024-09-07T06:00", "2024-09-08T06:00")
      if r["local"].minute == 0}
assert [AT[k]["dir"] for k in ("07 14", "07 18", "07 20", "07 22", "08 00", "08 06")] == [300, 330, 350, 50, 100, 120]
K = 0.055                     # length of the arrow per m/s, in the units of the drawing (1 = two hours)

ALT = ("A row of thirteen arrows, one every two hours from 6 hours on 7 September to 6 hours on 8 September 2024,"
       " with the hours written under them. A small key on the left shows north up and an arrow for 10 metres per"
       " second. The first arrows point to the east-south-east and grow longer through the day; at 18 and 20 hours"
       " they point to the south-south-east and the south, and are the longest; at 22 hours the arrow points to "
       "the south-west, and from midnight on the arrows point to the west and the west-north-west and grow "
       "shorter.")


@figure("b1-11-yagi-turn", size=(5.3, 1.9), alt=ALT)
def yagi_turn(c):
    for i, r in enumerate(RUN):
        x = 1.6 + i
        to = math.radians(r["dir"] + 180)
        dx, dy = 0.5 * K * r["wind"] * math.sin(to), 0.5 * K * r["wind"] * math.cos(to)
        c.arrow((x - dx, -dy), (x + dx, dy), color="accent", width=1.1)
        c.text((x, -0.62), str(r["local"].hour), pos="below")
    c.text((1.6, -1.05), "7 September", pos="below right")
    c.text((1.6 + 9, -1.05), "8 September", pos="below right")
    c.segment((1.6 + 8.5, -1.0), (1.6 + 8.5, -1.45), color="ink", width=0.5)
    c.arrow((0.0, -0.3), (0.0, 0.3), color="ink", width=0.8)
    c.text((0.0, 0.32), "N", pos="above")
    c.arrow((-0.25, -0.55), (-0.25 + 10 * K, -0.55), color="ink", width=0.8)
    c.text((0.0, -0.62), "10 m/s", pos="below")
    c.view(-0.6, 14.4, -1.6, 0.8)
