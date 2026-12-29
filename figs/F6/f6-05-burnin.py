"""F6, Chapter 5, fig:mcm-burnin. Two chains that start far from the posterior.

Metropolis chains on the posterior of the offset delta and the deceleration q0, with the tuned step, from
(delta, q0) = (0.3, 0.5) and from (-0.2, -1.5), from sims/F6/mcmc/out/burnin.csv. (a) The first 150 steps of each in
the plane; the posterior (the 95 percent curve of Chapter 4) is the small oval near (0.03, -0.45). (b) The log of the
posterior less its largest value, against the step: -461 and -1302 at the starts. The chains first come within two
standard deviations of the mean in both parameters at steps 94 and 66 (dots), and they then stay near 0.
"""
import numpy as np

from _f6_05 import L95, SUMMARY, dens, table

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

B = table("burnin.csv")
assert round(B["lnp_a"][0]) == -461 and round(B["lnp_b"][0]) == -1302
assert SUMMARY["burn_in"]["start_a"] == 94 and SUMMARY["burn_in"]["start_b"] == 66

ALT = ("Two graphs. (a) A map of q0, from -1.6 to 0.8, against delta, from -0.25 to 0.35, with a small oval near "
       "delta = 0.03, q0 = -0.45. Two paths of short steps, one from the upper right at (0.3, 0.5) and one from the "
       "lower left at (-0.2, -1.5), both end inside the oval. (b) The log of the posterior, from -1400 to 0, against "
       "the step from 0 to 150: two curves climb from -461 and -1302 to near 0, reaching it near steps 94 and 66.")


@figure("f6-05-burnin", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def burnin(a, b):
    f = ph.Frame(a, (-0.25, 0.35), (-1.6, 0.8), box=(0, 0, 2.3, 1.8))
    f.axes("\\Delta", "q_0", "", "", xticks=[-0.2, 0, 0.2], yticks=[-1.5, -0.5, 0.5], grid=False, over=0.1)
    for pts in ph.contour(dens, (0.0, 0.064, -0.6, -0.3), L95, n=80):
        if len(pts) > 1:
            a.path(f.pts(pts[:, 0], pts[:, 1]), color="ink", width=style.VECTOR)
    for key, color in (("a", "accent"), ("b", "ink")):
        a.path(f.pts(B["delta_" + key][:151], B["q0_" + key][:151]), color=color, width=style.CTRL)
        f.point(float(B["delta_" + key][0]), float(B["q0_" + key][0]), r=1.8, color=color)
    a.caption = "the first 150 steps"
    g = ph.Frame(b, (0, 150), (-1400, 200), box=(0, 0, 2.3, 1.8))
    g.axes("\\text{step}", "\\ln p - \\ln p_{\\max}", "", "", xticks=[0, 50, 100, 150], yticks=[-1200, -600, 0],
           grid=False, over=0.1)
    for key, color, k in (("a", "accent", 94), ("b", "ink", 66)):
        g.curve((B["step"][:151], np.maximum(B["lnp_" + key][:151], -1400)), color=color, width=style.VECTOR)
        g.point(k, float(B["lnp_" + key][k]), r=1.8, color=color)
    b.caption = "the log of the posterior"
