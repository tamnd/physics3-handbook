"""S14, Chapter 3, fig:acc-stopping-fit. The fit d = v t_r + v^2/(2a) to the Highway Code stopping distances.

The points are the six rows of data/S14/highway-code-stopping, with the speed in m/s (1 mph = 0.44704 m/s). (a) The
stopping distance d against v, with the fitted curve and, dashed, the thinking part v t_r alone. (b) d/v against v:
the points lie close to a straight line, d/v = t_r + v/(2a). A least-squares line (numpy polyfit) gives the intercept
t_r = 0.66 s and the slope 1/(2a) = 0.0767 s^2/m, so a = 6.52 m/s^2.
"""

from _s14_03b import HC_DV, HC_SLOPE, HC_STOP, HC_TR, HC_V, hc_stop

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert f"{HC_TR:.2f} {HC_SLOPE:.4f}" == "0.66 0.0767"
assert max(abs(hc_stop(v) - d) for v, d in zip(HC_V, HC_STOP)) < 0.4

ALT = ("Two graphs with six points each, at speeds v of 8.9, 13.4, 17.9, 22.4, 26.8 and 31.3 m/s. (a) Stopping "
       "distance d from 0 to 100 m against v: the points rise faster and faster and lie on a curve marked d = v t_r + "
       "v squared over 2a. A dashed straight line from the origin is marked v t_r. (b) d/v in seconds against v: the "
       "points lie close to a straight line that meets the vertical axis at 0.66 s, marked t_r = 0.66 s, with its "
       "slope marked 1/(2a) = 0.0767 s squared per metre.")


@figure("s14-03-stopping-fit", size=(5.1, 2.4), panels=2, aspect="auto", share=False, alt=ALT)
def fit(a, b):
    f = ph.Frame(a, (0, 34), (0, 105))
    f.axes("v", "d", "m/s", "m", xticks=[0, 10, 20, 30], yticks=[0, 25, 50, 75, 100], over=(1.5, 6))
    f.curve(hc_stop, 0, 33, color="accent")
    f.curve(lambda v: v * HC_TR, 0, 33, color="muted", dash="dashed")
    for v, d in zip(HC_V, HC_STOP):
        f.point(v, d)
    a.label(f(1, 92), r"d = v t_r + \frac{v^2}{2a}", pos="right", color="accent")
    a.label(f(33, 33 * HC_TR), r"v t_r", pos="above left", gap=3)

    g = ph.Frame(b, (0, 34), (0, 3.6))
    g.axes("v", "d/v", "m/s", "s", xticks=[0, 10, 20, 30], yticks=[0, 1, 2, 3], over=(1.5, 0.2))
    g.curve(lambda v: HC_TR + HC_SLOPE * v, 0, 33, color="accent")
    for v, q in zip(HC_V, HC_DV):
        g.point(v, q)
    g.point(0, HC_TR, hollow=True)
    b.arrow(g(5.5, 1.9), g(0.6, HC_TR + 0.12), color="ink", width=style.CTRL)
    b.label(g(5.5, 1.9), r"t_r = 0.66\,\mathrm{s}", pos="above", gap=2)
    b.text(g(4, 0.4), r"slope $1/(2a) = 0.0767\,\mathrm{s^2/m}$", pos="right")
