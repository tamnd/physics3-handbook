---
title: The mean of many measurements
---

A probability density is a whole curve. Often you want to say less: where the particle is found on average, and how far the results scatter. Two numbers do this. This section takes both from the wave function, and then says with care what they mean.

## Two numbers from a density

Start with results that you already have. You measured the place of a particle $N$ times, each time on a fresh one in the same state. The place $x_1$ came out $n_1$ times, $x_2$ came out $n_2$ times, and so on. The mean is the sum of all the results divided by $N$. In this sum each place appears as often as it came out, so it counts with the weight $n_1/N$, $n_2/N$ and so on.

Before the measurement you do not have the counts, but you know what to expect. The part $|\Psi|^2\,\mathrm{d}x$ of the particles will be found in the short interval at $x$. Take this part as the weight of $x$, and add up over all places:
$$ \langle x \rangle = \int_{-\infty}^{\infty} x\,|\Psi(x,t)|^2\,\mathrm{d}x . $$ {#eq:wfn-mean}
This is the **expectation value** of the position, the mean that you expect for many measurements. The wave function must be normalized, or the weights do not add up to 1.

There is a picture for it. Cut the density out of stiff card, @fig:wfn-balance. The card balances on a fingertip at $x = \langle x \rangle$, and there only. So a small hump far out can pull the mean as much as a large hump close by.

::: figure fig:wfn-balance {fig=q2-01-balance width=0.8}
A density cut out of card balances at its mean $\langle x \rangle$. The most probable place, under the top of the curve, lies to the left of it. The long tail on the right pulls the mean towards itself.
:::

The same weights give the mean of anything that depends on the place. For the square of $x$, and for a potential energy $U(x)$,
$$ \langle x^2 \rangle = \int_{-\infty}^{\infty} x^2\,|\Psi|^2\,\mathrm{d}x , \qquad \langle U \rangle = \int_{-\infty}^{\infty} U(x)\,|\Psi|^2\,\mathrm{d}x . $$ {#eq:wfn-mean-square}

The second number is the scatter. Take the distance of each result from the mean, square it, average, and take the root. That is the standard deviation (math3:P1). For the average of the squares,
$$ \langle (x - \langle x \rangle)^2 \rangle = \langle x^2 \rangle - 2\langle x \rangle\langle x \rangle + \langle x \rangle^2 = \langle x^2 \rangle - \langle x \rangle^2 , $$
and so
$$ \Delta x = \sqrt{\langle x^2 \rangle - \langle x \rangle^2} . $$ {#eq:wfn-spread}
Many books call $\Delta x$ the uncertainty of the position. Do not read it as a fault of the ruler. The ruler may be perfect, and the results scatter all the same.

::: example ex:wfn-box-mean (The lowest state of a box)
Q1 found the lowest state of a particle between two walls at $x = 0$ and $x = a$ in Chapter 13: $\Psi = \sqrt{2/a}\,\sin(\pi x/a)$, times a phase. Find $\langle x \rangle$ and $\Delta x$ for $a = \qty{1.0}{nm}$.

The density is $(2/a)\sin^2(\pi x/a)$. It is the same on both sides of the middle, so it balances there, and $\langle x \rangle = a/2$ without an integral.

For $\langle x^2 \rangle$ write $\sin^2$ as $\frac12(1 - \cos(2\pi x/a))$. Then
$$ \langle x^2 \rangle = \frac{1}{a}\int_0^a x^2\,\mathrm{d}x - \frac{1}{a}\int_0^a x^2\cos\frac{2\pi x}{a}\,\mathrm{d}x = \frac{a^2}{3} - \frac{a^2}{2\pi^2} . $$
The second integral takes two integrations by parts and gives $a^3/(2\pi^2)$. Subtract $\langle x \rangle^2 = a^2/4$ and take the root:
$$ \Delta x = a\sqrt{\frac{1}{12} - \frac{1}{2\pi^2}} = \qty{0.181}{nm} . $$
For a density that is even over the whole box the second term is missing, and $\Delta x = a/\sqrt{12} = \qty{0.289}{nm}$. The lowest state is narrower, because the wave is small near the walls.
:::

## Many systems, not one system for a long time

Look again at how the mean was made. We took many particles, all in the same state, and measured each of them once. @fig:wfn-measurements shows a simulation of 200 such measurements for the state of @ex:wfn-box-mean. Their mean is $\qty{0.496}{nm}$ and their standard deviation is $\qty{0.179}{nm}$, close to the 0.500 and the 0.181 of the theory.

::: figure fig:wfn-measurements {fig=q2-01-measurements width=1}
The places found in 200 simulated measurements, each on a fresh particle in the lowest state of a box $\qty{1}{nm}$ wide. The curve is the expected count for each bar. The dashed line marks the mean of the 200 results, and the arrows below show $\langle x \rangle \pm \Delta x$.
:::

How close should the mean of $N$ results come? The rule from the scatter of measurements holds here as well (math3:P1): the mean itself scatters by
$$ \frac{\Delta x}{\sqrt{N}} . $$ {#eq:wfn-mean-scatter}
For 200 results this is $\qty{0.013}{nm}$. The simulated mean is $\qty{0.004}{nm}$ off, well inside.

Now try it with one particle, measured again and again. The first measurement finds it at some place, say at $\qty{0.29}{nm}$. Measure once more, directly after. You find $\qty{0.29}{nm}$ again. This is a fact of experience: a track in a detector is a row of such finds, each close to the last. So after the first measurement the particle is no longer in the old state. It is in a narrow state at the place where you found it, and the later results tell you about this new state.

So $\langle x \rangle$ is not a mean over time for one particle. It is a mean over many particles that were prepared alike. When you read "the mean position of the electron", add in thought: "of many electrons in this state".

## A mean where nothing is

Go back to the electron directly behind the two slits. @fig:wfn-two-humps shows its density: two boxes of the width $a = \qty{62}{nm}$, with the centres $\qty{272}{nm}$ apart. Take $x = 0$ halfway between them. The two boxes balance at this place, so $\langle x \rangle = 0$. There is a wall at $x = 0$. Measure ten thousand electrons, and not one is found there. That is the answer to the last prediction.

::: figure fig:wfn-two-humps {fig=q2-01-two-humps width=0.8}
The density directly behind two slits, with its mean (dashed line) and the range $\langle x \rangle \pm \Delta x$ (double arrow, $2\Delta x$ long). The mean lies in the wall between the slits, where no electron is ever found.
:::

This is no paradox. The mean of a die is 3.5, and no throw shows 3.5. The name "expectation value" is old and does not help: it need not be a value that you expect in any single measurement.

The scatter for the two slits follows from one line. An electron is found in a slit whose centre lies $d/2$ from the middle, and inside the slit it scatters as in an even box. The two parts add as squares:
$$ \Delta x = \sqrt{\frac{d^2}{4} + \frac{a^2}{12}} . $$ {#eq:wfn-slits-spread}
With the numbers of the experiment this is $\qty{137}{nm}$. Nearly all of it comes from the first term, the distance between the slits.

Mean and scatter are a short report on a density. They do not tell you that there are two humps. When the shape matters, draw the whole curve.

::: check chk:wfn-expectation
1. Five measurements give 1, 2, 2, 3 and $\qty{7}{nm}$. Find the mean and the standard deviation of these five results. Is the mean the place that came out most often?
2. A particle is in an even box from $x = 0$ to $x = \qty{4}{nm}$. Find $\langle x \rangle$ and $\Delta x$.
3. A friend says: "I measure the electron in the box a hundred times in quick succession. The mean of my results is $\langle x \rangle$." What does the friend find, and what should be done instead?
:::
