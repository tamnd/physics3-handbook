"""F6, Chapter 6, fig:mce-boot-max. The bootstrap of the largest of 50 readings, against its true density.

The largest value of 10 000 bootstrap samples of 50 readings drawn evenly between 0 and 1, counted in bins of 0.002
from 0.900, from sims/F6/bootstrap/out/boot-max.csv. The bins hold only the top readings: 6321 samples take the
largest reading, 0.9996, and 2348 the next, 0.9795. The curve is the true density of the largest of 50 readings,
50 x^49, scaled to 10 000 samples in bins of 0.002, 1000 x^49; the dashed line is the true end, 1. Five samples
fall below 0.90, off the scale.
"""
from _f6_06 import SUMMARY, hbar, table

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

F = SUMMARY["failures"]
T = table("boot-max.csv")
COUNT = {round(lo, 3): int(n) for lo, n in zip(T["lo"], T["count"]) if n > 0}
assert sum(T["count"]) == 9995 and round(T["lo"][0], 3) == 0.9
assert COUNT == {0.914: 13, 0.918: 42, 0.944: 108, 0.952: 1163, 0.978: 2348, 0.998: 6321}
assert (F["max"], F["max_top"], F["max_boot_sd"], F["max_true_sd"], F["max_true_mean"]) == (
    0.9996, 6321, 0.017, 0.0192, 0.9804)
assert round(50 / 51, 4) == 0.9804 and round((50 / 52 - (50 / 51) ** 2) ** 0.5, 4) == 0.0192

ALT = ("A histogram of the largest value of bootstrap samples, from 0.90 to 1.00, with counts up to 6500. One tall "
       "bar of 6321 stands at the largest reading, just below 1, and a bar of 2348 near 0.979. Smaller bars of "
       "1163, 108, 42 and 13 sit near 0.953, 0.945, 0.919 and 0.915; the rest of the range is empty. A smooth "
       "curve, the true density, rises from near zero at 0.90 to 1000 at 1. A dashed line marks 1.")


@figure("f6-06-boot-max", size=(FULL, 2.2), aspect="auto", alt=ALT)
def boot_max(c):
    f = ph.Frame(c, (0.9, 1.004), (0, 6800), box=(0, 0, 4.4, 1.8))
    f.axes("\\max", "\\text{samples}", "", "", xticks=[0.90, 0.92, 0.94, 0.96, 0.98, 1.00],
           xticklabels=["0.90", "0.92", "0.94", "0.96", "0.98", "1.00"], yticks=[0, 2000, 4000, 6000],
           grid=False, over=0.1)
    for lo, n in COUNT.items():
        hbar(c, f, lo, lo + 0.002, n, color="accent")
    f.curve(lambda x: 1000 * x ** 49, 0.9, 1.0, color="ink", width=style.VECTOR)
    c.segment(f(1, 0), f(1, 6800), color="ink", width=style.CTRL, dash="dashed")
    c.label(f(0.998, 6321), "6321", pos="left", size="footnotesize")
    c.text(f(0.93, 1000 * 0.93 ** 49), "50\\,x^{49}", pos="above", math=True, size="footnotesize")
