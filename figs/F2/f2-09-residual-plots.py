"""F2, Chapter 9, fig:lsq-residual-plots. Three residual plots of the six simulated pendulum points (sec:lsq-residuals).

Each panel shows the residuals d_i/u_i of one fit against L, in units of the standard uncertainty of the points, with
a grey band from -1 to +1; each panel has its own vertical scale, given by its ticks. (a) PE_NRES: T^2 = A + B L with
the weights 1/PE_UEFF^2, the fit F of the chapter. (b) PE_NRES_T: T = A + B L with the weights 1/PE_UT^2, an arch.
(c) PE_NRES0: T^2 = B L through the origin with the weights 1/PE_UEFF^2, a steady fall. The fit of each panel is
written at its top. The asserts check the numbers of the caption.
"""

from _f2_09 import F, PE_L, PE_NRES, PE_NRES0, PE_NRES_T, PE_UEFF

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

assert all(abs(n - d / u) < 1e-12 for n, d, u in zip(PE_NRES, F.res, PE_UEFF))
assert max(abs(v) for v in PE_NRES) < 1
assert (f"{PE_NRES_T[0]:.0f}", f"{max(PE_NRES_T):.0f}", f"{PE_NRES_T[-1]:.0f}") == ("-36", "27", "-27")
assert PE_NRES_T[0] < 0 < max(PE_NRES_T) and PE_NRES_T[-1] < 0
assert (f"{PE_NRES0[0]:.0f}", f"{PE_NRES0[-1]:.0f}") == ("40", "-20")
assert all(a > b for a, b in zip(PE_NRES0, PE_NRES0[1:]))
PANELS = (
    (PE_NRES, (-2, 2), (-2, -1, 0, 1, 2), r"T^2 = A + B\,L"),
    (PE_NRES_T, (-45, 45), (-40, -20, 0, 20, 40), r"T = A + B\,L"),
    (PE_NRES0, (-30, 60), (-20, 0, 20, 40), r"T^2 = B\,L"),
)
for vals, (lo, hi), _, _ in PANELS:
    assert lo < min(vals) and max(vals) < hi - 0.15 * (hi - lo)

ALT = ("Three plots of residuals in units of u, each against L in m from 0 to 1.6, with a grey band from -1 to +1 "
       "and six dots at L = 0.30 to 1.50 m. (a) Labelled T^2 = A + B L, vertical scale -2 to 2: the dots lie at "
       "-0.64, +0.96, +0.24, -0.17, +0.17 and -0.36, all inside the band. (b) Labelled T = A + B L, vertical scale "
       "-45 to 45: the dots form an arch, -36 at the first, up to +27 in the middle and -27 at the last, and the band "
       "is a thin strip. (c) Labelled T^2 = B L, vertical scale -30 to 60: the dots fall steadily from +40 at the "
       "first to -20 at the last.")


def panel(c, vals, yr, yticks, title):
    lo, hi = yr
    f = ph.Frame(c, (0, 1.6), yr, box=(0, 0, 1.45, 1.9))
    f.axes("L", "d/u", "m", "", xticks=(0, 0.8, 1.6), yticks=yticks, grid=False, over=0.1)
    c.polygon([f(0, -1), f(1.6, -1), f(1.6, 1), f(0, 1)], color="muted", width=style.CONSTR, fill=tint("muted", 0.6))
    c.segment(f(0, 0), f(1.6, 0), color="muted", width=style.CONSTR)
    for x, v in zip(PE_L, vals):
        f.point(x, v, color="accent", r=2.0)
    c.label(f(0.8, hi), title, pos="below", gap=2)


@figure("f2-09-residual-plots", size=(5.3, 2.3), panels=3, share=False, ratios=(1, 1, 1), alt=ALT)
def residual_plots(a, b, c):
    for cv, (vals, yr, yticks, title) in zip((a, b, c), PANELS):
        panel(cv, vals, yr, yticks, title)
