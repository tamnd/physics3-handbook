---
title: The decay law
---

In 1900 Rutherford blew a gas from thorium salts into a chamber and measured the current that its rays carried through the air [@rutherford1900]. The current fell to half in about a minute, to a quarter in about two minutes, and so on. Whatever the starting amount, the time to fall by half stayed the same. Why should a fixed time halve any amount? This section finds the answer in one assumption about each nucleus, and tests the law that follows on Rutherford's readings.

## A constant chance

Suppose that each nucleus of a kind has the same chance to decay in each short time $\mathrm{d}t$, namely $\lambda\,\mathrm{d}t$. The chance does not depend on how long the nucleus has lived or on what the other nuclei do. Nor does it depend on the temperature and the chemistry around it. The constant $\lambda$ is the **decay constant**, with the unit $\mathrm{s^{-1}}$.

A game with dice shows what this assumption does. Throw 1000 dice, take away every die that shows a six, and throw the rest again. Each die has the chance $1/6$ to go at each throw, however many throws it has survived. @fig:dcy-dice shows a simulated game. The number left falls by about a sixth at each throw, so it falls as $1000 \times (5/6)^n$ after $n$ throws. It halves in $\ln 2/\ln(6/5) = 3.80$ throws, whatever the number at the start.

::: figure fig:dcy-dice {fig=q1-07-dice width=1 alt="A plot of the number of dice left, from 0 to 1000, against the number of throws, from 0 to 30. Dots, labelled simulated game, start at 1000 and fall, at first steeply and then more slowly, to a few dice at 30 throws. A smooth curve labelled 1000 times five sixths to the power n passes through the dots. Dotted lines mark 500 left near 3.8 throws, 250 near 7.6 throws and 125 near 11.4 throws."}
A simulated game with 1000 dice, in which every die that shows a six is taken away after each throw. The dots are one game from a computer with a fixed seed, not a real throw. The curve is the expected number, $1000 \times (5/6)^n$; it halves every 3.80 throws.
:::

The same counting for nuclei gives the decay law. Of $N$ nuclei, $\lambda N\,\mathrm{d}t$ decay on average in the time $\mathrm{d}t$.

::: law law:dcy-constant-chance (The constant chance of decay) {evidence=xp:dcy-thoron lean="none: an empirical law about nuclei; the theorem that follows from it is a target of the Lean list of Q1"}
Each nucleus of a given kind and state decays in a short time $\mathrm{d}t$ with the probability $\lambda\,\mathrm{d}t$. The constant $\lambda$ is the same for all nuclei of that kind. The probability does not depend on the age of the nucleus, on the other nuclei, or on the temperature, the pressure and the chemical bond. The chemical bond changes $\lambda$ by less than about 1 percent, and only for nuclei that decay by capturing an electron of their own atom.
:::

::: derivation der:dcy-decay-law (The decay law from a constant chance)
Let $N(t)$ be the number of nuclei at the time $t$. In the time $\mathrm{d}t$ the number falls by the number that decay, $\lambda N\,\mathrm{d}t$ on average, so

$$
\frac{\mathrm{d}N}{\mathrm{d}t} = -\lambda N.
$$ {#eq:dcy-rate}

Divide by $N$ and integrate from $0$ to $t$: $\ln N(t) - \ln N_0 = -\lambda t$, where $N_0 = N(0)$. So $N(t) = N_0 e^{-\lambda t}$. A second way gives the same result for one nucleus. Cut the time $t$ into $n$ short steps of $t/n$. The nucleus survives each step with the probability $1 - \lambda t/n$, and the steps are independent, so it survives them all with the probability $(1 - \lambda t/n)^n$. As $n$ grows this tends to $e^{-\lambda t}$. Out of $N_0$ nuclei, $N_0 e^{-\lambda t}$ survive on average.
:::

::: theorem thm:dcy-decay-law (The decay law) {lean="none: that the exponential solves dN/dt = -λN and is its only solution with N(0) = N0 is a target of the Lean list of Q1 that is not written yet"}
If each nucleus decays with the constant probability $\lambda\,\mathrm{d}t$ in each time $\mathrm{d}t$, then a nucleus survives to the time $t$ with the probability $e^{-\lambda t}$. Of $N_0$ nuclei at $t = 0$, the expected number left at $t$ is
$$
N(t) = N_0 e^{-\lambda t}.
$$ {#eq:dcy-decay-law}
This is the only solution of @eq:dcy-rate with $N(0) = N_0$.
:::

This is the **decay law**. It holds for the expected number of nuclei. The real number scatters about it, by about $\sqrt{N}$ as @sec:dcy-poisson shows. So for a sample of $10^{20}$ nuclei the law is exact to about one part in $10^{10}$. For a sample of ten it is only a guide.

## Half-life and mean life

How long does a nucleus live? The decay law answers with two times, @fig:dcy-decay-curve. The **half-life** $t_{1/2}$ is the time in which half of the nuclei decay. Set $e^{-\lambda t_{1/2}} = 1/2$:

$$
t_{1/2} = \frac{\ln 2}{\lambda}.
$$ {#eq:dcy-half-life}

After two half-lives a quarter is left, and after ten half-lives about one part in a thousand, $2^{-10} = 1/1024$. The **mean life** $\tau$ is the average time that a nucleus lives. A nucleus decays between $t$ and $t + \mathrm{d}t$ with the probability $e^{-\lambda t}\lambda\,\mathrm{d}t$, the chance to survive to $t$ times the chance to decay then. So

$$
\tau = \int_0^\infty t\,\lambda e^{-\lambda t}\,\mathrm{d}t = \frac{1}{\lambda} = \frac{t_{1/2}}{\ln 2}.
$$ {#eq:dcy-mean-life}

The mean life is longer than the half-life by the factor $1/\ln 2 = 1.443$. In one mean life the number falls by the factor $e$. Radon-222 has $t_{1/2} = \qty{3.8215}{d}$ [@kondev2021], so $\tau = \qty{5.513}{d}$.

The law has no memory. A nucleus that has already lived the time $t$ survives a further time $s$ with the probability $e^{-\lambda(t + s)}/e^{-\lambda t} = e^{-\lambda s}$. That is the same chance as for a fresh nucleus. So a nucleus does not age, and the half-life is the same at any moment you start the clock.

::: figure fig:dcy-decay-curve {fig=q1-07-decay-curve width=1 alt="Two panels. Panel (a), linear axes: the share left N over N zero, from 0 to 1, against the time in half-lives, from 0 to 6. A curve falls from 1 through 0.5 at 1, 0.25 at 2 and 0.125 at 3, with dotted lines to both axes at these points, and comes close to zero at 6. Panel (b): the same curve on a logarithmic vertical axis from 0.01 to 1 is a straight falling line. A dotted vertical line at 1.443 half-lives is labelled tau, where the line reaches 1 over e."}
The decay law against the time in half-lives. (a) On linear axes each half-life halves what is left. (b) On a logarithmic axis the law is a straight line with the slope $-\lambda$. The share falls to $1/e$ at the mean life $\tau$.
:::

## The activity

A detector does not see the nuclei that are left; it sees the decays. The number of decays per unit time is the **activity**,

$$
A = -\frac{\mathrm{d}N}{\mathrm{d}t} = \lambda N = A_0 e^{-\lambda t}.
$$ {#eq:dcy-activity}

The activity falls with the same half-life as the number of nuclei. Its SI unit is the becquerel, $\qty{1}{Bq}$, one decay per second. The old unit, the curie, is $\qty{3.7e10}{Bq}$, close to the activity of one gram of radium.

::: example ex:dcy-radium-gram (The activity of one gram of radium)
Find the activity of $\qty{1.000}{g}$ of radium-226. Its half-life is $\qty{1600}{yr}$ [@kondev2021], with $\qty{1}{yr} = \qty{3.1557e7}{s}$, and its molar mass is $\qty{226.025}{g/mol}$.

The number of nuclei is $N = (\qty{1.000}{g}/\qty{226.025}{g/mol}) \times \qty{6.02214e23}{mol^{-1}} = 2.6644 \times 10^{21}$. The decay constant is $\lambda = \ln 2/(1600 \times \qty{3.1557e7}{s}) = \qty{1.3728e-11}{s^{-1}}$. So $A = \lambda N = \qty{3.658e10}{Bq}$, or 0.989 curie. A gram of radium has 37 billion decays each second, and it loses only one atom in 2300 each year.
:::

::: example ex:dcy-iodine (How long until 1 percent?)
A patient takes iodine-131 for a disease of the thyroid. Its half-life is $\qty{8.0249}{d}$ [@kondev2021]. How long does it take for its activity to fall to 1 percent, if the body removed none of it?

The activity falls to $A_0/100$ when $e^{-\lambda t} = 1/100$, so $t = \ln 100/\lambda = t_{1/2} \times \ln 100/\ln 2 = \qty{8.0249}{d} \times 6.644 = \qty{53.3}{d}$. That is 6.6 half-lives, between six halvings, $1/64$, and seven, $1/128$. The body also sends iodine out, so the activity in the body falls faster.
:::

## Rutherford's thoron

Does a real gas follow the law? Rutherford's readings of 1900 test it, with the gas now called radon-220.

::: experiment xp:dcy-thoron (The decay of thorium emanation, 1900)
Rutherford passed a slow stream of air over thorium oxide into a metal chamber, and the air carried the emanation with it [@rutherford1900]. He then stopped the stream and closed the chamber. A voltage across the chamber drove the ions that the rays made in the air, and an electrometer measured the current. The current measures the activity of the gas. Table III of the paper gives the current $I$ at eight times $t$, relative to the first:

| $t$ (s) | 0 | 28 | 62 | 118 | 155 | 210 | 272 | 360 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $I$ | 1 | 0.69 | 0.51 | 0.23 | 0.14 | 0.067 | 0.041 | 0.018 |

Rutherford wrote that the current fell to one half in about one minute.
:::

If @eq:dcy-activity holds, $\ln I = \ln I_0 - \lambda t$, a straight line. A least-squares fit of $\ln I$ against $t$ treats each reading with the same relative uncertainty. It gives the slope $-\lambda = \qty{-0.01145}{s^{-1}}$ with the standard uncertainty $\qty{0.00042}{s^{-1}}$, from the scatter of the eight points about the line, @fig:dcy-thoron-fit. The scatter about the line is 0.14 in $\ln I$, or 14 percent in $I$. That is far more than the rounding of the table, so it comes from the measurement. The data set `rutherford1900-thoron` holds the table.

::: example ex:dcy-thoron-half (The half-life of thoron from 1900)
Find the half-life and its uncertainty from $\lambda = \qty{0.011446}{s^{-1}}$ with $u(\lambda) = \qty{0.000422}{s^{-1}}$.

By @eq:dcy-half-life, $t_{1/2} = 0.693147/\qty{0.011446}{s^{-1}} = \qty{60.56}{s}$. A relative uncertainty in $\lambda$ gives the same relative uncertainty in $t_{1/2}$, here $0.000422/0.011446 = 3.7$ percent, so $u(t_{1/2}) = \qty{2.2}{s}$. Rutherford's gas has $t_{1/2} = \qty{60.6(22)}{s}$, and the mean life is $\qty{87}{s}$.
:::

::: figure fig:dcy-thoron-fit {fig=q1-07-thoron-fit width=1 alt="Two panels. Panel (a): the relative current I on a logarithmic axis from 0.01 to 1 against the time from 0 to 400 s. Eight dots fall from 1 at time 0 to 0.018 at 360 s. A straight solid line labelled fit, half-life 60.6 s, passes among them. A dashed line labelled 55.6 s, NUBASE2020, starts at 1 and falls more steeply. Panel (b): the residual, the log of the reading minus the log of the fit, from minus 0.3 to 0.3, against the same time axis, with a horizontal line at zero. The eight residuals lie between about minus 0.22 and plus 0.18; the last one is the highest."}
Rutherford's thoron readings of 1900 [@rutherford1900]. (a) The current on a logarithmic axis with the fitted line, $t_{1/2} = \qty{60.6}{s}$, and the line of today's half-life, $\qty{55.6}{s}$ [@kondev2021]. (b) The residuals of $\ln I$ about the fit.
:::

The points lie close to one straight line over a factor of 55 in the current, so the decay is exponential within the scatter. Today's half-life of radon-220 is $\qty{55.6(1)}{s}$ [@kondev2021]. Rutherford's value is $\qty{5.0}{s}$ longer, 2.2 times its standard uncertainty. So it is a little long, but not by much more than chance allows. There may also be a reason in the apparatus. The emanation leaves a deposit on the walls of the chamber that is itself active and decays in hours. Its steady current would raise the last readings, where the current of the gas is small. The last residual is indeed the largest, and @exr:dcy-thoron-offset tests this idea.

::: check chk:dcy-decay-law
1. A sample has the half-life $\qty{10}{min}$. What share of it is left after $\qty{30}{min}$, and what is its mean life?
2. In the dice game, the chance to go at each throw is $1/6 = 0.167$, but the number left falls as $e^{-0.182n}$. Why are the two numbers different, and when are they nearly the same?
3. A nucleus of radon-222 has survived for 30 days. What is the chance that it survives 3.8 more days?
:::
