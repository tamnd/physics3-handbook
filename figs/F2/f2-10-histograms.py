"""F2, Chapter 10, fig:gof-histograms. Histograms of the chi-square of simulated line fits (sec:gof-chi-square).

Each panel bins the CS_N values CS_VALS[nu] of one nu in CS_NU, as a density (count over CS_N times the width of a
bin), with the chi-square density chi2_pdf of nu degrees of freedom as a curve and a dashed line at the mean nu. The
bins are 0.5, 1 and 2 wide; every value lies inside the range of its panel. The asserts check the numbers of the
caption: the tallest bin of (a) is the one from 0.5 to 1, that of (b) the one from 8 to 9, that of (c) the one from
28 to 30.
"""

from _f2_10 import CS_N, CS_NU, CS_VALS, chi2_pdf

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

PANELS = (  # nu, bin width, x range, y top, x ticks, y ticks
    (3, 0.5, 20, 0.30, (0, 5, 10, 15, 20), (0, 0.1, 0.2)),
    (10, 1.0, 36, 0.125, (0, 10, 20, 30), (0, 0.05, 0.1)),
    (30, 2.0, 80, 0.07, (0, 20, 40, 60, 80), (0, 0.02, 0.04, 0.06)),
)


def density(nu, w, hi):
    nb = round(hi / w)
    cnt = [0] * nb
    for v in CS_VALS[nu]:
        cnt[int(v / w)] += 1
    return [k / (CS_N * w) for k in cnt]


assert tuple(CS_NU) == (3, 10, 30) and CS_N == 4000 and all(len(CS_VALS[nu]) == CS_N for nu in CS_NU)
assert [nu + 2 for nu in CS_NU] == [5, 12, 32]
HIST = {}
for nu, w, hi, top, _, _ in PANELS:
    assert 0 <= min(CS_VALS[nu]) and max(CS_VALS[nu]) < hi
    d = density(nu, w, hi)
    assert abs(sum(d) * w - 1) < 1e-9 and max(d) < 0.92 * top and chi2_pdf(nu - 2, nu) < 0.92 * top
    HIST[nu] = d
PEAK = {nu: max(range(len(d)), key=lambda i: d[i]) * w for (nu, w, *_), d in zip(PANELS, HIST.values())}
assert PEAK == {3: 0.5, 10: 8.0, 30: 28.0}
assert [f"{max(HIST[nu]):.2f}" for nu in CS_NU] == ["0.24", "0.10", "0.05"]

ALT = ("Three panels, each a histogram of chi-square drawn as a density, with a smooth density curve over it and a "
       "vertical dashed line at nu. (a) nu = 3, chi-square from 0 to 20, density from 0 to 0.3: the bars rise to "
       "about 0.24 near chi-square = 1 and fall in a long tail to the right; the curve follows them. (b) nu = 10, "
       "chi-square from 0 to 36, density from 0 to 0.125: the bars peak near 8 at about 0.10, with a shorter tail. "
       "(c) nu = 30, chi-square from 0 to 80, density from 0 to 0.07: the bars form a bell centred near 30, peaking "
       "at about 0.05.")


def panel(c, nu, w, hi, top, xticks, yticks):
    f = ph.Frame(c, (0, hi), (0, top), box=(0, 0, 1.45, 1.6))
    f.axes(r"\chi^2", r"p(\chi^2)", "", "", xticks=xticks, yticks=yticks, grid=False, over=0.1)
    steps = [f(0, 0)]
    for k, h in enumerate(HIST[nu]):
        steps += [f(k * w, h), f((k + 1) * w, h)]
    c.polygon(steps + [f(hi, 0)], color="accent", width=style.CONSTR, fill=tint("accent", 0.65))
    f.curve(lambda x: chi2_pdf(x, nu), 0, hi, color="ink", width=style.CURVE)
    c.segment(f(nu, 0), f(nu, 0.8 * top), color="muted", width=style.CONSTR, dash="dashed")
    c.label(f(hi, top), rf"\nu = {nu}", pos="below left", gap=1)


@figure("f2-10-histograms", size=(5.3, 2.3), panels=3, share=False, ratios=(1, 1, 1), alt=ALT)
def histograms(a, b, c):
    for cv, args in zip((a, b, c), PANELS):
        panel(cv, *args)
