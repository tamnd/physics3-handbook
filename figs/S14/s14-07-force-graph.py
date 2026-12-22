"""S14, Chapter 7, fig:snd-force-graph (the still of the moving figure snd-force-graph). A cart of 2.0 kg on a level
floor with no friction (FG_* of _s14_07b, made-up values): the push grows from 0 to 4.0 N in 2.0 s, stays at 4.0 N to
4.0 s, then stops. Three graphs one above the other against the same time axis, 0 to 6 s: the force F (accent), the
acceleration a = F/m (0 to 2.0 m/s^2) and the velocity v, the area under the acceleration graph (t^2/2 to 2.0 m/s at
2.0 s, then a straight line to 6.0 m/s at 4.0 s, then flat). Dashed lines at 2.0 s and 4.0 s join the three graphs.
"""

from _s14_07b import FG_M, fg_force, fg_speed

from phb.figlib import figure, style
from phb.figlib import physics as ph

X0, X1 = 0.0, 3.6         # the boxes of the three graphs, in inches
ROWS = [(2.35, 3.0), (1.2, 1.85), (0.0, 0.7)]

ALT = ("Three graphs one above the other, against the time t from 0 to 6 s. Top: the force F in newtons rises in a "
       "straight line from 0 to 4 at 2 s, stays at 4 until 4 s, and drops to 0. Middle: the acceleration a in metres "
       "per second squared has the same shape, from 0 to 2 at 2 s, flat at 2 until 4 s, then 0. Bottom: the velocity "
       "v in metres per second curves up from 0 to 2 at 2 s, rises in a straight line to 6 at 4 s, and then stays "
       "flat at 6. Dashed vertical lines at 2 s and 4 s pass through all three graphs.")


@figure("s14-07-force-graph", size=(4.6, 3.5), alt=ALT)
def force_graph(c):
    ts = [k / 100 for k in range(601)]
    specs = [("F", "N", (0, 5), [0, 2, 4], [fg_force(t) for t in ts], "accent"),
             ("a", "m/s^2", (0, 2.5), [0, 1, 2], [fg_force(t) / FG_M for t in ts], "ink"),
             ("v", "m/s", (0, 7), [0, 2, 4, 6], [fg_speed(t) for t in ts], "ink")]
    frames = []
    for k, ((y0, y1), (name, unit, yr, yt, ys, col)) in enumerate(zip(ROWS, specs, strict=True)):
        f = ph.Frame(c, (0, 6), yr, box=(X0, y0, X1, y1))
        last = k == 2
        f.axes("t" if last else "", name, "s" if last else "", unit, xticks=[0, 1, 2, 3, 4, 5, 6], yticks=yt,
               xticklabels=None if last else [""] * 7, over=(0.1, 0.06))
        f.curve((ts[:400], ys[:400]), color=col)
        f.curve((ts[400:], ys[400:]), color=col)
        frames.append(f)
    for t in (2.0, 4.0):
        c.path([frames[2](t, 0), frames[0](t, 5)], color="muted", width=style.CONSTR, dash="dashed")
