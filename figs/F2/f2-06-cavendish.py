"""F2, Chapter 6, fig:prp-cavendish. G from Cavendish's density of the Earth, G = 3 g / (4 pi R rho) (_f2_06).

(a) A schematic of the torsion balance seen from above, not to scale: a rod with a small ball at each end, hung at its
middle on a wire (seen end on, a small circle), and two large lead spheres near the balls on opposite sides of the
rod. (b) The relative contributions to u_r(G) as horizontal bars, in percent: the density rho, 0.724; the radius R,
0.095; the pull g at the surface, 0.059 (g = 9.82 m/s^2 with u = 0.01/sqrt(3)). (c) G with error bars of one standard
uncertainty: Cavendish's value, 6.7105, and the CODATA 2022 value, 6.67430, in units of 1e-11 N m^2/kg^2; the CODATA
bar, 0.00015, is shorter than the dot. The asserts check the numbers of the caption.
"""

from _f2_06 import G_CAV, G_CODATA, REL_GS, REL_RE, REL_RHO, U_GCAV, U_GCODATA

from phb.figlib import figure, style
from phb.figlib import physics as ph

K = 1e11
PARTS = ((r"\rho", 100 * REL_RHO), ("R", 100 * REL_RE), ("g", 100 * REL_GS))
Y0, Y1 = 6.64, 6.78
assert [f"{v:.3f}" for _, v in PARTS] == ["0.724", "0.095", "0.059"]
assert f"{G_CAV * K:.4f}" == "6.7105" and f"{G_CODATA * K:.5f}" == "6.67430"
assert Y0 < (G_CAV - U_GCAV) * K and (G_CAV + U_GCAV) * K < Y1
assert 2 * U_GCODATA * K / (Y1 - Y0) * 1.6 * 72 < 0.5      # the whole CODATA bar is under 0.5 pt on a 1.6 in axis

ALT = ("Three panels. (a) A drawing seen from above: a horizontal rod labelled rod with a small ball at each end, "
       "labelled small ball, and a small circle at its middle labelled wire. Two large circles labelled lead sphere "
       "sit near the balls, one above the right ball and one below the left ball. (b) Three horizontal bars of u_r in "
       "percent: rho, 0.724; R, 0.095; g, 0.059. (c) An axis of G in units of 10^-11 N m^2/kg^2, from 6.64 to 6.78, with two "
       "rows: a dot at 6.7105 in the upper row, labelled Cavendish, with an error bar from about 6.66 to 6.76, and below it "
       "a dot at 6.67430 in the row labelled CODATA 2022, with no bar to be seen.")


def balance(c):
    r, rb, rs = 1.1, 0.13, 0.36
    c.segment((-r, 0), (r, 0), color="ink", width=style.CURVE)
    for s in (-1, 1):
        ph.ball(c, (s * r, 0), r=rb, color="ink")
        ph.ball(c, (s * (r + 0.05), s * (rb + rs + 0.08)), r=rs, color="muted")
    c.circle((0, 0), 0.06, color="ink", width=style.VECTOR, fill="white")
    c.label((0, 0.06), r"\text{wire}", pos="above", gap=3)
    c.label((-0.3, 0), r"\text{rod}", pos="below", gap=3)
    c.label((r + 0.08, -rb), r"\text{small ball}", pos="below", gap=3)
    c.label((-r - 0.05, -(rb + rs + 0.08) - rs), r"\text{lead sphere}", pos="below", gap=3)
    c.label((r + 0.05, rb + 2 * rs + 0.08), r"\text{lead sphere}", pos="above", gap=3)


def shares(c):
    xmax = 0.8
    f = ph.Frame(c, (0, xmax), (0, 3.2), box=(0, 0, 1.5, 1.9))
    f.axes(r"u_\mathrm{r}", "", r"\%", "", xticks=(0, 0.4, 0.8), yticks=[], grid=False, over=(0.1, 0.0))
    for i, (lab, v) in enumerate(PARTS):
        y = 2.7 - i
        col = "accent" if i == 0 else "muted"
        c.polygon([f(0, y - 0.3), f(v, y - 0.3), f(v, y + 0.3), f(0, y + 0.3)], color=col, width=style.CTRL,
                  fill=col if i == 0 else "light")
        c.label(f(0, y), lab, pos="left", gap=4)
        c.label(f(v, y), f"{v:.3f}", pos="right", gap=3, size="footnotesize")


def values(c):
    f = ph.Frame(c, (Y0, Y1), (0.4, 2.6), box=(0, 0, 1.6, 1.5))
    xt = (6.65, 6.70, 6.75)
    f.axes("", "", "", "", xticks=xt, xticklabels=[f"{x:.2f}" for x in xt], yticks=[], grid=False,
           over=(0.1, 0.0))
    f.errorbars([G_CAV * K], [2], xerr=[U_GCAV * K], color="accent", r=2.0)
    f.errorbars([G_CODATA * K], [1], xerr=[U_GCODATA * K], color="ink", r=2.0)
    c.label(f(G_CAV * K, 2), f"{G_CAV * K:.4f}", pos="above", gap=4, size="footnotesize")
    c.label(f(G_CODATA * K, 1), f"{G_CODATA * K:.5f}", pos="right", gap=4, size="footnotesize")
    c.label(f(Y0, 2), r"\text{Cavendish}", pos="left", gap=4, size="footnotesize")
    c.label(f(Y0, 1), r"\text{CODATA 2022}", pos="left", gap=4, size="footnotesize")
    c.label(f((Y0 + Y1) / 2, 0.4) + (0, -0.32), r"G\;(10^{-11}\ \mathrm{N\,m^2/kg^2})", pos="below", gap=0)


@figure("f2-06-cavendish", size=(5.0, 2.4), panels=3, ratios=(1.2, 1, 1.25), alt=ALT)
def cavendish(a, b, c):
    balance(a)
    shares(b)
    values(c)
