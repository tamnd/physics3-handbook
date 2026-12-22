"""S14, Chapter 1, fig:msr-opening. The 100 m track of the 2009 final in Berlin, drawn from above (not to scale).

Eight lanes run from the start line, with a starting block in each lane, to the finish line. Bolt ran in lane 4. The
timing screen at the finish shows his result, 9.58 s (Graubner and Nixdorf 2011, Table 3). The track is shortened:
the drawing shows the start, the lanes and the finish, not the true ratio of length to width.
"""

from phb.figlib import FULL, figure, style

LANES, LANE_W, LENGTH = 8, 0.32, 9.0
BOLT_LANE = 4

ALT = ("A running track seen from above, with eight lanes from a start line on the left to a finish line on the "
       "right. Each lane has a starting block at the start. A dot in lane 4 is at the finish line. To the right a "
       "timing screen shows 9.58. A dimension line under the track gives 100 m.")


@figure("s14-01-opening", size=(FULL, 2.2), alt=ALT)
def opening(c):
    H = LANES * LANE_W
    c.path([(-0.4, 0), (LENGTH + 0.4, 0), (LENGTH + 0.4, H), (-0.4, H)], color="ink", width=style.VECTOR, closed=True,
           fill="accent!8")
    for k in range(1, LANES):
        c.path([(-0.4, k * LANE_W), (LENGTH + 0.4, k * LANE_W)], color="muted", width=style.CONSTR)
    c.path([(0, 0), (0, H)], color="ink", width=style.CURVE)
    c.path([(LENGTH, 0), (LENGTH, H)], color="ink", width=style.CURVE)
    for k in range(LANES):
        y = (k + 0.5) * LANE_W
        c.path([(0.08, y - 0.08), (0.2, y - 0.08), (0.2, y + 0.08), (0.08, y + 0.08)], color="ink",
               width=style.CTRL, closed=True, fill="muted")
        c.label((-0.4, y), str(k + 1), pos="left", size="footnotesize", gap=3, tick=True)
    yb = (BOLT_LANE - 0.5) * LANE_W
    c.point((LENGTH, yb), color="accent", r=2.6)
    c.text((0.0, H), "start", pos="above")
    c.text((LENGTH, H), "finish", pos="above")
    c.text((0.2, -0.05), "starting blocks", pos="below")
    c.path([(0, -0.55), (LENGTH, -0.55)], color="muted", width=style.CTRL, arrow="<->")
    c.label((LENGTH / 2, -0.55), r"100\,\mathrm{m}", pos="below")
    x0, x1, y0, y1 = LENGTH + 0.9, LENGTH + 2.5, 0.75, 1.85
    c.rounded_rect(x0, y0, x1, y1, 0.1, color="ink", width=style.VECTOR, fill="ink")
    c.label(((x0 + x1) / 2, (y0 + y1) / 2), r"9.58", pos="center", color="white", size="Large")
    c.text(((x0 + x1) / 2, y1), "timing screen", pos="above")
