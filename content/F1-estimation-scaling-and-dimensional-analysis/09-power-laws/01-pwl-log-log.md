---
title: Reading a log-log plot
---

A straight line on a log-log plot is the usual first sign of a power law. It is also easy to see one where there is none. This section shows how to read the exponent from such a plot, and how much of the plot you need before you trust the line.

## The slope is the exponent

A **power law** is a relation $y = C x^{\alpha}$ between two positive quantities, with a constant $C$ and an exponent $\alpha$, over a stated range of $x$. Take the logarithm of both sides:
$$ \log_{10} y = \log_{10} C + \alpha \log_{10} x . $$ {#eq:pwl-log-line}
On a log-log plot this is a straight line with the slope $\alpha$. So two points of the line are enough to find the exponent:
$$ \alpha = \frac{\log_{10} y_2 - \log_{10} y_1}{\log_{10} x_2 - \log_{10} x_1} = \frac{\log_{10} (y_2/y_1)}{\log_{10} (x_2/x_1)} . $$ {#eq:pwl-two-points}
The ratio of two logarithms does not depend on their base. The natural logarithm gives the same $\alpha$ as $\log_{10}$, and so does the logarithm of any other base.

A power law has a property that no other function has. Multiply $x$ by a factor $k$, and $y$ changes by the factor $k^{\alpha}$, at every $x$. A step of a factor of 10 in $x$ always moves $y$ by the same factor, whether $x$ is small or large. So the law has no size of its own at which its behaviour changes. This is why it is a straight line on log axes.

::: example ex:pwl-two-points (The exponent from two planets)
The Earth goes round the Sun at the distance $a = \qty{1.496e8}{km}$ in $T = 365.2$ days. Neptune is at $\qty{4.515e9}{km}$ and takes 59 800 days [@williams2026]. Find the exponent of the law $T \propto a^{\alpha}$ from these two planets.

*The run.* $\log_{10}(4.515 \times 10^{9} / 1.496 \times 10^{8}) = \log_{10} 30.18 = 1.4797$.

*The rise.* $\log_{10}(59\,800/365.2) = \log_{10} 163.7 = 2.2142$.

*The slope.* $\alpha = 2.2142/1.4797 = 1.496$.

*Meaning.* The exponent is 3/2 within 0.3 %, as Kepler's third law and Chapter 4 give. Two points of a power law far apart fix the exponent well. Two points close together, or with scatter, fix it poorly.
:::

@fig:pwl-planets draws the example. The flat side of the triangle is the run and the upright side is the rise, both in powers of ten. The third side joins the Earth and Neptune, and its slope is the exponent. The other six planets lie on this line too.

::: figure fig:pwl-planets {fig=f1-09-planets width=0.8}
The period of the eight planets against the size of their orbit, on log-log axes. The triangle in the accent joins the Earth and Neptune. Its flat and upright sides are the changes in the logarithms, and their ratio is the slope of the third side.
:::

To read a slope from a printed log-log plot, do not count millimetres on the page. Read the values of two points far apart on the line, and use @eq:pwl-two-points. The two axes of a log-log plot often have decades of different lengths, so a slope of 1 is not always a line at 45 degrees.

## One decade is not enough

Is every straight line on a log-log plot a power law? @fig:pwl-three-laws answers with three made-up laws. All three are 1 at $x = 1$. The first is the power law $y = x^{-1.1}$. The second is a log-normal curve, the bell curve of $\ln x$. The third is the power law $y = 1/x$, cut off by the factor $e^{-(x-1)/50}$.

::: figure fig:pwl-three-laws {fig=f1-09-three-laws width=1}
Three made-up laws: a power law, a log-normal curve and a power law with an exponential cut-off. Left: over one decade, all three look like straight lines. Right: over four decades, they part.
:::

Over the decade from 1 to 10, the three curves differ by at most about 12 % at every point. On log axes 12 % is 0.05 in $\log_{10} y$, a small fraction of the decade. So all three look straight, with nearly the same slope. Over four decades the difference is large. At $x = 10^{4}$ the log-normal curve lies 44 times below the power law, and the cut-off curve has dropped off the graph.

The *local slope* of a curve on a log-log plot is the slope of its tangent,
$$ \alpha_\text{loc} = \frac{\mathrm{d} \ln y}{\mathrm{d} \ln x} . $$ {#eq:pwl-local-slope}
It is the same at every $x$ only for a power law. For the log-normal curve of the figure it is $-1 - (\ln x)/9$. It changes from $-1$ at $x = 1$ to $-1.26$ at $x = 10$, and the eye does not see the bend. Clauset, Shalizi and Newman found that a log-normal can look like a power law over several decades, and that the two are hard to tell apart in data [@clauset2009].

So a straight line on a log-log plot is evidence of a power law, but weak evidence. It is stronger when the line holds over many decades and when a model predicts the exponent. A line over one decade shows only that the local slope changes little over that decade.

## The range of a law

No power law in nature holds for all $x$. The speed of waves on water grows as $\lambda^{1/2}$ for long waves and falls as $\lambda^{-1/2}$ for short ripples. The two laws meet at 17 mm (@sec:dan-waves). Chapter 8 found that the exponent of the power of mammals rises from about 0.6 for a shrew to about 1 for an elephant. A power law is a model of the data over a range, and its exponent belongs to that range.

The counts of @fig:pwl-opening show both ends of a range. Below magnitude 4.4 they fall, because the catalogue misses many small earthquakes, not because nature changes. Gutenberg and Richter found that the counts of the largest earthquakes, above magnitude 8.5, fall faster than their law [@gutenberg1949]. So write each power law with the range of its data, and do not use it far outside that range.

::: check chk:pwl-log-log
1. On a log-log plot a line passes through $(x, y) = (2, 50)$ and $(200, 5)$. Find its exponent.
2. A power law has the exponent 3. By what factor does $y$ change when $x$ grows by 10 %?
3. Data follow a straight line on a log-log plot for $x$ from 3 to 20. Is this good evidence of a power law? Give one reason.
:::
