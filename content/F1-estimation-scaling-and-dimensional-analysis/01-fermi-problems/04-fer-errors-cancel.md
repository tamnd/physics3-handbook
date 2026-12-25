---
title: Why the errors partly cancel
---

The estimate of the tuners multiplied four guesses. If each guess can be wrong by its own factor, it seems that the answer can be wrong by the product of the four factors. The worst case is indeed that large. But the worst case needs every guess to be wrong in the same direction, and that is rare. Most of the time some guesses are too large and some are too small, and their errors partly cancel. This section puts a number on how much.

## The spread of a guess

Give each guess its value $x$, the geometric mean of the bounds $a$ and $b$, and measure its uncertainty on the log scale. The spread of the guess is
$$ s = \tfrac12 \ln\frac{b}{a} , $$ {#eq:fer-spread}
half the distance from $\ln a$ to $\ln b$. The **factor of uncertainty** of the guess is $f = \mathrm{e}^{s} = \sqrt{b/a}$. The true value lies between $x/f$ and $x f$, and in this chapter that range is one that you would bet two to one on.

The two-to-one bet is the link to statistics. Treat the error of the guess, $\ln(\text{true value}) - \ln x$, as a random variable with the mean zero and the standard deviation $s$. If it has a normal distribution, it lies within one standard deviation of zero with the probability 0.68, about two to one. So $s$ is the standard deviation of the guess on the log scale. The rules for standard deviations are in math3:P1, and this section uses two of them.

## The spread of a product

Take the logarithm of a product of $n$ factors, $N = x_1 x_2 \cdots x_n$:
$$ \ln N = \ln x_1 + \ln x_2 + \cdots + \ln x_n . $$ {#eq:fer-log-sum}
The logarithm turns the product into a sum (math3:N1, Chapter 16). A factor in the denominator enters with a minus sign, and a factor to the power $p$ enters as $p \ln x$. The errors of the guesses add in the same way.

The variance of a sum of random variables that are independent is the sum of their variances (math3:P1). So, if the errors of the guesses are independent,
$$ s_N = \sqrt{s_1^2 + s_2^2 + \cdots + s_n^2} , \qquad f_N = \mathrm{e}^{s_N} . $$ {#eq:fer-spread-sum}
The rule has three conditions. The errors of the guesses must be independent: no two guesses may share a cause of error. Each $s_i$ must be the standard deviation of its guess on the log scale, which is what an honest two-to-one range gives. And the factor of uncertainty $f_N$ is again a two-to-one range only if $\ln N$ has a distribution near the normal one. For a sum of three or more errors of similar size, that is close to true.

@fig:fer-log-sum shows the four factors of the tuners on the log scale. Each guess is a bar from $\ln a$ to $\ln b$. The bars add to the bar of the answer, but the spread of the answer is the root of the sum of the squares, not the sum.

::: figure fig:fer-log-sum {fig=f1-01-log-sum width=1}
The four factors of @ex:fer-tuners on the log scale. Each bar runs from the logarithm of the lower bound to that of the upper bound, with a dot at the geometric mean. The bottom bars show the answer: the outer bar is the worst case, the sum of the half lengths, and the inner bar is the root of the sum of their squares.
:::

::: example ex:fer-tuner-spread (The uncertainty of the tuners)
Find the factor of uncertainty of the estimate $N = 157$ of @ex:fer-tuners.

*Spreads.* The bounds of the factors were $1/3$ and $1/2$ for $h$, $1/30$ and $1/10$ for $q$, $0.25$ and $1$ for $t$, and $500$ and $1000$ for $k$. By @eq:fer-spread,
$$ s_h = \tfrac12 \ln 1.5 = 0.203, \quad s_q = \tfrac12 \ln 3 = 0.549, \quad s_t = \tfrac12 \ln 4 = 0.693, \quad s_k = \tfrac12 \ln 2 = 0.347 . $$
The population is known, so it adds no spread. The factor $k$ is in the denominator, but its spread adds in the same way.

*Sum.* By @eq:fer-spread-sum,
$$ s_N = \sqrt{s_h^2 + s_q^2 + s_t^2 + s_k^2} = 0.971 , $$
and the factor of uncertainty is
$$ f_N = \mathrm{e}^{s_N} = 2.64 . $$
*Range.* The number of tuners lies between $157/2.64 = 59$ and $157 \times 2.64 = 414$, with odds of two to one. The worst case, with each guess at its worst bound, is the factor $\mathrm{e}^{s_h + s_q + s_t + s_k} = 6.0$.
:::

The rule says which factor to improve. The spread of the tunings of a piano, $s_t = 0.693$, gives half of the variance of the answer by itself: $0.693^2 = 0.480$ of the total $0.971^2 = 0.943$. A better guess of $h$, the factor with the smallest spread, would hardly change the answer. Work on the leaf with the largest spread first.

## Many factors

The cancellation grows with the number of factors. Take $n$ factors, each with the factor of uncertainty 3, so $s = \ln 3$ for each. The worst case is $3^{n}$. The rule of @eq:fer-spread-sum gives $s_N = \sqrt{n} \ln 3$, so
$$ f_N = 3^{\sqrt{n}} . $$ {#eq:fer-n-factors}
For five factors the worst case is $3^{5} = 243$, but the factor of uncertainty is $3^{\sqrt 5} = 11.7$, about 12. @fig:fer-spread-vs-n compares the two as $n$ grows. The spread of the answer grows with $n$, but much more slowly than the worst case.

::: figure fig:fer-spread-vs-n {fig=f1-01-spread-vs-n width=0.8 interactive=fer-cancel}
The factor of uncertainty of a product of $n$ factors, each uncertain by a factor of 3, on a log axis. The upper curve is the worst case, $3^{n}$. The lower curve is the factor for independent errors, $3^{\sqrt n}$. At five factors they are 243 and 12.
:::

You can see the rule at work in a simulation. Draw each of the four guesses of the tuners at random, with the logarithm of each normal around the value and with its own spread, and compute $N$. Do this ten thousand times. @fig:fer-monte-carlo shows the results. About two thirds of them lie between 59 and 414, as the rule says. Only about one run in 15 lies outside the worst case. That can happen because each range is a two-to-one range: a single draw falls outside its own bounds about one time in three. This is a simulation on a computer, not a count of tuners.

::: figure fig:fer-monte-carlo {fig=f1-01-monte-carlo width=0.8}
A simulation of the estimate of the tuners: 10 000 runs, each with the four guesses drawn at random. The histogram is of the number of tuners, on a log axis. The shaded band is the range 59 to 414 from @eq:fer-spread-sum, and the dashed lines are the worst case. The data are simulated.
:::

This is why the method works. A single factor guessed from nothing is hard. A product of five factors, each good to a factor of 3, is good to a factor of about 12, not 243. And when one factor in the chain is wrong by a large amount, the others do not hide it: the error goes to the answer by the same factor, as @sec:fer-first-estimate said.

## A shared error

The rule of @eq:fer-spread-sum needs independent errors. Two guesses that share a cause of error do not cancel. Take a square room whose side $L$ you guess once. The floor area is $L \times L$. Its two factors are the same guess, so when one is too large, so is the other. The spread of $L^2$ is $2 s_L$, not $\sqrt{2}\, s_L$.

For errors that are not independent, the variance of a sum has one more term for each pair, the covariance (math3:P1):
$$ s_N^2 = \sum_i s_i^2 + 2 \sum_{i < j} \rho_{ij}\, s_i s_j . $$ {#eq:fer-spread-cov}
Here $\rho_{ij}$ is the correlation of the errors of the guesses $i$ and $j$, from $-1$ to $1$. For independent guesses $\rho_{ij} = 0$, and the rule becomes @eq:fer-spread-sum. For one guess used twice, $\rho = 1$, and the two terms add as $(s_i + s_j)^2$.

Take two factors, each uncertain by a factor of 3. If they are independent, the product is uncertain by $3^{\sqrt 2} = 4.7$. If they share their error, with $\rho = 1$, it is uncertain by $3^{2} = 9$. @fig:fer-shared-error shows the two cases. A shared error can also cancel. If the same guess is in the numerator and in the denominator, with $\rho = 1$ but with opposite signs in @eq:fer-log-sum, its error drops out of the answer.

::: figure fig:fer-shared-error {fig=f1-01-shared-error width=1 interactive=fer-shared-error}
The error of two guesses, each uncertain by a factor of 3, on the log scale, in 400 simulated pairs. (a) Independent errors: the points fill a round cloud, and the error of the product, along the diagonal, has the spread $\sqrt 2\, s$. (b) A shared error, $\rho = 1$: the points lie on a line, and the spread of the product is $2 s$. The data are simulated.
:::

Tree B of @ex:fer-city-water is a case of a shared error. The area of a pipe is $\pi d^2/4$, so the guess of $d$ enters twice, with $\rho = 1$. The spreads of the three guesses are $s_n = \tfrac12 \ln 4 = 0.693$, $s_d = \tfrac12 \ln 2 = 0.347$ and $s_v = \tfrac12 \ln 3 = 0.549$. With $d$ counted twice,
$$ s_B = \sqrt{s_n^2 + (2 s_d)^2 + s_v^2} = 1.12 , $$
and tree B is uncertain by a factor of $\mathrm{e}^{s_B} = 3.1$. Tree A has the spreads $\tfrac12 \ln 3$ and $\tfrac12 \ln 2$, and is uncertain by a factor of 1.9. So tree A is the better estimate, and the agreement of the two trees within a factor of 1.3 is well inside the uncertainty of each.

::: estimate est:fer-sand (The grains of sand on a beach)
How many grains of sand are on a beach $L = \qty{1}{km}$ long? The beach is 20 to 100 m wide and the layer of sand is 1 to 5 m thick, so
$$ W = \sqrt{\qty{20}{m} \times \qty{100}{m}} = \qty{44.7}{m}, \qquad H = \sqrt{\qty{1}{m} \times \qty{5}{m}} = \qty{2.24}{m} . $$
A grain is 0.2 to 1 mm across, with the geometric mean $d = \sqrt{\qty{0.2}{mm} \times \qty{1}{mm}} = \qty{0.447}{mm}$. Treat each grain as a small cube of side $d$. The gaps between the grains and the round shape of a grain change the answer by less than a factor of 2. The beach holds
$$ N = \frac{L W H}{d^3} = 1.1 \times 10^{15} $$
grains. Each of the three guesses has the spread $s = \tfrac12 \ln 5 = 0.805$, and the guess of $d$ enters three times, with $\rho = 1$. By @eq:fer-spread-cov,
$$ s_N = \sqrt{2 s^2 + (3 s)^2} = 2.67 , $$
and the factor of uncertainty is $\mathrm{e}^{s_N} = 14$. The size of a grain gives 9 of the 11 parts of the variance. To improve the estimate, measure a grain, not the beach.
:::

When you draw a tree, look for leaves that share a cause. The two lengths of a room that you guess from the same memory are such a pair. So are the number of homes and the people in a home, if you guess both from the same picture of a town. Such pairs have a positive $\rho$. Either combine them into one leaf with its own bounds, or use @eq:fer-spread-cov.

::: check chk:fer-errors-cancel
1. A factor lies between 20 and 80. Find its value, its spread $s$ and its factor of uncertainty.
2. An estimate multiplies three independent factors, uncertain by factors of 2, 2 and 4. Find the factor of uncertainty of the product, and the worst case.
3. The volume of a cube is $L^3$, with $L$ uncertain by a factor of 1.5. By what factor is the volume uncertain? Why is it not $1.5^{\sqrt 3}$?
:::
