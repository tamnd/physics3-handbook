"""S15, Chapter 1, fig:fan-exr-hose (exr:fan-hose). Water leaves a nozzle at ground level at 12 m/s and lands in a
flowerpot 10.0 m away on level ground, no air (HO_* of _s15_01c.py): the two paths to scale, at 21.5 degrees (low,
greatest height 0.98 m) and at 68.5 degrees (high, 6.36 m). The angles are left for the reader to mark.
"""

from _s15_01c import HO_1, HO_2, HO_R, HO_T1, HO_T2, HO_V

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (HO_V, HO_R) == (12.0, 10.0)
assert f"{HO_1[3]:.2f}" == "0.98" and f"{HO_2[3]:.2f}" == "6.36"

ALT = ("A graph to scale of height y in metres, from 0 to 7, against distance x in metres, from 0 to 12. Two curves "
       "leave a nozzle at the origin and both land in a flowerpot at 10 m. The low curve rises to about 1 m. The high "
       "curve rises to about 6.4 m.")


@figure("s15-01-exr-hose", size=(4.9, 2.3), alt=ALT)
def hose(c):
    f = ph.Frame(c, (0, 12), (0, 7))
    f.axes("x", "y", "m", "m", xticks=[0, 2, 4, 6, 8, 10, 12], yticks=[0, 2, 4, 6], over=(0.7, 0.6))
    for t, col, dash in ((HO_T1, "series1", "solid"), (HO_T2, "series2", "dashed")):
        p = ph.projectile(HO_V, t)
        f.curve((p[:, 0], p[:, 1]), color=col, dash=dash)
    x0, x1, h = HO_R - 0.35, HO_R + 0.35, 0.45
    c.path([f(x0 + 0.08, 0), f(x1 - 0.08, 0), f(x1, h), f(x0, h)], color="ink", width=style.VECTOR, closed=True,
           fill="series2!30")
    c.text(f(x1, h), "flowerpot", pos="above right", gap=2)
    c.text(f(0, 0), "nozzle", pos="above left", gap=6)
