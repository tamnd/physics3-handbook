"""S15, Chapter 2, fig:wrk-exr-bow (exr:wrk-bow). The force of the archer against the draw for a compound bow (BW_* of
_s15_02c.py): straight from 0 to 250 N over the first 0.10 m, level at 250 N to 0.35 m, then straight down to 100 N
at full draw, 0.45 m. The grid has a line every 0.05 m and every 50 N, so that the corners lie on grid lines. No
shading (the reader splits the area: 12.5 + 62.5 + 17.5 = 92.5 J).
"""

from _s15_02c import BW_PTS, BW_W

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert BW_PTS == [(0.0, 0.0), (0.10, 250.0), (0.35, 250.0), (0.45, 100.0)] and abs(BW_W - 92.5) < 1e-9

ALT = ("A graph of the force F in newtons, from 0 to 300, against the draw in metres, from 0 to 0.5. The line rises "
       "straight from the origin to 250 newtons at 0.10 metres, runs level at 250 newtons to 0.35 metres, and falls "
       "straight to 100 newtons at 0.45 metres, where it ends.")

XT = [0.05 * i for i in range(11)]
YT = [50 * i for i in range(7)]


@figure("s15-02-exr-bow", size=(3.4, 2.1), aspect="auto", alt=ALT)
def bow(c):
    f = ph.Frame(c, (0, 0.5), (0, 300), box=(0, 0, 2.6, 1.6))
    f.axes(r"\text{draw}", "F", "m", "N", xticks=XT, yticks=YT,
           xticklabels=[f"{t:.1f}" if i % 2 == 0 else "" for i, t in enumerate(XT)],
           yticklabels=[f"{t}" if i % 2 == 0 else "" for i, t in enumerate(YT)], over=(0.12, 0.1))
    c.path([f(x, y) for x, y in BW_PTS], color="ink", width=style.CURVE)
