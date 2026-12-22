"""S14, Chapter 1, fig:msr-sig-figs. A calculator shows ten digits; the result has three significant figures.

The ball of ex:msr-speed-figures rolls 2.50 m in 1.53 s. The calculator gives 2.50/1.53 = 1.633986928; the result to
give is 1.63 m/s, with the three figures of the data.
"""

from phb.figlib import FULL, figure, style

D, T = 2.50, 1.53
SHOWN = f"{D / T:.9f}"
assert SHOWN == "1.633986928"

ALT = ("Left, a calculator screen shows 1.633986928; the first three digits 1.63 are dark and the rest are grey. A "
       "brace under 1.63 is marked 'from the measurement', and a brace over the grey digits is marked 'from the "
       "division only'. An arrow leads to a box on the right that shows 1.63 m/s, marked 'the result'.")


@figure("s14-01-sig-figs", size=(4.5, 1.6), alt=ALT)
def figs(c):
    c.view(-0.1, 4.4, -0.75, 0.75)
    c.rounded_rect(0, -0.35, 2.1, 0.35, 0.08, color="ink", width=style.VECTOR, fill="accent!6")
    c.label((1.05, 0), SHOWN[:4] + r"\textcolor{mutedtext}{" + SHOWN[4:] + "}", pos="center", size="large")
    split = 0.97
    c.brace((split, -0.13), (0.64, -0.13), "")
    c.brace((split + 0.02, 0.13), (1.46, 0.13), "")
    c.text((0.81, -0.35), "from the measurement", pos="below", size="footnotesize")
    c.text((1.22, 0.35), "from the division only", pos="above", size="footnotesize")
    c.arrow((2.25, 0), (2.95, 0), color="accent", width=style.VECTOR)
    c.rounded_rect(3.05, -0.35, 4.3, 0.35, 0.08, color="accent", width=style.VECTOR, fill="white")
    c.label((3.675, 0), r"1.63\,\mathrm{m/s}", pos="center", size="large", color="accent")
    c.text((3.675, 0.35), "the result", pos="above")
