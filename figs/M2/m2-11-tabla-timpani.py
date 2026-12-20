"""M2, Chapter 11, fig:wsp-tabla-timpani. How real drums move their modes towards harmonics.
(a) The right-hand head of the mridanga and the tabla (Raman 1934): the nine lowest modes of a uniform membrane,
j_mn/j_01 = 1, 1.593, 2.136, 2.295, 2.653, 2.917, 3.155, 3.500, 3.598, join in the loaded head into five harmonic
tones: (0,1) -> 1, (1,1) -> 2, (2,1) and (0,2) -> 3, (3,1) and (1,2) -> 4, (4,1), (2,2) and (0,3) -> 5.
(b) The timpani: the modes (1,1), (2,1), (3,1), (4,1) of an ideal membrane, j_m1/j_11 = 1, 1.340, 1.665, 1.980,
against the measured 1, 1.50, 1.98, 2.44 of a kettledrum (Fletcher and Rossing 1998, Chapter 18), near 2 : 3 : 4 : 5.
The air loading lowers the low modes most."""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_11d import ZEROS

RAMAN = (((0, 1), 1), ((1, 1), 2), ((2, 1), 3), ((0, 2), 3), ((3, 1), 4), ((1, 2), 4), ((4, 1), 5), ((2, 2), 5),
         ((0, 3), 5))
TIMP = (((1, 1), 1.0), ((2, 1), 1.50), ((3, 1), 1.98), ((4, 1), 2.44))
assert [f"{ZEROS[(m, 1)] / ZEROS[(1, 1)]:.3f}" for m in range(1, 5)] == ["1.000", "1.340", "1.665", "1.980"]

ALT = ("Two diagrams, each with two rows of spikes joined by lines. Left, the tabla: the top row has the nine lowest "
       "modes of a uniform drum head at 1, 1.59, 2.14, 2.30, 2.65, 2.92, 3.16, 3.50 and 3.60 times the lowest. In "
       "the loaded head of the tabla they move to the bottom row, which has spikes at exactly 1, 2, 3, 4 and 5: two "
       "modes join at 3, two at 4 and three at 5. Right, the timpani: four modes of an ideal membrane at 1, 1.34, "
       "1.67 and 1.98 times the lowest of them, and the measured values of a kettledrum, 1, 1.50, 1.98 and 2.44, "
       "close to the ratios 2 : 3 : 4 : 5.")


def rows(c, top, bottom, links, xr, ticks, grid, lab_top, lab_bottom):
    f = ph.Frame(c, xr, (0, 3.3), box=(0, 0, 2.5, 2.3))
    f.axes("", "", xticks=ticks, yticks=(), grid=False)
    for x in grid:
        c.path([f(x, 0), f(x, 2.4)], color="mutedtext", width=style.CONSTR, dash="dotted", layer=0)
    for x in top:
        c.path([f(x, 1.6), f(x, 2.3)], color="ink", width=1.4)
    for x in bottom:
        c.path([f(x, 0), f(x, 0.7)], color="accent", width=1.4)
    for a, b in links:
        c.path([f(a, 1.6), f(b, 0.7)], color="muted", width=style.CONSTR)
    c.text(f(xr[0], 3.15), lab_top, pos="right")                      # a key above the rows, clear of the links
    c.text(f(xr[0], 2.75), lab_bottom, pos="right", color="accent")
    return f


@figure("m2-11-tabla-timpani", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def tabla_timpani(a, b):
    top = [ZEROS[k] / ZEROS[(0, 1)] for k, _ in RAMAN]
    rows(a, top, [h for _, h in RAMAN], list(zip(top, [h for _, h in RAMAN], strict=True)), (0.5, 5.4),
         (1, 2, 3, 4, 5), (1, 2, 3, 4, 5), "top: uniform head", "bottom: loaded head (Raman)")
    a.caption = "tabla, ratios to $f_{01}$"
    top = [ZEROS[k] / ZEROS[(1, 1)] for k, _ in TIMP]
    rows(b, top, [h for _, h in TIMP], list(zip(top, [h for _, h in TIMP], strict=True)), (0.7, 2.7),
         (1, 1.5, 2, 2.5), (1, 1.5, 2, 2.5), "top: ideal membrane", "bottom: kettledrum, measured")
    b.caption = "timpani, ratios to $f_{11}$"
