"""S15, Chapter 1, fig:fan-sledge-net (ex:fan-sledge). The net forward force F_net = F_T cos theta - mu_k (F_g - F_T
sin theta) on the sledge of 25 kg pulled with 120 N, mu_k = 0.10 (sledge of _s15_01b.py), against the angle of the
rope. (a) From 0 to 60 degrees, with the four angles of the table as dots (95.5, 94.5, 85.4 and 68.8 N). (b) The top
of the curve, 0 to 12 degrees, with the dots of the finer table every 2 degrees, and a dashed line at the best angle,
atan(0.10) = 5.71 degrees, where F_net = 96.07 N.
"""

from _s15_01b import SL_ANGLES, SL_BEST, SL_FINE, SL_NET, SL_NET_BEST, SL_NET_FINE, sledge

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert f"{SL_BEST:.1f}" == "5.7" and f"{SL_NET_BEST:.1f}" == "96.1"

ALT = ("Two graphs of the net forward force in newtons against the angle theta of the rope in degrees. (a) Angle 0 "
       "to 60, force 0 to 100. The curve starts near 95 N, stays nearly level for the first few degrees and then "
       "falls to about 46 N at 60 degrees. Dots at 0, 15, 30 and 45 degrees. (b) Angle 0 to 12, force 95 to 96.5. "
       "The curve rises from 95.5 N to a top of about 96.1 N and falls to about 95.3 N. Dots every 2 degrees, and a "
       "dashed vertical line at the top, marked 5.7 degrees.")


@figure("s15-01-sledge-net", size=(5.1, 1.9), panels=2, aspect="auto", alt=ALT)
def sledge_net(a, b):
    a.caption = r"from $0^\circ$ to $60^\circ$"
    fa = ph.Frame(a, (0, 60), (0, 100), box=(0, 0, 2.0, 1.4))
    fa.axes(r"\theta", r"F_\text{net}", "^\\circ", "N", xticks=[0, 15, 30, 45, 60], yticks=[0, 50, 100],
            over=(0.12, 0.1))
    fa.curve(lambda t: sledge(t)[4], 0, 60, color="series1")
    for t, n in zip(SL_ANGLES, SL_NET, strict=True):
        fa.point(t, n, r=2.0, color="series1")
    b.caption = "the top of the curve"
    fb = ph.Frame(b, (0, 12), (95, 96.5), box=(0, 0, 2.0, 1.4))
    fb.axes(r"\theta", r"F_\text{net}", "^\\circ", "N", xticks=[0, 2, 4, 6, 8, 10, 12], yticks=[95, 95.5, 96, 96.5],
            over=(0.12, 0.1))
    fb.curve(lambda t: sledge(t)[4], 0, 12, color="series1")
    for t, n in zip(SL_FINE, SL_NET_FINE, strict=True):
        fb.point(t, n, r=2.0, color="series1")
    b.path([fb(SL_BEST, 95), fb(SL_BEST, SL_NET_BEST)], color="ink", width=style.CONSTR, dash="dashed")
    b.label(fb(SL_BEST, 95.15), r"5.7^\circ", pos="right", gap=3)
