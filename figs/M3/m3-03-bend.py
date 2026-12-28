"""M3, Chapter 3, fig:act-bend. The true throw of @ex:act-throw bent by eta = eps sin(pi t/T). (a) The height of the
true path (ink) and of the paths bent by eps = +0.5 m and -0.5 m (grey), against time; the ends stay at the hands.
(b) The rise of the action, pi^2 m eps^2/(4T) = 0.370 eps^2 J s from @eq:act-sine-bend, against eps, with dots at
eps = +-0.1 m (0.0037 J s) and +-0.5 m (0.093 J s)."""

import math

import _m3_03 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

assert abs(math.pi ** 2 * k.M / (4 * k.T) - 0.370) < 1e-3
ALT = ("Two panels. (a) A graph of the height in metres, from 0 to 2, against the time from 0 to 1 second. A black "
       "arc rises to 1.2 metres. Two grey arcs with the same ends rise to 1.7 and 0.7 metres, marked plus and minus "
       "epsilon. (b) A graph of the rise of the action in joule seconds, from 0 to 0.14, against epsilon in metres, "
       "from minus 0.6 to 0.6. A parabola touches zero at epsilon equals 0 with no slope, and rises to 0.13 at the "
       "edges. Dots sit on it at plus and minus 0.1 and plus and minus 0.5.")


@figure("m3-03-bend", size=(FULL, 2.4), panels=2, alt=ALT)
def bend(a, b):
    f = ph.Frame(a, (0, 1), (0, 2), box=(0, 0, 3.0, 2.0))
    f.axes("t", "z", xunit="s", yunit="m", xticks=[0, 0.25, 0.5, 0.75, 1], yticks=[0, 0.5, 1, 1.5, 2])
    for e in (0.5, -0.5):
        f.curve(lambda t, e=e: k.z_true(t) + e * math.sin(math.pi * t / k.T), 0, 1, color="muted", width=style.CTRL)
    f.curve(k.z_true, 0, 1, color="ink", width=style.VECTOR)
    for t in (0.0, 1.0):
        f.point(t, 0.0, color="ink", r=2.0)
    a.label(f(0.5, k.z_true(0.5) + 0.5), r"+\varepsilon", pos="above", gap=2, color="mutedtext")
    a.label(f(0.5, k.z_true(0.5) - 0.5), r"-\varepsilon", pos="below", gap=2, color="mutedtext")
    a.caption = "the bent paths"
    g = ph.Frame(b, (-0.6, 0.6), (0, 0.14), box=(0, 0, 3.0, 2.0))
    g.axes(r"\varepsilon", r"S - S_\mathrm{true}", xunit="m", yunit=r"J\,s", xticks=[-0.6, -0.3, 0, 0.3, 0.6],
           yticks=[0, 0.05, 0.1])
    g.curve(k.bend_rise, -0.6, 0.6, color="accent", width=style.VECTOR)
    for e in (-0.5, -0.1, 0.1, 0.5):
        g.point(e, k.bend_rise(e), color="ink", r=2.0)
    b.caption = "the rise of the action"
