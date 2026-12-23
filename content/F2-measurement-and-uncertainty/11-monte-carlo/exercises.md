---
title: Exercises
---

## Random numbers and trials

::: exercise exr:mcp-predict-check {level=1 kind=context}
Return to your predictions at the start of the chapter. (a) What shape has the histogram of the sum of two resistors, each anywhere between 99 Ω and 101 Ω with equal chance? (b) The tower runs with $10^4$ trials and then with $10^6$. Which result becomes ten times more precise, and which stays about the same? (c) Give one case of this chapter where the simulated interval is shorter than the law's, and one where it is longer.
:::

::: exercise exr:mcp-inverse {level=2 kind=derivation}
Let $U$ be uniform between 0 and 1, and let $G$ be a continuous, increasing distribution function. (a) Show that $X = G^{-1}(U)$ has $P(X \le x) = G(x)$ for every $x$. (b) The time to the next click of a counter has the exponential distribution $G(x) = 1 - e^{-x/\tau}$ for $x \ge 0$. Find the rule for $x$ in terms of $U$, and the draw for $\tau = \qty{2.0}{s}$ and $U = 0.731$. (c) The triangle from $-1$ to $+1$ has $G(x) = (1 + x)^2/2$ for $x \le 0$ and $G(x) = 1 - (1 - x)^2/2$ for $x \ge 0$. Invert it, and find the draw for $U = 0.731$. How many uniform numbers does this rule use, against the rule of @eq:mcp-rect-tri?
:::

::: exercise exr:mcp-trials-needed {level=2 kind=derivation}
The tower at 80 degrees has $u(\tilde{y}) = \qty{6.03}{m}$, and the result is to be reported to two significant digits, so $\delta = \qty{0.05}{m}$. (a) How many trials keep twice the scatter $u/\sqrt{M}$ of the mean within $\delta$? (b) Among $M$ outputs, the number that fall below a value $\eta$ is binomial, with the mean $M\,G(\eta)$ and the scatter $\sqrt{M G (1 - G)}$. A small shift $\Delta\eta$ of the value changes that number by about $M g(\eta)\,\Delta\eta$, where $g$ is the density. Show that the end of a 95 percent interval scatters by $\sqrt{0.025 \times 0.975/M}\,/g(\eta)$, and that this is $2.67\,u/\sqrt{M}$ for a normal output. (c) How many trials keep twice that scatter within $\delta$? (d) How many trials does the rule $10^4/(1 - p)$ of JCGM 101 ask for at $p = 0.95$ and at $p = 0.99$?
:::

::: exercise exr:mcp-lcg {level=2 kind=computation}
A small generator follows the rule $x_{n+1} = (5x_n + 1) \bmod 256$. (a) Start from $x_0 = 0$ and find $x_1$ to $x_6$. (b) Show that every pair obeys $x_{n+1} = 5x_n + 1 - 256k$ for a whole number $k$ from 0 to 4. What does this mean for the points $(x_n, x_{n+1})$ of @fig:mcp-exr-lcg? (c) For RANDU, $x_{n+1} = 65539\,x_n \bmod 2^{31}$, show that $65539^2 \bmod 2^{31} = 6 \times 65539 - 9$. Deduce that $x_{n+2} - 6x_{n+1} + 9x_n$ is a whole multiple of $2^{31}$. What does that mean for the triples?
:::

::: figure fig:mcp-exr-lcg {fig=f2-11-exr-lcg width=1}
Pairs of successive random numbers, each divided by its range so that it lies between 0 and 1. (a) The 256 pairs $(x_n, x_{n+1})$ of the rule $x_{n+1} = (5x_n + 1) \bmod 256$ from $x_0 = 0$: the points lie on 5 parallel lines that rise steeply from left to right. (b) 256 pairs of successive numbers from MT19937 with the seed 1190: the points scatter over the square with no pattern.
:::

::: exercise exr:mcp-adaptive {level=2 kind=computation}
The first five batches of $10^4$ simulated trials of the tower at 80 degrees give the means 57.2356 m, 57.3094 m, 57.3632 m, 57.2226 m and 57.1703 m. (a) Find their mean and $s_\mathrm{b}$ by @eq:mcp-adaptive. (b) With $\delta = \qty{0.05}{m}$, does the mean pass the test $2s_\mathrm{b} \le \delta$ after five batches? (c) The value of $s_\mathrm{b}$ falls about as $1/\sqrt{n_\mathrm{b}}$. Estimate the number of batches the mean needs, and compare with @fig:mcp-settle. (d) Why must each batch use new random numbers, and not start again from the same seed?
:::

## Shapes and intervals

::: exercise exr:mcp-sphere {level=2 kind=computation}
A steel ball is measured with a ruler as $D = \qty{10.0}{mm}$, with $u(D) = \qty{1.0}{mm}$, normal. Its volume is $V = \pi D^3/6$. (a) Find $V$, $u(V)$ and the 95 percent interval by the law of propagation. (b) @fig:mcp-exr-sphere shows $10^4$ simulated volumes, with the mean 539.3 mm³, the median 523.0 mm³ and the standard deviation 161.2 mm³. The symmetric interval runs from 271.3 mm³ to 896.7 mm³, and the shortest from 252.2 mm³ to 864.3 mm³. Compare them with the law. (c) For a normal $D$ with the mean $\mu$ and the standard deviation $\sigma$, $\langle D^3 \rangle = \mu^3 + 3\mu\sigma^2$. Find the expected volume, and compare it with the simulated mean. (d) Which estimate would you report, and with which interval?
:::

::: figure fig:mcp-exr-sphere {fig=f2-11-exr-sphere width=0.8}
The volume of the steel ball of @exr:mcp-sphere from $10^4$ simulated diameters, normal about 10.0 mm with $u = \qty{1.0}{mm}$. The histogram, drawn as a density from 0 to 1200 mm³, has a long tail to the right. The normal density of the law, with the mean 523.6 mm³ and the standard deviation 157.1 mm³, is drawn over it as a curve. Two bars under it mark the symmetric and the shortest 95 percent intervals of the simulation.
:::

::: exercise exr:mcp-square {level=2 kind=computation}
The offset $X$ of an instrument is estimated as 0 with $u(X) = 1$, normal, and the model is $Y = X^2$, as for a power from a voltage. (a) What does the law of propagation give for $y$ and $u(y)$, and why? (b) @fig:mcp-exr-square shows $10^6$ simulated values of $Y$, with the mean 0.998, the standard deviation 1.411 and the median 0.454. The symmetric interval runs from 0.00098 to 5.019, and the shortest from 0 to 3.833. Why does the shortest interval start at 0? (c) $Y$ is the square of a standard normal variable, so it has the chi-square distribution with one degree of freedom of Chapter 10. Give its mean and its standard deviation, and find the ends of its two 95 percent intervals from the normal distribution. Compare with the simulation.
:::

::: figure fig:mcp-exr-square {fig=f2-11-exr-square width=0.8}
The square $Y = X^2$ of a normal $X$ about 0 with $u = 1$, from $10^6$ simulated draws. The histogram, drawn as a density from 0 to 8, is highest at the left edge and falls steeply. The law of propagation gives $y = 0$ with $u = 0$, drawn as a single line at 0. Two bars under the histogram mark the symmetric 95 percent interval, from 0.00098 to 5.019, and the shortest, from 0 to 3.833.
:::

::: exercise exr:mcp-short-pendulum {level=2 kind=computation}
A short pendulum gives $L = \qty{0.250}{m}$ with $u(L) = \qty{0.002}{m}$ and one period $T = \qty{1.00}{s}$ with $u(T) = \qty{0.05}{s}$, both normal. The model is $g = 4\pi^2 L/T^2$. (a) Find $g$, $u(g)$ and the 95 percent interval by the law. (b) @fig:mcp-exr-pendulum shows $10^6$ simulated values, with the mean 9.946 m/s², the median 9.870 m/s² and the standard deviation 1.011 m/s². The symmetric interval runs from 8.184 m/s² to 12.145 m/s², and the shortest from 8.042 m/s² to 11.957 m/s². Find the shift of the mean from $\tfrac{1}{2}\,(\partial^2 g/\partial T^2)\,u^2(T)$, and compare it with the simulation. (c) Find the differences between the ends of the two intervals. Compare them with the numerical tolerance $\delta$ for $u(g)$ to one and to two significant digits. (d) How would you change the measurement so that the two intervals agree within $\delta$ for two digits?
:::

::: figure fig:mcp-exr-pendulum {fig=f2-11-exr-pendulum width=0.8}
The $g$ of the short pendulum of @exr:mcp-short-pendulum from $10^6$ simulated pairs of $L$ and $T$. The histogram, drawn as a density from 6 m/s² to 16 m/s², leans to the right of the normal density of the law. That density has the mean 9.870 m/s² and the standard deviation 0.990 m/s². Bars under them mark two 95 percent intervals. The law's runs from 7.929 m/s² to 11.810 m/s², and the symmetric one of the simulation from 8.184 m/s² to 12.145 m/s².
:::

::: exercise exr:mcp-angle {level=2 kind=derivation}
The tower of this chapter is sighted from $d = \qty{10.00}{m}$ with $u(d) = \qty{0.02}{m}$ and $u(\theta) = 1.0^\circ$. (a) Show that the law gives the relative uncertainty
$$ \frac{u(h)}{h} = \sqrt{\Bigl(\frac{u(d)}{d}\Bigr)^2 + \Bigl(\frac{u(\theta)}{\sin\theta \cos\theta}\Bigr)^2} , $$
with $u(\theta)$ in radians, and that it is least at 45 degrees. Find its value there. (b) @fig:mcp-exr-angle plots the law and $10^5$ simulated trials at each angle from 10 to 85 degrees. The simulation gives 0.05468 at 70 degrees, 0.07070 at 75 degrees and 0.23666 at 85 degrees, against the law's 0.05434, 0.06984 and 0.20103. Up to which angle do the two agree within 1 percent? (c) Is 45 degrees still the best angle, as @eq:prp-best-angle found?
:::

::: figure fig:mcp-exr-angle {fig=f2-11-exr-angle width=0.8}
The relative standard uncertainty $u(h)/h$ of the height of the tower against the angle of sight from 10 to 85 degrees, on a logarithmic scale from 0.02 to 0.3. The law of propagation is drawn as a curve, and the simulation as points, each from $10^5$ trials. Both are least at 45 degrees, at 0.035. The points lie on the curve up to about 70 degrees and above it at 80 and 85 degrees.
:::

## Correlation and validation

::: exercise exr:mcp-correlated-sum {level=1 kind=computation}
Two inputs $X_1$ and $X_2$ have the estimates 0, the standard uncertainties 1 and the correlation coefficient $r = 0.8$, both normal. (a) Use the standard normal draws $z_1 = 1.1813$ and $z_2 = 1.1093$ of @ex:mcp-draws in @eq:mcp-pairs, and find one pair $x_1$, $x_2$. (b) Find $u(X_1 - X_2)$ and $u(X_1 + X_2)$ by the law with the covariance. (c) What would a simulation that drew the two inputs independently give for each, and in which direction would it be wrong?
:::

::: exercise exr:mcp-jcgm-wide {level=2 kind=computation}
The sum $Y = X_1 + X_2 + X_3 + X_4$ of @sec:mcp-validation has three rectangles of standard deviation 1 and one of standard deviation 10, all centred on zero. (a) Find $u(y)$ and the 95 percent interval of the law. (b) Find the half-width of the wide rectangle by itself, and the half-width of its central 95 percent. (c) The simulation gives the interval from $-17.001$ to $+17.032$. Explain why its half-width lies between the two values of part (b). (d) Which coverage factor $k = U_p/u(y)$ would make the law's interval match the simulation?
:::

::: exercise exr:mcp-intensity-small {level=2 kind=computation}
Run the intensity of @ex:mcp-intensity with smaller uncertainties of the level. With $u(\Delta L) = 0.2$ dB, $10^5$ simulated trials give the symmetric interval from 0.9132 to 1.0940. With $u(\Delta L) = 1.0$ dB, they give 0.6351 to 1.5669. (a) Find the law's 95 percent interval in each case. (b) Find $d_\mathrm{low}$ and $d_\mathrm{high}$. (c) Validate the law to one and to two significant digits in each case. (d) Find the exact ends from the normal $\ln Y$, and check that $10^5$ trials were enough for the test.
:::

::: exercise exr:mcp-lab-own {level=3 kind=data}
Take your own pendulum budget from the lab of Chapter 5, or the simulated one of @sec:mcp-milestone-lab. (a) Assign a distribution to every input, and say why. (b) Run at least $10^6$ trials in a spreadsheet or in Python, and report $\tilde{y}$, $u(\tilde{y})$ and both 95 percent intervals, with $M$ and the seed. (c) Validate the law of propagation to one and to two digits. (d) Change the one judgement you trust least, such as the distribution of the balance point, and report what moves.
:::
