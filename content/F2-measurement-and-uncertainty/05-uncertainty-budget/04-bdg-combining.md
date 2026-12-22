---
title: Combining
---

The budget table lists six standard uncertainties in five different units. The result needs one standard uncertainty, in the unit of $g$. This section combines them, first for the simplest model, a sum, and then for any smooth model.

## A sum of independent inputs

Let the output be a sum, $Y = X_1 + X_2 + \dots + X_N$. The variance of a sum is the sum of all the variances and covariances of its terms (math3:P1, Chapter 4), as in @eq:rep-var-mean-general. If the inputs are independent, every covariance is zero, and only the variances remain. In the language of a budget,
$$ u_\mathrm{c}^2(y) = u^2(x_1) + u^2(x_2) + \dots + u^2(x_N) . $$ {#eq:bdg-rss-sum}
The **combined standard uncertainty** $u_\mathrm{c}(y)$ is the standard uncertainty of the output obtained from the standard uncertainties of the inputs of a measurement model [@jcgm2012vim]. @eq:bdg-rss-sum gives it as a root sum of squares. It holds under two conditions:

- *The inputs are independent.* No error is shared between two inputs. Two lengths read with one tape share the error of its class, and Chapter 7 adds the covariance that this brings.
- *The model is a sum.* Then the rule is exact. It holds for any shapes of the distributions, since variances add whatever the shapes (@sec:dis-uniform).

The rule extends at once to a weighted sum $Y = c_1 X_1 + \dots + c_N X_N$ with fixed numbers $c_i$. Since a variance scales with the square of a factor, $u_\mathrm{c}^2(y) = \sum_i c_i^2 u^2(x_i)$, under the same two conditions. @fig:bdg-variance-sum tests the rule on simulated inputs of two different shapes.

::: figure fig:bdg-variance-sum {fig=f2-05-variance-sum width=1}
Variances add, tested on 10 000 simulated pairs of readings. (a) A rectangular input with standard deviation 0.3 mm. (b) A normal input with standard deviation 0.4 mm. (c) Their sum, with a standard deviation of 0.500 mm in the simulation against $\sqrt{0.3^2 + 0.4^2} = 0.5$ mm from @eq:bdg-rss-sum. The plain sum of the two, 0.7 mm, is drawn as two dashed lines at $\pm 0.7$ mm for comparison.
:::

::: example ex:bdg-length (The length of the pendulum)
In @eq:bdg-pendulum-model, $L = \ell + d$. Find $L$ and $u(L)$ from the inputs of @sec:bdg-evaluating.

*Estimate.* The two terms are 0.5 mm and 5.8 mm. Squares add, so the larger one wins: $u(L)$ is close to 5.8 mm (@fig:bdg-length).

*Solve.* $L = \qty{704.0}{mm} + \qty{100}{mm} = \qty{804}{mm}$. The thread was read on a tape, and the centre of mass was guessed, so the two errors are independent. By @eq:bdg-rss-sum,
$$ u(L) = \sqrt{(\qty{0.500}{mm})^2 + (\qty{5.774}{mm})^2} = \qty{5.795}{mm} . $$

*Check.* The thread adds only 0.4 percent to the 5.774 mm of the guess. A plain sum would give 6.27 mm, which is 8 percent too large.
:::

::: figure fig:bdg-length {fig=f2-05-length width=1}
The length of the pendulum (@ex:bdg-length). (a) The two inputs, not to scale: the thread $\ell = \qty{704}{mm}$, read on a tape, and the distance $d = \qty{100}{mm}$ to the guessed centre of mass, which may lie anywhere in the shaded band of $\pm 10$ mm. (b) The two contributions drawn to scale as the sides of a right triangle, 5.774 mm and 0.500 mm. The hypotenuse, $u(L) = \qty{5.795}{mm}$, is barely longer than the long side. Below it, $u(L)$ and the plain sum 6.274 mm, with a bar of 1 mm for the scale.
:::

::: example ex:bdg-relay (Three timekeepers)
A relay of three legs is timed by three people, each with a separate stopwatch. Their times are 12.84 s, 13.07 s and 12.91 s. The start and the stop of each person have independent errors, so each leg has $u = \qty{0.05}{s}$. Find the total time and its combined standard uncertainty.

*Estimate.* Three equal terms give $\sqrt{3} \approx 1.7$ times one of them, near 0.09 s.

*Solve.* The total is $\qty{38.82}{s}$. By @eq:bdg-rss-sum,
$$ u_\mathrm{c} = \sqrt{3 \times (\qty{0.05}{s})^2} = \qty{0.0866}{s} . $$

*Check.* The plain sum, 0.15 s, overstates the uncertainty by $\sqrt{3}$ (@fig:bdg-relay). If all three watches were 50 ppm fast, that error would be shared, and it would add in full: $\qty{38.82}{s} \times 50 \times 10^{-6} = \qty{0.0019}{s}$. Against 0.087 s it is negligible here, but a shared error never averages away (Chapter 7).
:::

::: figure fig:bdg-relay {fig=f2-05-relay width=1}
Three timekeepers (@ex:bdg-relay). (a) The three legs, 12.84 s, 13.07 s and 12.91 s, each timed with its own stopwatch, and the total 38.82 s. (b) The uncertainties in s: 0.050 for each leg and the combined value $u_\mathrm{c} = \qty{0.0866}{s}$. The plain sum, 0.150 s, is drawn as an outline. The last bar is the error of 0.0019 s that three watches 50 ppm fast would share.
:::

The root sum of squares has a picture. Two independent contributions are the two sides of a right triangle, and the combined uncertainty is its hypotenuse (@fig:bdg-rss-triangle). Three contributions are the edges of a box, and $u_\mathrm{c}$ is its diagonal. The plain sum is the path along the edges, which is always longer.

::: figure fig:bdg-rss-triangle {fig=f2-05-rss-triangle width=1 interactive=squares-add}
The root sum of squares as a length. (a) Two contributions, 0.3 and 0.4, are the sides of a right triangle. The combined value 0.5 is the hypotenuse, and the plain sum 0.7 is the path along the two sides. (b) Three contributions, 0.3, 0.4 and 1.2, are the edges of a box drawn in perspective; the combined value 1.3 is its diagonal. In the moving figure, two sliders set the sides, and the share of each is shown.
:::

## One input at a time

The model of the pendulum is not a sum. It has a product, a quotient and a square. Still, near the estimates, a smooth model changes almost in proportion to a small change of any one input. Over steps of the size of the uncertainties, it is close to a weighted sum,
$$ Y \approx y + c_1 (X_1 - x_1) + \dots + c_N (X_N - x_N) , $$
where $c_i$ is the change of $y$ per unit change of $x_i$. Chapter 6 calls $c_i$ the sensitivity coefficient and finds it from a derivative. Here you can find what you need without one. Change one input by its standard uncertainty, keep the others at their estimates, and compute the output again. The change is the **uncertainty contribution** of that input, the part of the uncertainty of the output that comes from it [@jcgm2008gum]:
$$ u_i(y) = \bigl| f(x_1, \dots, x_i + u(x_i), \dots, x_N) - f(x_1, \dots, x_N) \bigr| . $$ {#eq:bdg-step}
For the weighted sum this is $|c_i| u(x_i)$ exactly, so @eq:bdg-rss-sum becomes
$$ u_\mathrm{c}^2(y) = \sum_{i=1}^{N} u_i^2(y) . $$ {#eq:bdg-rss}
@eq:bdg-step and @eq:bdg-rss hold under three conditions. The inputs are independent, as before. The model is close to linear over a step of $\pm u(x_i)$ in each input: test it by also stepping down, and compare the two changes. If they differ by more than about 10 percent, use the higher terms of Chapter 6 or the simulation of Chapter 11. And each step is taken from the estimates of all the other inputs, not from the last step.

::: example ex:bdg-g-steps (The budget of g, one input at a time)
Find $g$ and $u_\mathrm{c}(g)$ for the pendulum of @fig:bdg-opening from the budget table of @sec:bdg-evaluating, a table of simulated readings.

*Estimate.* $4\pi^2 \times \qty{0.804}{m}/(\qty{1.8}{s})^2$ is near 9.80 m/s², and the factors add 0.65 percent. The length is uncertain by 5.8 mm in 804 mm, 0.7 percent, and $g$ is proportional to $L$, so $u_\mathrm{c}$ is near 0.07 m/s².

*Solve.* With all six estimates, @eq:bdg-pendulum-model gives $g = \qty{9.857140}{m/s^2}$. Each step of one input by $+u(x_i)$ gives a new value and a change:

| Input | Step $u(x_i)$ | $g$ after the step (m/s²) | Change $u_i(g)$ (m/s²) | Share |
| --- | --- | --- | --- | --- |
| $\ell$ | 0.500 mm | 9.863221 | +0.006081 | 0.7 % |
| $d$ | 5.774 mm | 9.927359 | +0.070218 | 97.8 % |
| $T$ | 0.1225 ms | 9.855799 | −0.001341 | 0.04 % |
| $\theta_0$ | 0.0058 rad | 9.858887 | +0.001747 | 0.06 % |
| $r_\mathrm{g}^2$ | 0.00052 m² | 9.865044 | +0.007904 | 1.2 % |
| $C_\mathrm{b}$ | 0.000303 | 9.860125 | +0.002985 | 0.2 % |

By @eq:bdg-rss, $u_\mathrm{c}(g) = \qty{0.0710}{m/s^2}$, a relative standard uncertainty of $7.2 \times 10^{-3}$. The share of each input is $u_i^2(g)/u_\mathrm{c}^2(g)$.

*Check.* Steps down give the same changes with the opposite sign, to within 5 percent for $\theta_0$ and within 0.01 percent for the rest, so the model is close to linear. The estimate, 0.07 m/s², agrees. The plain sum of the six changes, 0.090 m/s², would overstate $u_\mathrm{c}$ by 27 percent.
:::

@fig:bdg-one-at-a-time draws the six steps. The sign of each change says which way $g$ moves: up for a longer pendulum and down for a longer period. The signs do not matter for independent inputs, whose squares add, but Chapter 7 needs them when two inputs share an error.

::: figure fig:bdg-one-at-a-time {fig=f2-05-one-at-a-time width=1 interactive=one-at-a-time}
One input at a time, for the simulated pendulum of @fig:bdg-opening. Each row shows the change of $g$ when one input is raised by its standard uncertainty, as a bar from zero, in m/s². The bar of $d$ reaches +0.070; the bar of $T$ points the other way, to −0.0013; the rest lie below 0.008. In the moving figure, the reader steps one input at a time, and each change is written into the table.
:::

::: check chk:bdg-combining
1. Four independent inputs of a sum have $u$ = 0.2, 0.2, 0.4 and 0.4 mm. Find $u_\mathrm{c}$.
2. A model gives $y = 5.000$; a step of $+u(x_1)$ gives 5.030 and a step of $-u(x_1)$ gives 4.968. Is the model close to linear in $x_1$? What contribution do you take?
3. Why must each step of @eq:bdg-step start from the estimates of all the other inputs?
:::
