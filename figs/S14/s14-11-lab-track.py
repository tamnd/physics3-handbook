"""S14, Chapter 11, fig:drg-lab-track (sec:drg-cases-lab). The height y of the bottom of the stack against the time t
for the first drop of one case and the first drop of four cases (SIMULATED, DROPS of _s14_11b): one point each
0.05 s from the release at 1.50 m. A dashed line marks 0.70 m (FIT_Y); each solid line is the least-squares line
through the points of its drop below that mark, drawn back to t = 0: slopes -1.01 m/s and -1.96 m/s (the first
drops of the table). The points near the start lie below the lines, where the stacks still speed up.
"""

from _s14_11b import DROPS, FIT_Y, drop_speed

from phb.figlib import figure, style
from phb.figlib import physics as ph

ONE, FOUR = DROPS[0][0], DROPS[3][0]
V1, Q1, _ = drop_speed(*ONE)
V4, Q4, _ = drop_speed(*FOUR)
assert f"{V1:.2f} {V4:.2f}" == "1.01 1.96"

ALT = ("A graph of the height y in metres, from 0 to 1.6, against the time t in seconds, from 0 to 1.6. Two rows "
       "of dots start at 1.5 m at time zero, curve down and then fall along straight lines. The row marked four "
       "cases reaches the floor near 0.85 s, the row marked one case near 1.5 s. A dashed level line at 0.70 m is "
       "marked 0.70 m. Each row has a solid straight line through its points below the dashed line, drawn back to "
       "time zero; the lines are marked slope minus 1.96 m/s and slope minus 1.01 m/s. Near the start the dots lie "
       "below the lines.")


@figure("s14-11-lab-track", size=(4.6, 2.5), aspect="auto", alt=ALT)
def lab_track(c):
    f = ph.Frame(c, (0, 1.7), (0, 1.8))
    tt = [0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.6]
    yt = [0, 0.4, 0.8, 1.2, 1.6]
    f.axes("t", "y", "s", "m", xticks=tt, yticks=yt, xticklabels=[f"{t:.1f}" if t else "0" for t in tt],
           yticklabels=[f"{y:.1f}" if y else "0" for y in yt], over=(0.1, 0.06))
    c.path([f(0, FIT_Y), f(1.7, FIT_Y)], color="muted", width=style.CTRL, dash="dashed")
    c.label(f(1.7, FIT_Y), r"0.70\,\mathrm{m}", pos="above left", gap=3, color="muted")
    for (ts, ys), v, q, col in ((ONE, V1, Q1, "accent"), (FOUR, V4, Q4, "ink")):
        f.curve(lambda t, v=v, q=q: q - v * t, 0, q / v, color=col)
        for t, y in zip(ts, ys):
            c.point(f(t, y), color=col, r=1.6)
    c.text(f(1.02, 0.46), "one case", pos="above right", gap=5, color="accent")
    c.label(f(0.62, Q1 - V1 * 0.62), r"\text{slope }{-1.01}\,\mathrm{m/s}", pos="above right", gap=6,
            color="accent")
    c.text(f(0.4, Q4 - V4 * 0.4), "four cases", pos="left", gap=7)
    c.label(f(0.72, Q4 - V4 * 0.72), r"\text{slope }{-1.96}\,\mathrm{m/s}", pos="left", gap=7)
