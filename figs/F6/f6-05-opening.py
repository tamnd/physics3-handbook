"""F6, Chapter 5, fig:mcm-opening. A grid for two parameters, a chain for twenty.

(a) The posterior of the offset delta and the deceleration q0 of Chapter 4, from the 955 supernovae of DES-SN5YR below
z = 0.5: its 68 and 95 percent curves on the grid of 128 by 120 cells, of which every eighth cell along each axis is
drawn as a dot. The dots inside the 95 percent curve are in the accent colour: 29 of the 240 shown. (b) Twenty
offsets, one for each bin of 47 or 48 supernovae in redshift, about the curve of Chapter 4: the weighted mean of each
bin with its standard deviation (bars), and the mean of a Metropolis chain of 100 000 steps in all twenty dimensions
at once (dots), from sims/F6/mcmc/out/bins.csv. A grid of 100 cells along each axis would need 10^40 cells.
"""
import numpy as np

from _f6_05 import L68, L95, P2, XS2, YS2, dens, table

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

B = table("bins.csv")
VIEW = (0.0, 0.064, -0.6, -0.3)
SUB = [(x, y) for x in XS2[4::8] for y in YS2[4::8]]
IN = [dens(x, y) >= L95 for x, y in SUB]
assert len(SUB) == 240 and sum(IN) == 29 and len(B["bin"]) == 20
assert max(abs(B["chain"] - B["exact"]) / B["sd"]) < 0.06

ALT = ("Two graphs. (a) A map of q0, from -0.6 to -0.3, against delta, from 0 to 0.064, covered by a regular "
       "grid of 240 grey dots. Two nested tilted ovals around delta = 0.032, q0 = -0.45 hold only 29 of them, drawn "
       "in colour. (b) Twenty offsets, from -0.08 to 0.08, against the redshift from 0 to 0.5. Each has a black "
       "bar of about plus or minus 0.02, and a coloured dot for the mean of the chain sits on the centre of each "
       "bar. The offsets scatter about zero.")


@figure("f6-05-opening", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def opening(a, b):
    f = ph.Frame(a, VIEW[:2], VIEW[2:], box=(0, 0, 2.3, 1.8))
    f.axes("\\Delta", "q_0", "", "", xticks=[0, 0.032, 0.064], yticks=[-0.6, -0.45, -0.3], grid=False, over=0.1)
    for (x, y), inside in zip(SUB, IN):
        f.point(x, y, r=0.9 if not inside else 1.3, color="accent" if inside else "muted")
    for lev, color in ((L95, "ink"), (L68, "accent")):
        for pts in ph.contour(dens, VIEW, lev, n=120):
            if len(pts) > 1:
                a.path(f.pts(pts[:, 0], pts[:, 1]), color=color, width=style.VECTOR)
    a.caption = "two parameters: a grid"
    g = ph.Frame(b, (0, 0.5), (-0.08, 0.08), box=(0, 0, 2.3, 1.8))
    g.axes("z", "\\text{offset}", "", "", xticks=[0, 0.25, 0.5], yticks=[-0.08, 0, 0.08], grid=False, over=0.1,
           xat=-0.08)
    b.segment(g(0, 0), g(0.5, 0), color="light", width=style.GRID)
    g.errorbars(B["z"], B["exact"], yerr=B["sd"], color="ink", r=0.01)
    for z, c in zip(B["z"], B["chain"]):
        g.point(float(z), float(c), r=1.4, color="accent")
    b.caption = "twenty parameters: a chain"
