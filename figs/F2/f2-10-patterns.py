"""F2, Chapter 10, fig:gof-patterns. Four patterns in the residuals of simulated line fits (sec:gof-residual-patterns).

Each panel draws the twenty normalized residuals nres of one fit in PA_ALL against PA_X, with a grey band from -1 to
+1: (a) PA_CURVE, (b) PA_FUNNEL, (c) PA_STEP, with a dashed line at x = 6 where the true law steps up, (d) PA_LONE,
whose reading number PA_LONE_K is drawn hollow. The panels share one vertical scale. The asserts check the numbers of
the caption.
"""

from _f2_10 import PA_ALL, PA_CURVE, PA_FUNNEL, PA_LONE, PA_LONE_K, PA_STEP, PA_X

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

assert len(PA_X) == 20 and (PA_X[0], PA_X[-1]) == (0.5, 10.0)
assert all(len(f.nres) == 20 and f.nu == 18 for f in PA_ALL.values())
assert [f"{f.chi2:.1f}" for f in (PA_CURVE, PA_FUNNEL, PA_STEP, PA_LONE)] == ["61.6", "42.0", "25.8", "45.3"]
z = PA_CURVE.nres                                                   # (a) an arch: low at both ends, high in between
assert [f"{v:.1f}" for v in (z[0], z[1], max(z), z[-1])] == ["-3.7", "-2.6", "2.7", "-2.3"]
assert max(z[:2] + z[-3:]) < -1.5 and min(z[6:14]) > -0.5 and sum(z[6:14]) > 0
z = PA_FUNNEL.nres                                                  # (b) within 0.6 up to x = 3.5, then beyond 2
assert max(abs(v) for x, v in zip(PA_X, z) if x <= 3.5) < 0.6
assert (f"{max(z):.1f}", f"{min(z):.1f}") == ("3.2", "-2.7") and z.index(max(z)) > 12 and z.index(min(z)) > 12
z = PA_STEP.nres                                                    # (c) a jump between x = 6.0 and x = 6.5
assert PA_X[11] == 6.0 and [f"{v:.1f}" for v in z[10:13]] == ["-2.0", "-1.8", "1.3"]
assert z[12] - z[11] == max(b - a for a, b in zip(z, z[1:]))
z = PA_LONE.nres                                                    # (d) one point 5.2 above, the rest normal
assert PA_X[PA_LONE_K] == 7.0 and f"{z[PA_LONE_K]:.1f}" == "5.2"
rest = [v for k, v in enumerate(z) if k != PA_LONE_K]
assert (f"{min(rest):.1f}", f"{max(rest):.1f}") == ("-2.3", "1.7")
assert all(-4 < v < 6 for f in PA_ALL.values() for v in f.nres)

ALT = ("Four panels in two rows, each a plot of the normalized residual z, from -4 to 8.5, against x from 0 to 10.5, "
       "with a grey band from -1 to +1 and twenty dots at x = 0.5 to 10. (a) Labelled curve and chi-square = 61.6: the"
       " dots form an arch, -3.7 and -2.6 at the left, up to +2.7 in the middle and down to -2.3 at the right. (b) "
       "Labelled funnel and chi-square = 42.0: the dots stay within 0.6 of zero up to x = 3.5 and spread to +3.2 and "
       "-2.7 at the right. (c) Labelled step and chi-square = 25.8, with a vertical dashed line at x = 6: the dots at "
       "x = 5.5 and 6 lie at -2.0 and -1.8, and the next jumps to +1.3 at x = 6.5. (d) Labelled lone point and "
       "chi-square = 45.3: one hollow dot at x = 7 stands at +5.2, and the other dots lie between -2.3 and +1.7.")

PANELS = ((PA_CURVE, r"\text{curve}"), (PA_FUNNEL, r"\text{funnel}"), (PA_STEP, r"\text{step}"),
          (PA_LONE, r"\text{lone point}"))


def panel(c, fit, name):
    f = ph.Frame(c, (0, 10.5), (-4, 8.5), box=(0, 0, 2.2, 1.3))
    f.axes("x", "z", "", "", xticks=(0, 2, 4, 6, 8, 10), yticks=(-4, -2, 0, 2, 4, 6), grid=False, over=0.1)
    c.polygon([f(0, -1), f(10.5, -1), f(10.5, 1), f(0, 1)], color="muted", width=style.CONSTR,
              fill=tint("muted", 0.6))
    c.segment(f(0, 0), f(10.5, 0), color="muted", width=style.CONSTR)
    if fit is PA_STEP:
        c.segment(f(6, -4), f(6, 8.5), color="muted", width=style.CONSTR, dash="dashed")
    for i, (x, v) in enumerate(zip(PA_X, fit.nres)):
        f.point(x, v, color="accent", r=1.6, hollow=(fit is PA_LONE and i == PA_LONE_K))
    c.label(f(0.3, 8.5), name, pos="below right", gap=1)
    c.label(f(10.5, 8.5), rf"\chi^2 = {fit.chi2:.1f}", pos="below left", gap=1)


@figure("f2-10-patterns", size=(5.3, 3.4), panels=4, cols=2, share=False, alt=ALT)
def patterns(a, b, c, d):
    for cv, (fit, name) in zip((a, b, c, d), PANELS):
        panel(cv, fit, name)
