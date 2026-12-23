---
title: The JCGM 101 method
---

A simulation that someone else can repeat needs rules: where the random numbers come from, how many trials to run, and what to report. JCGM 101 fixes them in a definite order [@jcgm2008mc]. This section follows that order with the tower of the opening.

## The steps

@fig:mcp-flow shows the steps as a flow diagram. The first two belong to any evaluation of uncertainty: write the model, and assign a distribution to each input. The law of propagation then reduces each distribution to its standard deviation. The Monte Carlo method keeps them whole and runs the trials.

::: figure fig:mcp-flow {fig=f2-11-flow width=0.9}
The steps of the Monte Carlo method of JCGM 101 as a flow diagram of seven boxes joined by arrows. From the top: (1) the model $Y = f(X_1, \dots, X_N)$; (2) a distribution for each input; (3) the number of trials $M$; (4) $M$ draws of every input; (5) $M$ values of $Y$ from the model; (6) the values sorted; (7) the estimate $\tilde{y}$, the standard uncertainty $u(\tilde{y})$ and a coverage interval. An arrow labelled "not stable" runs back from box 7 to box 4.
:::

Sorted from smallest to largest, the $M$ outputs of box 6 give a discrete version of the distribution function of $Y$. The value in place $r$ has the fraction $r/M$ of the outputs at or below it. @sec:mcp-coverage reads coverage intervals from that list. The loop from box 7 back to box 4 repeats the trials until the results stop changing, as the end of this section explains.

## Random numbers into draws

Where do the random numbers come from? Every draw starts with a uniform random number $U$, equally likely to fall anywhere between 0 and 1. A program makes these numbers by a fixed rule from a starting value, the seed, so the same seed gives the same numbers again. Python's random module uses the Mersenne Twister, MT19937 [@matsumoto1998]. All the simulations of this chapter come from it, and @sec:mcp-misconceptions shows what a poor generator does.

Three rules turn uniform numbers into the distributions of this book. A rectangle from $a$ to $b$ needs one number, and a triangle on the same range needs two:
$$ x = a + (b - a)\,U , \qquad x = a + (b - a)\,\frac{U_1 + U_2}{2} . $$ {#eq:mcp-rect-tri}
The second rule adds two rectangles, as the resistors of @ex:mcp-resistors did, and so gives the triangle. A Gaussian needs two uniform numbers for two draws, by the rule of Box and Muller [@box1958]:
$$ z_1 = \cos(2\pi U_1) \sqrt{-2 \ln(1 - U_2)} , \qquad z_2 = \sin(2\pi U_1) \sqrt{-2 \ln(1 - U_2)} . $$ {#eq:mcp-box-muller}
The two values $z_1$ and $z_2$ are independent and standard normal. A normal input with the estimate $x$ and the standard uncertainty $u$ is then $x + u z$.

A general rule lies behind all three. If $G$ is the distribution function of an input, continuous and increasing, then $x = G^{-1}(U)$ has the distribution $G$ (@exr:mcp-inverse). For the rectangle, $G^{-1}(U) = a + (b - a)\,U$ is the first rule of @eq:mcp-rect-tri.

::: example ex:mcp-draws (Draws from uniform numbers)
A generator gives the uniform numbers 0.731, 0.120 and 0.731. Turn the first into a resistor of @ex:mcp-resistors, and the next two into one trial of the tower. Its distance is normal about 10.00 m with $u = \qty{0.02}{m}$, and its angle normal about 80.0 degrees with $u = 1.0$ degree.

*Estimate.* 0.731 lies about three quarters of the way up the range from 99 Ω to 101 Ω, so the resistor is near 100.5 Ω.

*Solve.* By @eq:mcp-rect-tri, $R_1 = \qty{99}{\ohm} + \qty{2}{\ohm} \times 0.731 = \qty{100.462}{\ohm}$. By @eq:mcp-box-muller with $U_1 = 0.120$ and $U_2 = 0.731$, the root is $\sqrt{-2\ln 0.269} = 1.6206$. So $z_1 = \cos(0.7540) \times 1.6206 = 1.1813$ and $z_2 = \sin(0.7540) \times 1.6206 = 1.1093$. The distance is $\qty{10.00}{m} + \qty{0.02}{m} \times z_1 = \qty{10.0236}{m}$ and the angle $80.0^\circ + 1.0^\circ \times z_2 = 81.109^\circ$. The height of this trial is $d\tan\theta = \qty{64.08}{m}$.

*Check.* Both $z$ lie within $\pm 2$, as 95 percent of normal draws do. The sum of their squares is $z_1^2 + z_2^2 = -2\ln 0.269 = 2.626$, the square of the root.

*Meaning.* Each trial of the tower uses two uniform numbers, since one pair gives $z_1$ for the distance and $z_2$ for the angle. A million trials use two million of them, and the generator must give that many without a pattern.
:::

@fig:mcp-draws checks the three rules with $10^5$ draws each. The rectangle from $-1$ to $+1$ has the standard deviation $1/\sqrt{3} = 0.5774$, and the draws give 0.5770. The triangle on the same range has $1/\sqrt{6} = 0.4082$, and the draws give 0.4076. The standard normal draws give 0.9992.

::: figure fig:mcp-draws {fig=f2-11-draws width=1}
Uniform random numbers turned into draws, $10^5$ simulated draws in each panel, as histograms drawn as densities with the exact density as a curve. (a) The rectangle from $-1$ to $+1$ by @eq:mcp-rect-tri: flat at 0.5. (b) The triangle from $-1$ to $+1$ from two uniform numbers: a peak of 1 at zero. (c) The standard normal by @eq:mcp-box-muller: a bell with its peak of 0.40 at zero, from $-4$ to $+4$.
:::

## How many trials

The trials set the numerical precision of the results, and JCGM 101 states the precision first. Let $n_\mathrm{dig}$ be the number of significant digits to be reported for $u(\tilde{y})$, usually 1 or 2. JCGM 101 writes $u(\tilde{y})$ as an integer of $n_\mathrm{dig}$ digits times $10^{\kappa}$. The numerical tolerance is half a unit of the last digit [@jcgm2008mc]:
$$ \delta = \tfrac{1}{2} \times 10^{\kappa} . $$ {#eq:mcp-tolerance}
For the tower, $u(\tilde{y}) = \qty{6.03}{m}$ reported to two digits is $60 \times 10^{-1}$ m, so $\kappa = -1$ and $\delta = \qty{0.05}{m}$. A result is stable when its random scatter from run to run is small against $\delta$.

The scatter of the mean is $u/\sqrt{M}$ (@sec:mcp-idea). To keep twice that scatter within $\delta$, the tower needs $M \ge (2u/\delta)^2 = (2 \times 6.03/0.05)^2 = 58\,200$ trials. The ends of a 95 percent interval scatter more, since few outputs lie out there. For a normal output each end scatters by about $2.7\,u/\sqrt{M}$, which raises the need to about $4 \times 10^5$ trials (@exr:mcp-trials-needed).

::: figure fig:mcp-trials {fig=f2-11-trials width=1 interactive=mcp-trials}
The heights of the tower of @fig:mcp-opening from the first $M$ simulated trials, as histograms drawn as densities from 30 m to 100 m, with the normal density of the law as a curve. (a) $M = 100$: a ragged histogram. Its mean is 57.40 m, its standard deviation 5.59 m, and its 95 percent interval runs from 47.74 m to 70.92 m. (b) $M = 10^4$: the shape with its long right tail appears; 57.24 m, 6.03 m, and 47.24 m to 70.67 m. (c) $M = 10^6$: a smooth histogram; 57.31 m, 6.03 m, and 47.22 m to 70.74 m. In the moving version, a slider sets $M$ from 100 to $10^6$.
:::

@fig:mcp-trials shows the histogram of the tower filling in. A hundred trials give the location and a rough spread, $10^4$ show the long tail, and $10^6$ give a smooth curve. JCGM 101 asks for at least $10^4/(1-p)$ trials for a coverage probability $p$, which is $2 \times 10^5$ for 95 percent. It notes that $10^6$ trials often give a 95 percent interval correct to one or two significant digits [@jcgm2008mc].

## The adaptive procedure

The rule $M \ge (2u/\delta)^2$ needs $u$ before the run. How, then, can $M$ be chosen before the run? The adaptive procedure of JCGM 101 answers that. It runs the trials in batches, say of $10^4$ each, and computes the four results $\tilde{y}$, $u(\tilde{y})$ and the two interval ends from each batch. After $n_\mathrm{b}$ batches, each result has $n_\mathrm{b}$ values, and their mean scatters by
$$ s_\mathrm{b} = \sqrt{\frac{1}{n_\mathrm{b}(n_\mathrm{b} - 1)} \sum_{j=1}^{n_\mathrm{b}} \bigl(y^{(j)} - \bar{y}\bigr)^2} , $$ {#eq:mcp-adaptive}
where $y^{(j)}$ is the result from batch $j$ and $\bar{y}$ is their mean. The run stops when $2s_\mathrm{b} \le \delta$ for all four results, with $\delta$ from the $u(\tilde{y})$ of all the trials so far. The results are then taken from all the trials together.

For the tower, @fig:mcp-settle shows the four values of $2s_\mathrm{b}$ falling as the batches add up. The $2s_\mathrm{b}$ of $u(\tilde{y})$ stays below $\delta = \qty{0.05}{m}$ from batch 5 on. That of $\tilde{y}$ follows by batch 13, and that of the lower end from batch 24. The upper end, out in the long tail, settles last. Its $2s_\mathrm{b}$ falls below $\delta$ only at batch 56, after $5.6 \times 10^5$ trials. That matches the estimate of $4 \times 10^5$ from the normal shape, raised by the long tail.

::: figure fig:mcp-settle {fig=f2-11-settle width=1}
The adaptive procedure for the simulated tower, in batches of $10^4$ trials. (a) The running estimate $\tilde{y}$ from all the trials so far against the number of batches $n_\mathrm{b}$, from 1 to 56. A band of $\pm\delta = \pm \qty{0.05}{m}$ surrounds the final value of 57.30 m. Only the point of the first batch lies outside the band. (b) Twice the standard deviation $2s_\mathrm{b}$ of @eq:mcp-adaptive for the four results against $n_\mathrm{b}$ from 2 to 56, on a logarithmic scale. A dashed line marks $\delta$. From $n_\mathrm{b} = 3$ on, the curve of the upper interval end lies highest, and it crosses the line at $n_\mathrm{b} = 56$, where the run stops.
:::

::: check chk:mcp-method
1. Turn $U = 0.25$ into a draw from the rectangle from 9.98 m to 10.02 m, and $U_1 = 0.5$, $U_2 = 0.5$ into two standard normal draws.
2. A Monte Carlo run gives $u(\tilde{y}) = \qty{0.0372}{mm}$. Find $\delta$ for one and for two significant digits.
3. Why do the ends of a 95 percent interval need more trials than the mean?
:::
