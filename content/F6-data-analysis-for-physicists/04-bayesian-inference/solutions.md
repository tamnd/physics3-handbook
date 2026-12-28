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

::: answer chk:bay-marginal
1. $0.3 \sqrt{1 - 0.6^2} = 0.3 \times 0.8 = 0.24$.
2. The slice holds $q_0$ at one value. The marginal lets $q_0$ range over its posterior, and the correlation of 0.835 turns that range into a spread of $\Delta$. They are the same when the correlation is zero.
3. At $\ln 4 = 1.386$, since the logarithm keeps the order of the values.
:::

::: answer chk:bay-intervals
1. The central interval runs from $-\ln 0.95 = 0.051$ to $\ln 20 = 3.00$. The interval of highest density runs from 0 to $\ln 10 = 2.30$, since the density is largest at 0.
2. With a flat prior the posterior is the likelihood scaled to the area 1. Ends at the same height of the density are ends at the same likelihood. The likelihood interval is the one whose ends lie $\tfrac{1}{2}$ below the top in $\ln L$, and it holds 68.0 percent.
3. The classical limit needs $e^{-(s + 4.2)} = 0.05$, so $s = -1.20$, and no signal $s \ge 0$ is left. The flat prior gives 3.00, the same as with no background.
:::

::: answer chk:bay-hubble
1. $70 \times 10^{(-19.253 + 19.3232 - 0.0317)/5} = 70 \times 10^{0.0077} = 71.25$ km/s/Mpc.
2. About 0.52: the part from $M$ falls from 0.89 to 0.44, and $\sqrt{0.44^2 + 0.27^2} = 0.52$.
3. SH0ES uses the same $M$. A change of $M$ moves both values of $H_0$ by the same factor, and leaves the gap between them as it was.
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

## Marginalisation

::: answer exr:bay-gauss-slice
(c) By $r \sigma_\Delta \times 0.101/\sigma_{q_0} = 0.0259$, to 0.0058. The grid gives 0.0052.
:::

::: solution exr:bay-gauss-slice
(a) The terms in $x$ are $x^2/\sigma_x^2 - 2rxy_0/(\sigma_x \sigma_y) = (x - r\sigma_x y_0/\sigma_y)^2/\sigma_x^2 - r^2 y_0^2/\sigma_y^2$. The last term does not depend on $x$. So the slice is proportional to $\exp[-(x - r\sigma_x y_0/\sigma_y)^2/(2\sigma_x^2(1 - r^2))]$, a Gaussian of mean $r\sigma_x y_0/\sigma_y$ and standard deviation $\sigma_x\sqrt{1 - r^2}$.

(b) In the same way the bracket is $(y - r\sigma_y x/\sigma_x)^2/\sigma_y^2 + (1 - r^2)x^2/\sigma_x^2$. The integral of $\exp[-(y - r\sigma_y x/\sigma_x)^2/(2\sigma_y^2(1 - r^2))]$ over $y$ is $\sigma_y\sqrt{2\pi(1 - r^2)}$, the same for every $x$. What is left is $\exp(-x^2/2\sigma_x^2)$, a Gaussian of standard deviation $\sigma_x$.

(c) The slope is $r\sigma_\Delta/\sigma_{q_0} = 0.835 \times 0.0082/0.0267 = 0.256$. A step of $-0.101$ in $q_0$ moves the mean by $-0.0259$, from 0.0317 to 0.0058. The grid gives 0.0052. The two agree to 0.0006, less than a seventh of the width of the slice, because the posterior is close to a Gaussian.
:::

::: answer exr:bay-log-centres
(b) $\lambda = \ln 13$, so $\mu = 13$. (c) The logarithm keeps the order of the values. (d) $e^{2.5260} = 12.50$. In $\lambda$ the order is 12.50, 12.668 and 13 for the mean, the median and the mode. In $\mu$ it is 12, 12.668 and 13 for the mode, the median and the mean.
:::

::: solution exr:bay-log-centres
(a) With $\mu = e^\lambda$, $|\mathrm{d}\mu/\mathrm{d}\lambda| = e^\lambda$. The density $\mu^{12} e^{-\mu}/12!$ becomes $e^{12\lambda} \exp(-e^\lambda)\, e^\lambda/12! = e^{13\lambda}\exp(-e^\lambda)/12!$. (b) Its logarithm $13\lambda - e^\lambda$ has the derivative $13 - e^\lambda$, zero at $\lambda = \ln 13$. That is $\mu = 13$, the mean in $\mu$ and not its mode. (c) The posterior holds one half below $\mu = 12.668$. The values of $\lambda$ below $\ln 12.668$ are exactly those values of $\mu$, so they hold the same half. (d) The mean of $\lambda$ gives $\mu = e^{2.5260} = 12.50$. The mode and the mean change places, and the median stays in the middle. The mean of $\ln \mu$ is not the logarithm of the mean of $\mu$.
:::

::: answer exr:bay-slices
(a) $\Delta = 0.0442$ and $H_0 = 70.84$ at $q_0 = -0.40$; $\Delta = 0.0185$ and $H_0 = 71.69$ at $q_0 = -0.50$. (b) 0.257, against 0.256. (c) $0.257 \times 0.0267 = 0.0069$, and $\sqrt{0.0069^2 + 0.0045^2} = 0.0082$, the width of the marginal.
:::

::: solution exr:bay-slices
(a) The slices are `Posterior(func(x float64) float64 { return LogLikeSN(sn)(x, q0) }, -0.1, 0.2, 3000)` for the two values of $q_0$. Their means are 0.0442 and 0.0185, and @eq:bay-h0 turns them into 70.84 and 71.69. The test `TestExercises` checks the four numbers. (b) $(0.0442 - 0.0185)/0.10 = 0.257$, and $r\sigma_\Delta/\sigma_{q_0} = 0.835 \times 0.0082/0.0267 = 0.256$. (c) $q_0$ ranges over its posterior with the width 0.0267, and the mean of the slice follows it with the slope 0.257. That adds a spread of 0.0069 to the width 0.0045 of each slice. In quadrature the two make 0.0082. For a Gaussian this is exact: $\sigma_\Delta^2 (1 - r^2) + r^2 \sigma_\Delta^2 = \sigma_\Delta^2$.
:::

## Credible intervals

::: answer exr:bay-three-intervals
(a) The central interval runs from 1.09 to 8.77, and the interval of highest density from 0.71 to 7.95. (b) 7.68 and 7.24. (c) Only the interval of highest density.
:::

::: solution exr:bay-three-intervals
(a) On a grid from 0 to 40, `Quantile(0.025)` and `Quantile(0.975)` give 1.090 and 8.767, and `HPD(0.95)` gives 0.712 to 7.948. (b) The interval of highest density is 0.44 shorter, since the skewed posterior has more probability near its peak at 3. (c) $\mu = 1$ lies inside the interval of highest density and outside the central one. Both hold 95 percent, yet one keeps the theory and the other rejects it. An interval is not a test, and a report that uses one to judge a theory must say which interval it is. Chapter 10 compares models directly.
:::

::: answer exr:bay-signal-prior
(b) 2.53 for $b = 1$, and 2.78 for $b = 4.2$. (c) For $b = 0$ the posterior is the one of Jeffreys. (d) Toward 3.00, the limit of the flat prior.
:::

::: hint exr:bay-signal-prior
For 0 counts the likelihood is $e^{-(s + b)}$, and $e^{-b}$ is a constant. On a grid the logarithm of the posterior is `-s - 0.5*math.Log(s+b)`. For (d), compare $1/\sqrt{s + b}$ at $s = 0$ and at $s = 3$ when $b = 100$.
:::

::: solution exr:bay-signal-prior
(a) The posterior is proportional to $e^{-s}/\sqrt{s + b}$ for $s \ge 0$. The prior holds $b$, so the posterior does too, unlike the flat prior of @sec:bay-intervals. (b) On a grid of 400 000 cells from 0 to 40, the 95 percent point is 2.532 for $b = 1$ and 2.776 for $b = 4.2$. The test `TestExercises` checks both. (c) For $b = 0$ the posterior is $s^{-1/2} e^{-s}$, the posterior of Jeffreys of @ex:bay-zero, with the limit $1.960^2/2 = 1.92$. (d) For a large $b$ the prior hardly changes where $e^{-s}$ is not small. At $b = 100$ it falls by only 1.5 percent from $s = 0$ to $s = 3$. The posterior then tends to $e^{-s}$, and the limit to $\ln 20 = 3.00$. The limit grows from 1.92 toward 3.00 as the background grows: the result depends on the background through the prior, though 0 counts carry no news about it.
:::

::: answer exr:bay-one-count
(a) 3.51. (b) $\mu = 4.744$, so $s < 0.54$. (c) Credible 3.00, 3.51 and 4.14 for 0, 1 and 2 counts; classical none, 0.54 and 2.10.
:::

::: solution exr:bay-one-count
(a) For $n = 1$ the probability above $s$ is $(1 + s + 4.2)e^{-(s + 4.2)}/[(1 + 4.2)e^{-4.2}] = (5.2 + s)e^{-s}/5.2$. It is 0.05 at $s = 3.51$. A grid of 60 000 cells from 0 to 60 gives 3.512. (b) $P(k \le 1 \mid \mu) = (1 + \mu)e^{-\mu} = 0.05$ at $\mu = 4.744$. Less the background, $s < 0.544$. (c) Both limits grow with the count, but the classical one grows from below zero. For 1 count it is less than a sixth of the credible one, and it would exclude a signal of 1 that the counter could easily have missed.
:::

## The lab

::: answer exr:bay-hubble-prior
(c) By $-0.93^2/71.27 = -0.012$, to 71.258.
:::

::: solution exr:bay-hubble-prior
(a) A density flat in $\ln H_0$ is proportional to $1/H_0$ in $H_0$, by @eq:prb-density-change. The posterior is the likelihood times the prior, so it is the old posterior times $1/H_0$, normalised again. (b) The new mean is the old mean of $H_0 \times (1/H_0)$ over the old mean of $1/H_0$, so it is $1/\langle 1/H_0 \rangle$. Expand $1/H_0$ about $\bar H$ to second order: $\langle 1/H_0 \rangle \approx (1 + \sigma^2/\bar H^2)/\bar H$. Then the new mean is about $\bar H(1 - \sigma^2/\bar H^2) = \bar H - \sigma^2/\bar H$. (c) $0.93^2/71.27 = 0.012$, so the mean moves from 71.270 to 71.258. The test finds 71.258 on the grid. The prior moves the result by less than a seventieth of its uncertainty, so here the data decide.
:::

::: answer exr:bay-hubble-fifty
(a) $\Delta = 0.0281 \pm 0.0174$. (b) $H_0 = 71.39 \pm 1.06$. (c) 0.57 from the supernovae and 0.89 from $M$. (d) $\Delta = 0.0251$, which moves $H_0$ up by 0.10; this matters little.
:::

::: hint exr:bay-hubble-fifty
Read all the supernovae with `ReadSN(extract, 2)`, sort them by redshift, and keep the first 50. Two supernovae share the redshift 0.03117, so a cut at a fixed redshift keeps 51. The part of the uncertainty from the supernovae is $H_0 \ln 10/5$ times the width of $\Delta$.
:::

::: solution exr:bay-hubble-fifty
(a) The 50 supernovae with the lowest redshifts reach $z = 0.0312$. On a grid from $-0.3$ to 0.4 with $q_0 = -0.449$, $\Delta = 0.0281 \pm 0.0174$. The width is 3.9 times that of the slice from 955 supernovae. (b) `PostH0` on 2000 cells from 50 to 95 gives $71.39 \pm 1.06$. (c) The factor $H_0 \ln 10/5$ is 32.9 km/s/Mpc per magnitude. The supernovae give $32.9 \times 0.0174 = 0.57$ and $M$ gives $32.9 \times 0.027 = 0.89$. In quadrature they make 1.06. In the lab the supernovae gave only 0.27, so with 50 supernovae they matter, but $M$ still sets most of the uncertainty. (d) With $q_0 = -0.55$, $\Delta = 0.0251$ and $H_0$ moves up by 0.10, less than a fifth of the part from the supernovae. Below $z = 0.031$ the term $(1 - q_0)z/2$ of @eq:bay-dl changes the distance by at most $0.101 \times 0.0312/2 = 0.16$ percent, which is 0.0034 magnitude. So the nearby supernovae give $H_0$ almost without the model of the expansion. The test `TestExercises` checks these numbers.
:::

::: answer exr:bay-update
(a) The gamma density of shape 45 and rate 9: $5.00 \pm 0.745$, with $w = 4/9$. (b) Shape 138 and rate 24: $5.75 \pm 0.49$, with $w = 1/6$. (c) Shape 123 and rate 20: $6.15 \pm 0.555$. (d) 16 counts in 4 intervals, started from the prior flat in $\ln \mu$.
:::

::: solution exr:bay-update
(a) The 5 counts add up to 29. `GammaUpdate(16, 4, UpdateCounts[:5])` gives the shape $16 + 29 = 45$ and the rate $4 + 5 = 9$. The mean is $45/9 = 5.00$ and the standard deviation $\sqrt{45}/9 = 0.745$. By @eq:bay-gamma-update, $w = 4/9$, and $\tfrac{4}{9} \times 4 + \tfrac{5}{9} \times 5.8 = 5.00$. (b) The 20 counts add up to 122: shape 138, rate 24, mean 5.75 and standard deviation $\sqrt{138}/24 = 0.49$. Now $w = 4/24 = 1/6$. (c) $1 + 122 = 123$ and $0 + 20 = 20$, so $6.15 \pm 0.555$. The flat prior gives the mean count plus $1/20$, and the gamma prior pulls it 0.40 lower, toward 4. (d) The prior flat in $\ln \mu$ is the gamma density of shape 0 and rate 0. Adding 16 counts in 4 intervals gives the shape 16 and the rate 4. So the prior acts like 4 earlier intervals with a mean count of 4. After 20 new intervals the data outweigh it five to one.
:::
