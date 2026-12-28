---
title: Solutions
---

## Check yourself

::: answer chk:prb-ready
1. $u(N) = \sqrt{400} = 20$.
2. $P(0) = e^{-2} = 0.135$.
3. 14 lies two standard deviations above the mean, so about 0.023 of the readings.
4. The mean of $M$ runs scatters about the exact mean by the standard deviation of one run divided by $\sqrt{M}$. A fixed tolerance would be too loose for many runs and would fail correct code for few.
:::

::: answer chk:prb-rules
1. $P(\text{not six}) = 1 - 1/6 = 5/6$.
2. $P(\text{fail}) = 1 - 0.104 = 0.896$, or $0.005 + 0.891$ from the leaves of @fig:prb-tree.
3. $P(\text{real} \mid \text{fail}) = 0.005/0.896 = 0.0056$.
:::

::: answer chk:prb-binomial
1. $0.9^2 = 0.81$.
2. $\binom{4}{2}\,0.5^2\,0.5^2 = 6/16 = 0.375$.
3. $3/50 = 0.06$.
:::

::: answer chk:prb-poisson
1. The Poisson distribution with the mean $1.5 + 2.5 = 4$, by @eq:prb-poisson-sum.
2. $b = 20 \times 10/40 = 5.0$ and $u(b) = \sqrt{20} \times 0.25 = 1.1$, so $b = 5.0 \pm 1.1$.
3. $1 - P(0) = 1 - e^{-1} = 0.632$.
:::

::: answer chk:prb-gaussian
1. $z = (34.5 - 25)/5 = 1.9$, so the tail is about 0.029. The Poisson tail is 0.034.
2. The Poisson distribution of a small mean leans to the right and has a longer tail on that side. The symmetric Gaussian falls as $e^{-z^2/2}$, faster than the Poisson tail.
3. About $10^8 \times 5.7 \times 10^{-7} = 57$.
:::

::: answer chk:prb-transform
1. The total energy is 125 GeV and the total momentum $(-5, 0, 0)$ GeV, so $m = \sqrt{125^2 - 5^2} = 124.9$ GeV.
2. $x = \sqrt{y}$ and $\mathrm{d}y/\mathrm{d}x = 2x$, so $f_y(y) = 1/(2\sqrt{y}) = 1$ at $y = 0.25$.
3. The Breit-Wigner has heavy tails, and a few far events pull the standard deviation up. The robust measure is not moved by them.
:::

::: answer chk:prb-lab
1. The order of the columns can differ from one file to another, as between the raw files and the extract. A name finds the right column in both, and a missing name gives an error.
2. Yes for 121.00 GeV, since `Count` includes its lower edge. No for 130.00 GeV, since it leaves out its upper edge.
3. $b = 18 \times 9/36 = 4.5$.
:::

## What a probability is

::: answer exr:prb-predict-check
(a) About once in 1600: $P(k \ge 7 \mid 1.4) = 0.00062$. (b) 0.81. (c) Not that it is 1: the inefficiency is below $3/20 = 0.15$ at 95 percent.
:::

::: solution exr:prb-predict-check
(a) The tail is computed in @sec:prb-poisson. Many people guess one in ten or one in a hundred, because 7 does not look far from 1.4. The Poisson probabilities fall by the factor $1.4/(k+1)$ from one count to the next, which is fast. (b) $0.95^4 = 0.81$ from @eq:prb-four: the loss of one lepton in twenty becomes one event in five. (c) @eq:prb-efficiency gives the uncertainty 0 for $k = n$, which cannot be right. The rule of three, @eq:prb-rule-of-three, bounds the inefficiency at $3/n$.
:::

::: answer exr:prb-dice
(a) and (b) $11/36 = 0.306$. (c) It counts the throw of two sixes twice.
:::

::: solution exr:prb-dice
(a) Each die gives a six with $1/6$, and both do with $1/36$ by the product rule for independent throws. The sum rule with its overlap gives $1/6 + 1/6 - 1/36 = 11/36$. (b) No six on either die has the probability $(5/6)^2 = 25/36$, so at least one six has $1 - 25/36 = 11/36$. (c) The statements "the first is a six" and "the second is a six" can both be true. Adding their probabilities counts the case of two sixes twice; $1/6 + 1/6 = 12/36$ is $1/36$ too large.
:::

::: answer exr:prb-base-rate
(a) 0.087. (b) A fake rate of 0.00095.
:::

::: solution exr:prb-base-rate
(a) Real and pass has $0.95 \times 0.001 = 0.00095$. Fake and pass has $0.01 \times 0.999 = 0.00999$. Bayes' theorem gives $0.00095/(0.00095 + 0.00999) = 0.087$. Eleven passing candidates in twelve are fakes. (b) Half the passing candidates are real when the two products are equal: $0.95 \times 0.001 = f \times 0.999$, so $f = 0.00095$. The fake rate must fall more than tenfold to keep up with a tenfold rarer signal.
:::

::: answer exr:prb-two-tags
(a) 0.9990. (b) The fake rate of the pair, $0.01^2$, which would rise.
:::

::: solution exr:prb-two-tags
(a) A real electron passes both with $0.95^2 = 0.9025$ and a fake with $0.01^2 = 0.0001$, if the tests are independent. Then $P(\text{real} \mid \text{both}) = 0.1 \times 0.9025/(0.1 \times 0.9025 + 0.9 \times 0.0001) = 0.09025/0.09034 = 0.9990$. (b) A fake that fools the calorimeter once, such as a pion that showers early, tends to fool it twice. Then the fakes that pass the first test pass the second far more often than 0.01. The rate for the pair lies between $0.01^2$ and 0.01, and the answer of (a) is too high. The efficiency $0.95^2$ is less in doubt, but it would rise for the same reason.
:::

## Efficiency and the binomial distribution

::: answer exr:prb-binomial-moments
(a) Both sides equal $n!/((k-1)!\,(n-k)!)$. (b) The sum is $n\varepsilon$ times a binomial sum over $n - 1$ trials, which is 1. (c) For $\varepsilon = 0.3$ it gives 0.6.
:::

::: solution exr:prb-binomial-moments
(a) $k \binom{n}{k} = k\,n!/(k!\,(n-k)!) = n!/((k-1)!\,(n-k)!)$, and $n \binom{n-1}{k-1} = n\,(n-1)!/((k-1)!\,(n-k)!)$ is the same. (b) The term $k = 0$ adds nothing. For $k \ge 1$,
$$ \sum_{k=1}^{n} n \binom{n-1}{k-1} \varepsilon^k (1 - \varepsilon)^{n-k} = n\varepsilon \sum_{j=0}^{n-1} \binom{n-1}{j} \varepsilon^j (1 - \varepsilon)^{n-1-j} = n\varepsilon , $$
with $j = k - 1$. The last sum is the binomial distribution of $n - 1$ trials summed over all its values, which is 1. (c) For $n = 2$ the values are $k = 0$, 1 and 2 with the probabilities $(1 - \varepsilon)^2$, $2\varepsilon(1 - \varepsilon)$ and $\varepsilon^2$. The mean is $2\varepsilon(1 - \varepsilon) + 2\varepsilon^2 = 2\varepsilon$. For $\varepsilon = 0.3$ it is 0.6.
:::

::: answer exr:prb-two-of-four
(a) 0.99952. (b) 0.9999. (c) A loss of any one of four objects kills the event.
:::

::: solution exr:prb-two-of-four
(a) By @eq:prb-binomial with $n = 4$, the cases $k = 2$, 3 and 4 have $6 \times 0.95^2 \times 0.05^2 = 0.01354$, $4 \times 0.95^3 \times 0.05 = 0.17148$ and $0.95^4 = 0.81451$. They add to 0.99952. (b) The trigger fails only if all four fail, with $0.1^4 = 0.0001$. So it fires with 0.9999. (c) A requirement of all four multiplies four efficiencies below 1, and each loss is fatal. A requirement of one gives four chances, and the inefficiencies multiply instead. So a trigger can be efficient with mediocre parts, while a full selection needs every part to be excellent.
:::

::: answer exr:prb-tag-probe-size
(a) 56 400. (b) 564 000. (c) The purity of the probes and the way they were chosen.
:::

::: solution exr:prb-tag-probe-size
(a) From @eq:prb-efficiency, $n = \varepsilon(1 - \varepsilon)/u^2 = 0.94 \times 0.06/0.001^2 = 56\,400$. (b) Each bin needs as many, so ten times as many in all, 564 000. (c) Some probes are not real muons, because a few pairs near the Z mass are background. And the probes chosen with a tag may differ from the muons of the analysis, in momentum or in how busy the event is. These effects do not shrink with $n$. They are systematic uncertainties, the subject of Chapter 8.
:::

::: answer exr:prb-rule-three
(a) 0.01. (b) 0.00994. (c) 3000 by the rule of three, 2995 exactly.
:::

::: solution exr:prb-rule-three
(a) $3/n = 3/300 = 0.01$. (b) $1 - 0.05^{1/300} = 1 - e^{\ln 0.05/300} = 1 - e^{-0.009986} = 0.00994$. The rule of three is close. (c) $3/n < 0.001$ needs $n > 3000$. Exactly, $(1 - 0.001)^n < 0.05$ needs $n > \ln 0.05/\ln 0.999 = 2994.2$, so 2995 events.
:::

## Counts on a background

::: answer exr:prb-poisson-limit
(a) The logarithm is $-\mu - \mu^2/(2n) - \cdots$, which tends to $-\mu$. (b) 0.1074 and 0.1351, against 0.1353. (c) The bar is $0.8^{10} = 0.1074$, the value for $n = 10$.
:::

::: solution exr:prb-poisson-limit
(a) $\ln (1 - \mu/n)^n = n \ln(1 - \mu/n) = n(-\mu/n - \mu^2/(2n^2) - \cdots) = -\mu - \mu^2/(2n) - \cdots$. Every term after the first falls with $n$, so the logarithm tends to $-\mu$ and the power to $e^{-\mu}$. (b) $0.8^{10} = 0.1074$ and $0.998^{1000} = 0.1351$, while $e^{-2} = 0.1353$. The error of the first is $e^{-2}$ times about $\mu^2/(2n) = 0.2$, as (a) predicts. (c) The binomial probability of no pass is $(1 - \varepsilon)^n$, which is $0.8^{10} = 0.1074$. The dot is $e^{-2} = 0.1353$. The gap, 0.028, is close to the largest in the panel; the bar at $k = 2$ stands 0.031 above its dot.
:::

::: answer exr:prb-single-bin
(a) $P(7 \mid 1.4) = 0.00052$ and $P(k \ge 7 \mid 1.4) = 0.00062$. (c) 0.023.
:::

::: solution exr:prb-single-bin
(a) $P(7 \mid 1.4) = 1.4^7 e^{-1.4}/7! = 0.00052$. The tail adds $P(8) = 0.00009$ and smaller terms, to 0.00062. (b) Any exact count is unlikely, even the most probable one; $P(1 \mid 1.4) = 0.35$. The question is whether a count this large or larger is rare, and only the tail answers it. (c) If the 37 bins are independent, none reaches the tail with $(1 - 0.00062)^{37} = 0.977$. So at least one does with 0.023, about one in 44. The bin of 7 is far less surprising once you admit that you would have noticed any bin.
:::

::: answer exr:prb-sum-poisson
(a) 0.00137, as for the pooled count. (b) 0.000090 and 0.00054. (c) The years and the final states differ in collisions and in efficiency.
:::

::: solution exr:prb-sum-poisson
(a) By @eq:prb-poisson-sum the sum of the six counts is Poisson with the mean $6 \times 0.7 = 4.2$, whatever the share. So the tail is 0.00137, as in @ex:prb-tail. (b) For one count, $P(k \ge 6 \mid 0.7) = 0.000090$. At least one of six reaches it with $1 - (1 - 0.000090)^6 = 0.00054$. The 6 events of two electrons and two muons in 2012 would stand out far more than the total, but that is an artefact of the share. (c) The open data of 2012 hold more collisions than those of 2011, so every final state expects more in 2012. And the final state with two electrons and two muons can be formed in twice as many ways as the others, so it expects about twice as many events, signal or background.
:::

::: answer exr:prb-excess
(a) The excess is not a count. (b) $u = \sqrt{12 + 1.12^2} = 3.6$. (c) The count of 12.
:::

::: solution exr:prb-excess
(a) The root rule of @eq:dis-sqrt-n holds for a count of events. The excess is a difference of two estimates, a count of 12 and a background estimated from 14 other events. Its scatter comes from both. (b) The variance of the count is about 12, and that of $b$ is $1.12^2 = 1.25$. They are independent, so the variances add, as in @eq:dis-net-rate: $u = \sqrt{12 + 1.25} = 3.6$. The excess is $7.8 \pm 3.6$. (c) The count of 12, with the variance 12 against 1.25. Wider sidebands would shrink the second term, but only more collisions shrink the first.
:::

::: answer exr:prb-sideband-choice
Open. A good answer prefers the main choice, symmetric and wide enough, and fixes the rule before it looks.
:::

::: solution exr:prb-sideband-choice
(a) A sideband should lie outside the reach of the signal, which is a few GeV for the resolution of this detector. It should be wide enough to hold many events, so that $\sqrt{N_\mathrm{sb}}$ is a small fraction. It should lie symmetric about the window, so that a background rising in a straight line is still estimated right. It should be close enough for the shape of the background to be nearly straight. (b) The narrow choice holds 3 events, so its $b$ is uncertain by more than half. The wide choice reaches 100 GeV, near the tail of the Z peak, which adds events that do not belong to the background under 125 GeV. The main choice, from 103 to 118 GeV and from 133 to 148 GeV, is symmetric, holds 14 events and stays clear of the Z. (c) For example: two sidebands of 15 GeV each, starting 3 GeV outside a window of three times the resolution, centred on the mass to be tested. The rule must come first. If it is chosen after the window is seen, the choice that makes the tail smallest is the one that tempts. The quoted tail is then too small, by a factor that nobody can compute.
:::

::: hint exr:prb-sideband-choice
Look at what each choice puts in its sidebands: how many events, and whether any of them belong to the Z peak below 100 GeV.
:::

## Gaussian noise and heavy tails

::: answer exr:prb-gauss-nine
(a) 0.0023 with the half count and 0.0013 without. (b) Factors of 2.3 and 3.9. (c) The larger mean makes the Poisson distribution more nearly symmetric.
:::

::: solution exr:prb-gauss-nine
(a) The standard deviation is $\sqrt{9} = 3$. With the half count, $z = (17.5 - 9)/3 = 2.83$, and $1 - \Phi(2.83) = 0.0023$. Without it, $z = (18 - 9)/3 = 3$, and the tail is 0.00135. (b) $0.0053/0.0023 = 2.3$ and $0.0053/0.00135 = 3.9$. (c) Here the count is 3 standard deviations out, against 3.8 for 12 on 4.2, and the mean is larger. The lean of the Poisson distribution falls as $1/\sqrt{\mu}$, so at $\mu = 9$ it is smaller than at 4.2, and the Gaussian is closer.
:::

::: answer exr:prb-largest-sample
(a) About 5.4. (b) They agree: 5.47 is where the largest of so many Gaussian samples should lie. (c) Lower: with a quarter as many independent samples it would be about 5.2.
:::

::: solution exr:prb-largest-sample
(a) Set the expected number beyond $\pm z$ to 1: $16\,711\,680 \times 2[1 - \Phi(z)] = 1$, so $1 - \Phi(z) = 3.0 \times 10^{-8}$. The tail of @sec:dis-gaussian is $2.9 \times 10^{-7}$ at 5 and falls fast beyond. Trying values gives $z = 5.42$. (b) The largest of $N$ Gaussian samples is near this $z$; its median is 5.48. So 5.47 is what Gaussian noise gives, and the sample of 5.32 at the time of GW150914 is unremarkable. Only the glitch at 11.7 is far beyond. (c) Fewer independent samples give fewer chances to reach a large value, so the expected largest is lower. With a quarter of the samples, $z = 5.17$. The answer moves by only a few tenths, because the tail falls so steeply.
:::

::: hint exr:prb-largest-sample
For (a), you want the $z$ at which the expected number of samples beyond it, $N \times 2[1 - \Phi(z)]$, equals 1. Try $z = 5$, where $2[1 - \Phi] = 5.7 \times 10^{-7}$, and then a little larger.
:::

## Quantities made from data

::: answer exr:prb-two-photons
(a) See the solution. (b) $\theta = 124^\circ$. (c) $180^\circ$: the photons must go back to back.
:::

::: solution exr:prb-two-photons
(a) For two particles, $m^2 = (E_1 + E_2)^2 - |\mathbf{p}_1 + \mathbf{p}_2|^2 = E_1^2 + E_2^2 + 2E_1E_2 - p_1^2 - p_2^2 - 2\,\mathbf{p}_1 \cdot \mathbf{p}_2$. For photons $p_1 = E_1$ and $p_2 = E_2$, and $\mathbf{p}_1 \cdot \mathbf{p}_2 = E_1E_2\cos\theta$. So $m^2 = 2E_1E_2(1 - \cos\theta)$. (b) $1 - \cos\theta = 125^2/(2 \times 100 \times 50) = 1.5625$, so $\cos\theta = -0.5625$ and $\theta = 124^\circ$. (c) $1 - \cos\theta = 125^2/(2 \times 62.5^2) = 2$, so $\cos\theta = -1$. For equal energies the angle cannot be smaller than $180^\circ$. That is the decay at rest.
:::

::: answer exr:prb-z-width
(a) 3.35 GeV and 2.49 GeV. (b) 3.13 GeV and 2.46 GeV. (c) The standard deviation, by 6 percent against 1 percent.
:::

::: solution exr:prb-z-width
(a) The 47 events have the mean 90.85 GeV, the standard deviation 3.35 GeV and the robust standard deviation 2.49 GeV. (b) The two farthest from the median are at 97.49 and 84.64 GeV. Without them the standard deviation is 3.13 GeV and the robust one 2.46 GeV. (c) The standard deviation fell by 6 percent and the robust measure by 1 percent. Two events of 47 moved the standard deviation that much. A Breit-Wigner peak always has such far events, so its standard deviation depends on the luck of a few, and on where the window is cut.
:::
