"""S15, Chapter 5, fig:pwr-lab-plot (sec:pwr-stairs-lab, ex:pwr-stairs-result), the still version of the moving
figure pwr-stairs. The five simulated climbs of _s15_05b.py (LAB_T). (a) The time of each climb against its number,
with a dashed line at the mean, 8.042 s, and a bracket for the range, 7.79 s to 8.33 s. (b) The power of each climb,
m g Delta h / t (LAB_PS), with a dashed line at the result, 183 W, and a light band for its uncertainty, 176 W to
190 W.
"""

from _s15_05b import LAB_DP, LAB_MEAN, LAB_P, LAB_PS, LAB_T

from phb.figlib import figure, style
from phb.figlib import physics as ph

PR, DP = round(LAB_P), round(LAB_DP)
assert (PR, DP) == (183, 7) and f"{LAB_MEAN:.3f}" == "8.042" and (min(LAB_T), max(LAB_T)) == (7.79, 8.33)
assert all(PR - DP <= p <= PR + DP for p in LAB_PS)

ALT = ("Two graphs against the number of the climb, from 1 to 5. (a) The time t in seconds, from 7.6 to 8.4: five "
       "dots at about 8.19, 8.33, 7.81, 7.79 and 8.09 seconds. A dashed line marks the mean, and a bracket at the "
       "right marks the range from the lowest dot to the highest. (b) The power P in watts, from 170 to 195: five "
       "dots at about 179, 176, 188, 188 and 181 watts. A dashed line at 183 watts marks the result, inside a light "
       "band from 176 to 190 watts. Every dot lies inside the band.")


@figure("s15-05-lab-plot", size=(5.0, 2.3), panels=2, ratios=(1, 1), alt=ALT)
def lab_plot(a, b):
    a.caption = "the times"
    f = ph.Frame(a, (0.5, 5.5), (7.6, 8.4), box=(0, 0, 2.2, 1.8))
    f.axes(r"\text{climb}", "t", "", "s", xticks=[1, 2, 3, 4, 5], yticks=[7.6, 7.8, 8.0, 8.2, 8.4],
           over=(0.15, 0.15))
    a.path([f(0.5, LAB_MEAN), f(5.5, LAB_MEAN)], color="muted", width=style.CTRL, dash="dashed")
    a.text(f(0.6, LAB_MEAN) + (0, 0.04), "mean", pos="above right", color="mutedtext")
    for n, t in enumerate(LAB_T, 1):
        f.point(n, t, color="ink", r=1.8)
    xb = 5.35
    lo, hi = f(xb, min(LAB_T)), f(xb, max(LAB_T))
    a.path([lo + (-0.05, 0), lo, hi, hi + (-0.05, 0)], color="ink", width=style.CTRL)
    a.text((lo[0] + 0.05, (lo[1] + hi[1]) / 2), "range", pos="right")
    b.caption = "the power"
    g = ph.Frame(b, (0.5, 5.5), (170, 195), box=(0, 0, 2.2, 1.8))
    g.axes(r"\text{climb}", "P", "", "W", xticks=[1, 2, 3, 4, 5], yticks=[170, 175, 180, 185, 190, 195],
           over=(0.15, 0.15))
    p0, p1 = g(0.5, PR - DP), g(5.5, PR + DP)
    b.path([(p0[0], p0[1]), (p1[0], p0[1]), (p1[0], p1[1]), (p0[0], p1[1])], color=None, closed=True,
           fill="muted!25", layer=1)
    b.path([g(0.5, PR), g(5.5, PR)], color="muted", width=style.CTRL, dash="dashed")
    b.text(g(0.6, PR) + (0, 0.04), "result", pos="above right", color="mutedtext")
    for n, p in enumerate(LAB_PS, 1):
        g.point(n, p, color="ink", r=1.8)
