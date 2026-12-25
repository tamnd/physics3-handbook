"""B1, Chapter 12, fig:saf-road, Section 1 (stopping). The stopping distance of eq:saf-stopping with t_r = 1.5 s, to
scale along one road, for 30, 50 and 70 km/h, on a dry road (mu = 0.8) and a wet one (mu = 0.5). Each bar is the
reaction distance (grey) and then the braking distance (shaded). The totals: 30 km/h, 16.9 m dry and 19.6 m wet;
50 km/h, 33.1 and 40.5 m; 70 km/h, 53.3 and 67.7 m. The reaction part is 12.5, 20.8 and 29.2 m."""

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_12 import MU, stop_parts

ROWS = [(v, road) for v in (30, 50, 70) for road in ("dry", "wet")]
PARTS = [stop_parts(v, MU[road]) for v, road in ROWS]
TOTAL = [round(r + b, 1) for r, b in PARTS]
assert TOTAL == [16.9, 19.6, 33.1, 40.5, 53.3, 67.7]
assert [round(PARTS[k][0], 1) for k in (0, 2, 4)] == [12.5, 20.8, 29.2]

ALT = ("Six horizontal bars along a distance axis from 0 to 70 m, in pairs for 30, 50 and 70 km/h, dry above wet. "
       "Each bar has a grey part, the reaction distance, then a shaded part, the braking distance. The grey parts "
       "are 12.5 m, 20.8 m and 29.2 m long for the three speeds. The bars end at 16.9 and 19.6 m for 30 km/h, "
       "at 33.1 and 40.5 m for 50 km/h, and at 53.3 and 67.7 m for 70 km/h; each end is labelled.")


@figure("b1-12-road", size=(5.3, 2.2), aspect="auto", alt=ALT)
def road(c):
    ph.plot_frame(c, 0, 80, 0, 9.4, x="d", y="", xunit="m", xticks=[0, 10, 20, 30, 40, 50, 60, 70],
                  yticks=[], grid=False)
    for k, ((v, rd), (r, b), d) in enumerate(zip(ROWS, PARTS, TOTAL)):
        y = 8.6 - k * 1.25 - (k // 2) * 0.45
        c.region([(0, y - 0.4), (r, y - 0.4), (r, y + 0.4), (0, y + 0.4)], color="muted", k=0.6, edge="ink",
                 width=0.4)
        c.region([(r, y - 0.4), (r + b, y - 0.4), (r + b, y + 0.4), (r, y + 0.4)], color="accent", k=0.6,
                 edge="ink", width=0.4)
        c.text((-1.0, y), f"{v} km/h, {rd}" if rd == "dry" else rd, pos="left")
        c.text((r + b + 0.8, y), f"{d:.1f} m", pos="right")
