"""F5, Chapter 1, fig:gop-euler-steps. Euler's method for a ball dropped from 20 m with the step 0.25 s.

(a) The exact parabola y = h - g t^2/2 (accent), landing at T = 2.019620 s, and the Euler states of Path for
dt = 0.25 s (dots, _f5_01), joined by the straight pieces of Land, which meet the ground at 2.144716 s, later by
0.125096 s. (b) The velocity that moves the ball in each step, v_n on [t_n, t_n + dt), a staircase, against the
exact v = -g t (accent).
"""

from _f5_01 import G, H, T20, land, path

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

DT = 0.25
STATES = path(H, G, DT)
TL = land(H, G, DT)
ABOVE = [s for s in STATES if s[1] > 0]
assert len(ABOVE) == 9 and f"{TL:.3f}" == "2.145" and f"{TL - T20:.3f}" == "0.125"

ALT = ("(a) A graph of height against time. A smooth curve falls from 20 m and meets the ground at 2.020 s. Nine dots, "
       "one every quarter second, lie above it, joined by straight pieces; the first piece is flat. The broken line "
       "meets the ground at 2.145 s. (b) A graph of velocity against time. A straight line falls from 0 to about "
       "minus 20 m/s at 2.020 s. A staircase of flat steps, each a quarter second long, lies above it, starting at 0 "
       "and ending at minus 19.6 m/s at 2.145 s.")


@figure("f5-01-euler-steps", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def euler_steps(a, b):
    f = ph.Frame(a, (0, 2.5), (-1, 22), box=(0, 0, 2.3, 1.7))
    f.axes("t", "y", "s", "m", xticks=[0, 0.5, 1, 1.5, 2, 2.5], yticks=[0, 5, 10, 15, 20], grid=False, xat=-1)
    a.segment(f(0, 0), f(2.5, 0), color="muted", width=style.CONSTR)
    f.curve(lambda t: H - G * t * t / 2, 0, T20, color="accent")
    xs = [s[0] for s in ABOVE] + [TL]
    ys = [s[1] for s in ABOVE] + [0.0]
    a.path(f.pts(xs, ys), color="ink", width=style.VECTOR)
    for t, y, _ in ABOVE:
        f.point(t, y, r=1.6)
    f.point(T20, 0, r=1.8, color="accent")
    f.point(TL, 0, r=1.8, hollow=True)
    a.label(f(T20, 0), "T", pos="below left", color="accent")
    a.label(f(TL, 0), "t_\\mathrm{L}", pos="above right")
    a.text(f(0.55, 9), "exact", pos="center", color="accent")
    a.text(f(1.85, 16.5), "Euler steps", pos="center")
    a.caption = "height"

    g = ph.Frame(b, (0, 2.5), (-24, 2), box=(0, 0, 2.3, 1.7))
    g.axes("t", "v", "s", "m/s", xticks=[0, 0.5, 1, 1.5, 2, 2.5], yticks=[-20, -15, -10, -5, 0], grid=False,
           xat=-24)
    b.segment(g(0, 0), g(2.5, 0), color="muted", width=style.CONSTR)
    g.curve(lambda t: -G * t, 0, T20, color="accent")
    stair = []
    for k, (t, _, v) in enumerate(ABOVE):
        t1 = ABOVE[k + 1][0] if k + 1 < len(ABOVE) else TL
        stair += [(t, v), (t1, v)]
    b.path(g.pts([p[0] for p in stair], [p[1] for p in stair]), color="ink", width=style.VECTOR)
    b.text(g(0.75, -15), "exact", pos="center", color="accent")
    b.text(g(1.45, -5.5), "Euler steps", pos="center")
    b.caption = "velocity"
