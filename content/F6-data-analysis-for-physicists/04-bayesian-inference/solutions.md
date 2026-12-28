---
title: Solutions
---

## Check yourself

::: answer chk:bay-ready
1. The electrons that pass are $0.95 \times 0.2 = 0.19$ of the candidates, and the pions that pass are $0.01 \times 0.8 = 0.008$. The fraction is $0.19/0.198 = 0.960$.
2. $P(12 \mid 10) = e^{-10}\, 10^{12}/12! = 0.0948$.
3. At $\mu = 12$. The interval holds the values where $\ln L$ lies within $\tfrac{1}{2}$ of its maximum (@eq:lik-half), from 8.86 to 15.81.
4. The weights are equal, so the mean is 5.3, with the uncertainty $0.2/\sqrt{2} = 0.14$.
:::

::: answer chk:bay-theorem
1. $p(\mu \mid 5) = \mu^5 e^{-\mu}/5!$, with the mean 6 and the mode 5.
2. $\mu^3 e^{-\mu} \cdot \mu^7 e^{-\mu} = \mu^{10} e^{-2\mu}$, the gamma density of shape 11 and rate 2, with the mean 5.5.
3. It does not depend on $\theta$. It scales the whole curve by one number, which only sets the area to 1.
:::

::: answer chk:bay-priors
1. 11, 10.5 and 10.
2. $\ln 10/\ln 1000 = 1/3$.
3. The weights are 11.1 and 6.25, so the posterior is Gaussian with the mean 10.22 and the width 0.24.
:::

::: answer chk:bay-grid
1. The width is $h = 0.2$, so the evidence is $4.0 \times 0.2 = 0.8$.
2. $100^5 = 10^{10}$ cells take $10^4$ s, nearly three hours.
3. The likelihood of many readings can be smaller than the smallest double, and its exponential would be zero in every cell. After the subtraction the top cell is $e^0 = 1$.
:::

## From likelihood to posterior

::: answer exr:bay-predict-check
(a) For 3 counts. (b) $1/\mu^2$, which is not flat. (c) $100^{20} = 10^{40}$.
:::

::: solution exr:bay-predict-check
(a) The extreme means differ by 1 for both counts. For 3 counts that is half the width 2 of the posterior; for 300 it is a seventeenth of the width 17.3. The prior matters when the data are few. (b) By @eq:prb-density-change a density flat in $\tau$ is proportional to $|\mathrm{d}\tau/\mathrm{d}\mu| = 1/\mu^2$ in $\mu$. It gives the posterior mean 11 for 12 counts, where the prior flat in $\mu$ gives 13. (c) $100^{20} = 10^{40}$ cells, far beyond any computer; Chapter 5 samples the posterior instead.
:::

::: answer exr:bay-signal
(a) $9.43 \times 10^{-4}$ and 0.114. (b) 0.0082. (c) 0.45. (d) The tail is a probability of the data, summed over counts not seen, given no signal; the question asks for a probability of no signal, given the data.
:::

::: solution exr:bay-signal
(a) $P(12 \mid 4.2) = e^{-4.2}\, 4.2^{12}/12! = 9.43 \times 10^{-4}$ and $P(12 \mid 12.2) = e^{-12.2}\, 12.2^{12}/12! = 0.114$. Their ratio is 0.00826.

(b) By @eq:prb-bayes with @eq:prb-total,
$$ P(\text{none} \mid 12) = \frac{0.5 \times 9.43 \times 10^{-4}}{0.5 \times 9.43 \times 10^{-4} + 0.5 \times 0.114} = 0.0082 . $$

(c) Give no signal the prior 0.99 and the signal 0.01. Then the numerator is $9.34 \times 10^{-4}$ and the second term $1.14 \times 10^{-3}$. Then $P(\text{none} \mid 12) = 0.45$. The same 12 events leave an unlikely signal nearly as probable as not.

(d) The tail 0.00137 is $P(k \ge 12 \mid \text{none})$. It is a probability of data, and it holds counts of 13 and more that were not seen. The probability of no signal needs a prior and an alternative hypothesis, and with them it ranges from 0.008 to 0.45 here. Mixing the two is the transposed conditional of @sec:prb-rules.
:::

::: answer exr:bay-gamma
(a) $k!/k! = 1$. (b) Mean $k + 1$, variance $k + 1$. (c) $\mu = k$. (d) $1/\sqrt{13} = 0.28$ standard deviations.
:::

::: solution exr:bay-gamma
(a) $\int_0^\infty \mu^k e^{-\mu}\,\mathrm{d}\mu/k! = k!/k! = 1$. (b) The mean is $\int_0^\infty \mu^{k+1} e^{-\mu}\,\mathrm{d}\mu/k! = (k+1)!/k! = k + 1$. The mean of $\mu^2$ is $(k+2)!/k! = (k+2)(k+1)$. The variance is $(k+2)(k+1) - (k+1)^2 = k + 1$. (c) The logarithm $k \ln \mu - \mu$ has the derivative $k/\mu - 1$, which is zero at $\mu = k$. (d) For $k = 12$ the mean 13 lies 1 above the mode 12, and the standard deviation is $\sqrt{13} = 3.61$, so the gap is 0.28 standard deviations.
:::

::: answer exr:bay-two-runs
(d) The gamma density of shape $k_1 + k_2 + 1$ and rate $t_1 + t_2$: the mean $(k_1 + k_2 + 1)/(t_1 + t_2)$ and the standard deviation $\sqrt{k_1 + k_2 + 1}/(t_1 + t_2)$.
:::

::: solution exr:bay-two-runs
(a) $L_1(\lambda) = (\lambda t_1)^{k_1} e^{-\lambda t_1}/k_1!$, and $L_2$ in the same way. (b) After the first run the posterior is proportional to $\lambda^{k_1} e^{-\lambda t_1}$. Times $L_2$ it becomes proportional to $\lambda^{k_1 + k_2} e^{-\lambda (t_1 + t_2)}$. (c) One run of $t_1 + t_2$ seconds with $k_1 + k_2$ counts has the likelihood $[\lambda(t_1 + t_2)]^{k_1 + k_2} e^{-\lambda(t_1 + t_2)}/(k_1 + k_2)!$. As a function of $\lambda$ it has the same shape, so the same posterior. (d) The posterior is the gamma density of shape $a = k_1 + k_2 + 1$ and rate $b = t_1 + t_2$, with the mean $a/b$ and the standard deviation $\sqrt{a}/b$, by @exr:bay-gamma with $\mu = b\lambda$.
:::

::: answer exr:bay-tau
(b) The mean 11 and the mode 10. (c) Each is the likelihood scaled to the area 1 over its own variable, which is why they differ.
:::

::: solution exr:bay-tau
(a) By @eq:prb-density-change, $p_\mu(\mu) = p_\tau(\tau)\,|\mathrm{d}\tau/\mathrm{d}\mu|$. With $p_\tau$ constant and $\tau = 1/\mu$, that is a constant times $1/\mu^2$. (b) The posterior is proportional to $\mu^{12} e^{-\mu}/\mu^2 = \mu^{10} e^{-\mu}$, whose area is $10!$. By @exr:bay-gamma with $k = 10$, the mean is 11 and the mode is 10. (c) Both. The prior flat in $\mu$ gives $L(\mu)$ itself, whose area over $\mu$ is 1. The prior flat in $\tau$ gives, as a density in $\tau$, the likelihood $L(1/\tau)$ times 132, the factor that makes its area 1. Turned back into $\mu$, that is $132\,\mu^{10} e^{-\mu}/12! = \mu^{10} e^{-\mu}/10!$. Scaling the likelihood to the area 1 gives a different posterior in each variable.
:::

## Priors

::: answer exr:bay-jeffreys
(a) $I(\mu) = 1/\mu$. (b) $\tau^{-3/2}$. (c) $\sqrt{I}$ changes with the variable as a density does.
:::

::: hint exr:bay-jeffreys
For (a), $I(\mu)$ is minus the mean of $\mathrm{d}^2 \ln L/\mathrm{d}\mu^2$, so take the mean over $k$ of the second derivative. For (b), differentiate $\ln L$ twice in $\tau$ with the chain rule. One term holds $\mathrm{d}\ln L/\mathrm{d}\mu = k/\mu - 1$, whose mean is zero. For (c), a density picks up the factor $|\mathrm{d}\mu/\mathrm{d}\tau|$ when the variable changes.
:::

::: solution exr:bay-jeffreys
(a) $\mathrm{d}^2 \ln L/\mathrm{d}\mu^2 = -k/\mu^2$. The mean of $k$ is $\mu$, so $I(\mu) = \mu/\mu^2 = 1/\mu$. (b) The score in $\tau$ is the score in $\mu$ times $\mathrm{d}\mu/\mathrm{d}\tau$, so $I$ picks up the square of that factor. With $\mu = 1/\tau$, $|\mathrm{d}\mu/\mathrm{d}\tau| = 1/\tau^2$, and $I(\tau) = \tau \cdot \tau^{-4} = 1/\tau^3$. The rule gives $\sqrt{I(\tau)} = \tau^{-3/2}$. (c) $\mu^{-1/2}\,|\mathrm{d}\mu/\mathrm{d}\tau| = \tau^{1/2}\,\tau^{-2} = \tau^{-3/2}$. Since $\sqrt{I(\tau)} = \sqrt{I(\mu)}\,|\mathrm{d}\mu/\mathrm{d}\tau|$, the square root of the information obeys the same rule as a density, @eq:prb-density-change. So the rule applied in $\tau$ gives the prior applied in $\mu$, carried over to $\tau$, and every question about the parameter gets the same answer.
:::

::: answer exr:bay-zero-levels
(a) 2.30 and 4.61. (b) 1.35 and 3.32. (c) 1.70 at 90 percent and 1.39 at 99 percent.
:::

::: solution exr:bay-zero-levels
(a) The flat posterior $e^{-\mu}$ leaves $e^{-\mu_\alpha}$ above the limit. Then $\mu_{90} = \ln 10 = 2.30$ and $\mu_{99} = \ln 100 = 4.61$. (b) The limit satisfies $\sqrt{2\mu} = 1.645$ or 2.576, so $\mu_{90} = 1.645^2/2 = 1.35$ and $\mu_{99} = 2.576^2/2 = 3.32$. (c) $2.30/1.35 = 1.70$ and $4.61/3.32 = 1.39$. The higher the level, the more the limit depends on the tail of the likelihood, which both priors share, and the less on the prior near zero.
:::

::: answer exr:bay-gauss-product
(a) $a = w_1 + w_2$ and $b = w_1 x_1 + w_2 x_2$. (d) The result with the smaller uncertainty.
:::

::: solution exr:bay-gauss-product
(a) The exponent is $-\tfrac{1}{2}[w_1(\theta - x_1)^2 + w_2(\theta - x_2)^2]$ with $w_i = 1/u_i^2$. Expanded, $a = w_1 + w_2$, $b = w_1 x_1 + w_2 x_2$ and $c = w_1 x_1^2 + w_2 x_2^2$. (b) $a\theta^2 - 2b\theta + c = a(\theta - b/a)^2 + c - b^2/a$. The last two terms do not depend on $\theta$, so they go into the normalisation. What is left is a Gaussian of mean $b/a$ and variance $1/a$. (c) $b/a = (w_1 x_1 + w_2 x_2)/(w_1 + w_2)$ and $1/u^2 = a = w_1 + w_2$, as in @eq:bay-gauss-product. (d) The result with the larger weight, the smaller uncertainty. It makes no difference which one is called the prior.
:::

::: answer exr:bay-h0-order
(a) $68.46 \pm 0.45$ again. (b) $\chi^2 = 23.9$ for one degree of freedom. (c) $68.5 \pm 2.2$; it hides the disagreement instead of resolving it.
:::

::: solution exr:bay-h0-order
(a) @eq:bay-gauss-product is symmetric in the two results, so the posterior is the same, $68.46 \pm 0.45$. (b) The terms are $(67.4 - 68.46)^2/0.5^2 = 4.5$ and $(73.04 - 68.46)^2/1.04^2 = 19.4$, so $\chi^2 = 23.9$. That is $4.9^2$, the square of the gap in standard deviations. (c) The Birge ratio is $\sqrt{23.9} = 4.89$, and the uncertainty becomes $0.45 \times 4.89 = 2.2$. The result $68.5 \pm 2.2$ admits that the two disagree, but it says nothing about why. If one of them has an error that it does not report, the combined value is wrong. The useful report gives both results and the size of their disagreement.
:::

## Posteriors on a grid

::: answer exr:bay-cells
(a) 13.0068, 12.99999 and 12.99999. (c) Its density is smooth and falls to zero at both ends of the range.
:::

::: solution exr:bay-cells
(a) The grid gives 13.0068 for 10 cells, and $13 - 1.0 \times 10^{-5}$ for 20 and $13 - 6.0 \times 10^{-6}$ for 40. (b) On $[0, 40]$ the mean is $\int_0^{40} \mu^{13} e^{-\mu}\,\mathrm{d}\mu/12!$ divided by $\int_0^{40} \mu^{12} e^{-\mu}\,\mathrm{d}\mu/12!$. The first is 13 times the area of the gamma density of shape 14 below 40. So the mean is 13 times the ratio of the areas of the shapes 14 and 13 below 40, which is $13 - 5.95 \times 10^{-6}$. More cells cannot reach 13, because the range stops at 40. (c) The midpoints sample a smooth density that dies away before the ends of the range, and the sum then converges fast. The posterior of Jeffreys is infinite at one end, and the first cell misses part of its area however small it is.
:::

::: answer exr:bay-sqrt
(b) The first term is $\ln p$ at $\mu = s^2$, and the second is $\ln |\mathrm{d}\mu/\mathrm{d}s|$. (c) In $s$ the density is smooth and finite.
:::

::: solution exr:bay-sqrt
(a) $\mu = s^2$, so $|\mathrm{d}\mu/\mathrm{d}s| = 2s$ and $p(s) = s^{-1} e^{-s^2}/\sqrt{\pi} \cdot 2s = 2e^{-s^2}/\sqrt{\pi}$. (b) `PoissonPost(0, JeffreysPrior)(s*s)` is $\ln$ of the likelihood times the prior at $\mu = s^2$. The term `math.Log(2*s)` is the logarithm of $|\mathrm{d}\mu/\mathrm{d}s|$, the factor of @eq:prb-density-change. (c) The density in $s$ is a half Gaussian, smooth and finite at $s = 0$. The midpoints sample it well, as in @exr:bay-cells. In $\mu$ the infinity at 0 puts much of the area into the first cell, where one midpoint cannot see it.
:::

::: answer exr:bay-cost
(a) About 12 minutes. (b) About $10^{16}$ years, nearly a million times the age of the universe. (c) A day buys only 3 cells per axis.
:::

::: solution exr:bay-cost
(a) $30^6 = 7.3 \times 10^8$ cells take 730 s, about 12 minutes. (b) $30^{20} = 3.5 \times 10^{29}$ cells take $3.5 \times 10^{23}$ s, or $1.1 \times 10^{16}$ years. That is $8 \times 10^5$ times the age of the universe. (c) A day is $8.6 \times 10^4$ s, enough for $8.6 \times 10^{10}$ cells. For 20 parameters that is $(8.6 \times 10^{10})^{1/20} = 3.5$ cells per axis. Three values of each parameter cannot show the shape of a posterior.
:::

::: answer exr:bay-offset
(b) $M = -19.200$ for $H_0 = 73$, and $M = -19.374$ for $H_0 = 67.4$. (c) By 0.17 magnitude.
:::

::: solution exr:bay-offset
(a) By @eq:bay-modulus, $m_i = M + 5 \log_{10} d_L + 25$. The distance of @eq:bay-dl is inversely proportional to $H_0$, so $d_L(z;\, H_0,\, q_0) = d_L(z;\, 70,\, q_0) \cdot 70/H_0$. Then $y_i = m_i - M_{70} = 5 \log_{10} d_L(z_i;\, 70,\, q_0) + 25 + M - M_{70} - 5 \log_{10}(H_0/70)$, which is @eq:bay-offset. (b) $M = M_{70} + \Delta + 5 \log_{10}(H_0/70)$. For $H_0 = 73$ that is $-19.3232 + 0.0317 + 0.0911 = -19.200$. For $H_0 = 67.4$ it is $-19.3232 + 0.0317 - 0.0822 = -19.374$. (c) By 0.17 magnitude, more than the scatter of one supernova. The diagram fixes only $\Delta$, and every pair of $M$ and $H_0$ with the same $\Delta$ fits it equally well. Only a distance measured another way, such as the Cepheids of a galaxy with a supernova, can fix $M$.
:::
