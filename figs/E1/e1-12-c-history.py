"""E1, Chapter 12, fig:mxw-c-history. Measurements of the speed of light and of the ratio of the units, 1849 to
1983, on a log axis of the relative uncertainty. Filled dot: the stated uncertainty divided by the value. Open circle:
|value - c|/c with c = 299 792.458 km/s. A grey line joins the two marks of one measurement.

Values (km/s) and stated uncertainties, from the papers (refs/): Fizeau 1849, 314 858 as converted by Maxwell (1865),
no uncertainty; Weber and Kohlrausch 1856, 310 740, no uncertainty, so the dot is the standard error of the five runs
(1.4 percent, ex:mxw-wk-speed); Foucault 1862, 298 000, corrections below 500; Michelson 1880, 299 944 +- 51; Rosa
and Dorsey 1907, 299 710 +- 30; Michelson, Pease and Pearson 1935, 299 774 +- 11 (mean deviation); Essen 1950,
299 792.5 +- 3; Froome 1958, 299 792.50 +- 0.10; Evenson et al. 1972, 299 792.4562 +- 0.0011. In 1983 c became exact.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

C = 299792.458

ALT = ("A graph of the relative uncertainty, on a log axis from 10 to the minus 10 to 10 to the minus 1, against the "
       "year from 1840 to 1990, for nine measurements of the speed of light or the ratio of the units. Filled dots "
       "for the stated uncertainty fall from about 1 percent in the 1850s to a few parts in a billion in 1972. Open "
       "circles show how far each value lies from today's value. Fizeau has only a circle, at 5 percent. From Weber "
       "and Kohlrausch to Michelson, Pease and Pearson, each circle lies above its dot. For Essen and Froome the "
       "circle lies below the dot. An arrow at 1983 says that c is exact from then on.")

# year, value (km/s), stated uncertainty (km/s) or None, name, the mark the name goes by, where it goes, and a
# shift (years, decades) of the name from the mark, with a thin line to it
DATA = (
    (1849, 314858.0, None, "Fizeau", "dev", "above", 0, 0),
    (1856, 310740.0, 0.0142 * 310740.0, "Weber, Kohlrausch", "high", "right", 12, 0.3),
    (1862, 298000.0, 500.0, "Foucault", "high", "right", 0, 0),
    (1880, 299944.0, 51.0, "Michelson", "high", "above right", 0, 0),
    (1907, 299710.0, 30.0, "Rosa, Dorsey", "high", "above right", 0, 0),
    (1935, 299774.0, 11.0, "Michelson et al.", "high", "above right", 0, 0),
    (1950, 299792.5, 3.0, "Essen", "low", "left", 0, 0),
    (1958, 299792.50, 0.10, "Froome", "high", "above right", 0, 0),
    (1972, 299792.4562, 0.0011, "Evenson et al.", "high", "above left", 0, 0),
)


@figure("e1-12-c-history", size=(FULL, 3.0), alt=ALT)
def c_history(c):
    f = ph.Frame(c, (1840, 1990), (-10, -0.6), box=(0, 0, 5.6, 3.2))
    f.axes(r"\text{year}", r"\text{relative uncertainty}", xticks=[1850, 1900, 1950],
           yticks=[-10, -8, -6, -4, -2], yticklabels=["10^{-10}", "10^{-8}", "10^{-6}", "10^{-4}", "10^{-2}"])
    for year, value, err, name, mark, pos, dx, dy in DATA:
        dev = math.log10(abs(value - C) / C)
        u = dev if err is None else math.log10(err / value)
        if err is not None:
            c.path([f(year, u), f(year, dev)], color="muted", width=style.CTRL)
            f.point(year, u, color="ink")
        f.point(year, dev, color="ink", hollow=True)
        y = {"dev": dev, "high": max(u, dev), "low": min(u, dev)}[mark]
        if dx or dy:
            c.path([f(year + 1.5, y + 0.05), f(year + dx, y + dy)], color="muted", width=style.CTRL)
        c.text(f(year + dx, y + dy), name, pos=pos, color="mutedtext", size="footnotesize")
    c.arrow(f(1983, -8.8), f(1983, -10), color="accent")
    c.text(f(1983, -9.4), "1983: c exact", pos="left", color="accent", size="footnotesize")
