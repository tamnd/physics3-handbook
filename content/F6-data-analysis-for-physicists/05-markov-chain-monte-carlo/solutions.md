---
title: Solutions
---

## Check yourself

::: answer chk:mcm-ready
1. The mean is 13 and the standard deviation $\sqrt{13} = 3.61$.
2. $100^6 = 10^{12}$ cells take $10^6$ s, about 12 days.
3. $\sqrt{1 - 0.9^2} = 0.436$, by @eq:bay-slice.
4. $u = \sqrt{z}$ and $\mathrm{d}u/\mathrm{d}z = 1/(2\sqrt{z})$, so the density is $1/(2\sqrt{z})$ for $1 \le z \le 4$.
:::

::: answer chk:mcm-metropolis-hastings
1. $e^{-4.0 + 3.2} = e^{-0.8} = 0.449$.
2. It uses only the ratio of the posterior at two points, and the evidence divides both and cancels.
3. The move is proposed half the time and accepted with the probability $\min(1, 0.2/0.3) = 2/3$, so $P_{23} = 1/3$.
:::

::: answer chk:mcm-tuning
1. $(2/\pi) \arctan 1 = 0.5$.
2. $2.38/\sqrt{50} = 0.337$ times $\sigma_i$ in coordinate $i$. The rate should be close to 0.234; panel (b) of @fig:mcm-accept gives about 0.24 for $d = 50$.
3. At least the first 300 points, and for safety more, say the first 1000. The level near $-2$ suggests about 4 parameters, since a Gaussian posterior of $d$ parameters lies on average $d/2$ below its peak.
:::

::: answer chk:mcm-ensemble
1. $y = (0, 0) + 2\,[(1, 1) - (0, 0)] = (2, 2)$. The factor lies between $\tfrac12$ and 2.
2. $\min(1, 2^2 \times 0.3) = \min(1, 1.2) = 1$: it is always accepted.
3. Every proposal lies on a line through two walkers. Walkers on one line stay on it for good, and the rest of the space is never sampled.
:::

## The Metropolis-Hastings algorithm

::: answer exr:mcm-predict-check
(a) The chain that accepts 21.4 percent, by a factor of 36. (b) No. (c) It stops growing, near 0.02. A step long along the valley and short across it.
:::

::: solution exr:mcm-predict-check
(a) The table of @sec:mcm-tuning gives the mean squared jumps $1.55 \times 10^{-5}$ and $4.3 \times 10^{-7}$ for $\Delta$, a factor of 36. A high acceptance rate means short steps, not fast progress. (b) No. At step 50 the log of the posterior lies 160 and 79 below its value at the mean of the grid. The points of the burn-in record the path from the start. (c) The jump is 0.0199 at 0.4 and 0.0205 at 1. A longer step along the axes leaves the valley and is refused. The valley needs steps that are long along its length and short across it. The lines between the walkers of the ensemble give such steps.
:::

::: answer exr:mcm-first-steps
(a) 0.92. (b) 0.46. (c) 8.004 again. (d) It refuses it and repeats its point.
:::

::: solution exr:mcm-first-steps
(a) The ratio is $(10.658/12)^{12} e^{12 - 10.658} = e^{-1.423 + 1.342} = e^{-0.081} = 0.922$. (b) The ratio is $(8.004/10.658)^{12} e^{10.658 - 8.004} = e^{-3.437 + 2.654} = e^{-0.783} = 0.457$. (c) A refused step repeats the old point, so the third point is 8.004. The test checks that the second and third points are equal. (d) The log of the posterior is $-\infty$ there, so $\ln u < -\infty$ fails for every $u$, and the chain stays where it is. A negative mean has zero posterior.
:::

::: answer exr:mcm-repeat
(a) $1/a(\theta)$. (b) The chain's time at a point is its number of visits times $1/a$. (c) The mean moves up, to 13.14: steps from small $\mu$ often land below zero.
:::

::: solution exr:mcm-repeat
(a) At each step the chain leaves $\theta$ with the probability $a(\theta)$. The number of steps it spends there is geometric, with the mean $1/a(\theta)$.

(b) Let the distinct points near $\theta$ have the density $f(\theta)$. Each of them is counted $1/a(\theta)$ times on average, so the chain spends a fraction proportional to $f(\theta)/a(\theta)$ of its steps there. That fraction is $p(\theta)$, so $f(\theta) \propto p(\theta)\, a(\theta)$.

(c) The rate $a$ grows with $\mu$, so the distinct points give more weight to large $\mu$ than $p$ does, and the mean moves up. An integral of $p\, a$ on a fine grid gives the mean 13.14 and the standard deviation 3.58, against 13 and 3.61. From $\mu = 6$ a step of width 4 lands below zero with the probability 0.07, and those steps are always refused. Steps toward smaller $\mu$ also lead downhill more steeply on the low side of the peak.
:::

::: answer exr:mcm-two-state
(a) $P_{11} = 4/7$, $P_{12} = 3/7$, $P_{21} = 1$, $P_{22} = 0$. (b) $-3/7 = -0.429$. (c) $P$ swaps the states; the target is stationary, but the chain alternates and never reaches it.
:::

::: solution exr:mcm-two-state
(a) A move from 1 to 2 is always proposed and accepted with the probability $\min(1, 0.3/0.7) = 3/7$. A move from 2 to 1 is always accepted. So
$$ P = \begin{pmatrix} 4/7 & 3/7 \\ 1 & 0 \end{pmatrix} . $$
The flows are $0.7 \times 3/7 = 0.3$ and $0.3 \times 1 = 0.3$, equal.

(b) Let $f$ be the probability of state 1. One step later it is $f' = f(1 - P_{12}) + (1 - f) P_{21}$. The target obeys the same equation, $\pi_1 = \pi_1(1 - P_{12}) + \pi_2 P_{21}$. Subtract: $f' - \pi_1 = (f - \pi_1)(1 - P_{12} - P_{21})$. The factor is $1 - 3/7 - 1 = -3/7$. The difference changes sign and shrinks by 0.429 at each step, so after 10 steps it is $2 \times 10^{-4}$ of the start.

(c) For $\pi = (0.5, 0.5)$ every move is accepted, and $P = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$. The chain goes 1, 2, 1, 2 and so on. The target is stationary, since $(0.5, 0.5)\,P = (0.5, 0.5)$. But the factor of (b) is $-1$, and a chain from state 1 never forgets its start. This is the periodic chain that @sec:mcm-metropolis-hastings excludes. Its time average is still $(0.5, 0.5)$.
:::

::: answer exr:mcm-hastings-factor
(a) $q(\mu' \mid \mu) = \exp[-(\ln \mu' - \ln \mu)^2/2s^2]/(\sqrt{2\pi}\, s\, \mu')$. (d) 12.
:::

::: solution exr:mcm-hastings-factor
(a) The variable $w = \ln \mu'$ has the Gaussian density $G(w) = \exp[-(w - \ln \mu)^2/2s^2]/(\sqrt{2\pi}\, s)$. With $\mathrm{d}w/\mathrm{d}\mu' = 1/\mu'$, @eq:prb-density-change gives $q(\mu' \mid \mu) = G/\mu'$.

(b) The Gaussian depends only on $(\ln \mu' - \ln \mu)^2$, the same for both directions. So the ratio is $(G/\mu)/(G/\mu') = \mu'/\mu$.

(c) Without the factor the move from $\mu$ to $\mu'$ is accepted with $\min(1, p(\mu')/p(\mu))$. With the target $\pi = p/\mu$ the flow from $\mu$ to $\mu'$ is $[p(\mu)/\mu]\,[G/\mu']\,\min[1, p(\mu')/p(\mu)] = G \min[p(\mu), p(\mu')]/(\mu \mu')$. The flow back is the same expression with the two points swapped, and it is symmetric. So the chain has detailed balance with $p(\mu)/\mu$.

(d) $\mu^{12} e^{-\mu}/\mu = \mu^{11} e^{-\mu}$, the gamma density of mean 12. The chain of `TestHastings` gives 12.031.
:::

::: answer exr:mcm-cost
(a) The grid, by a factor of 10. (b) From $d = 3$. (c) The grid $10^{34}$ s; the chain 1 s.
:::

::: solution exr:mcm-cost
(a) The grid needs $100^2 = 10^4$ evaluations and the chain $10^5$, ten times as many. For the supernovae the grid of Chapter 4 had 15 360 cells, against 100 000 steps of the chain. (b) For $d = 3$ the grid needs $10^6$ and the chain $1.5 \times 10^5$. With each new parameter the grid is multiplied by 100, while the chain adds $50\,000$ steps, so the chain stays ahead. (c) The grid needs $10^{40}$ evaluations, $10^{34}$ s, $2 \times 10^{16}$ times the age of the universe. The chain needs $10^6$, one second.
:::

## Tuning a chain

::: answer exr:mcm-rate
(b) $\mathrm{var}\,u = s^2$, $\mathrm{var}\,v = 4 + s^2$, $\rho = s/\sqrt{4 + s^2}$. (c) $a = 1 - (2/\pi)\arcsin \rho = (2/\pi) \arctan(2/s)$.
:::

::: hint exr:mcm-rate
For (a), $p(\theta) \min[1, p(\theta')/p(\theta)] = \min[p(\theta), p(\theta')]$, and swapping the names of $\theta$ and $\theta'$ leaves $q$ unchanged. For (b), compute the covariance of $u$ and $v$ from the independent $\theta$ and $z$. For (c), the step is accepted for sure when $u$ and $v$ have opposite signs, and $\arcsin(s/\sqrt{4 + s^2}) = \arctan(s/2)$.
:::

::: solution exr:mcm-rate
(a) The mean acceptance is
$$ a = \iint p(\theta)\, q(\theta' \mid \theta) \min\!\left[1, \frac{p(\theta')}{p(\theta)}\right] \mathrm{d}\theta\, \mathrm{d}\theta' = \iint q(\theta' \mid \theta) \min[p(\theta), p(\theta')]\, \mathrm{d}\theta\, \mathrm{d}\theta' . $$
Split the plane where $|\theta'| > |\theta|$ and where $|\theta'| < |\theta|$. Since $q$ is symmetric, swapping the names of $\theta$ and $\theta'$ turns one part into the other, so the two are equal. In the part where $|\theta'| < |\theta|$, the smaller of the two densities is $p(\theta)$. So $a = 2 \iint_{|\theta'| < |\theta|} p(\theta)\, q(\theta' \mid \theta)$. That is twice the probability that $|\theta'| < |\theta|$ when $\theta$ comes from $p$ and $\theta'$ from the proposal.

(b) $\theta'^2 - \theta^2 = (\theta' - \theta)(\theta' + \theta) = s z\,(2\theta + s z) = uv$. Since $\theta$ and $z$ are independent with variance 1, $\mathrm{var}\,u = s^2$, $\mathrm{var}\,v = 4 + s^2$ and $\mathrm{cov}(u, v) = s^2$. So $\rho = s^2/(s\sqrt{4 + s^2}) = s/\sqrt{4 + s^2}$.

(c) $|\theta'| < |\theta|$ means $uv < 0$, opposite signs, with the probability $\tfrac12 - \arcsin(\rho)/\pi$. So $a = 1 - (2/\pi) \arcsin \rho$. An angle whose sine is $s/\sqrt{4 + s^2}$ has the tangent $s/2$, so $\arcsin \rho = \arctan(s/2)$. Last, $\arctan(s/2) + \arctan(2/s) = \pi/2$ gives $a = (2/\pi) \arctan(2/s)$. For $s \to 0$ it tends to 1, and for large $s$ to $4/(\pi s)$.
:::

::: answer exr:mcm-tilt
(b) The rate is that of an uncorrelated target. (c) About 35.5 percent, against 21.4 percent with steps along the axes.
:::

::: solution exr:mcm-tilt
(a) The exponent of the target is $-\tfrac12 (\theta - m)^\mathsf{T} \Sigma^{-1} (\theta - m)$. With $\theta - m = L u$ and $\Sigma^{-1} = (L^\mathsf{T})^{-1} L^{-1}$, it is $-\tfrac12 u^\mathsf{T} u$, the standard normal in each coordinate. The proposal $\theta' = \theta + s L z$ becomes $L u' = L u + s L z$, so $u' = u + s z$.

(b) The ratio $p(\theta')/p(\theta)$ is the same in either set of variables, so every acceptance is the same event. The chain in $\theta$ accepts exactly as often as the chain on a round target in $u$, whatever $\Sigma$ is.

(c) Panel (b) of @fig:mcm-accept gives 0.355 for $d = 2$. The posterior of the supernovae is close to Gaussian, so a step drawn from its covariance should accept about 35 percent. The steps along the axes accept 21.4 percent, because they cross the narrow width of the tilted oval.
:::

::: answer exr:mcm-burnin-level
(a) The mean $-d/2$ and the standard deviation $\sqrt{d/2}$. (b) $-1 \pm 1$, so the mean of 151 independent points would have the error 0.081. The chains are 1.6 and 2.1 such errors off. (c) The points are correlated.
:::

::: solution exr:mcm-burnin-level
(a) The chi-squared distribution with $d$ degrees of freedom has the mean $d$ and the variance $2d$. Half of it has the mean $d/2$ and the standard deviation $\sqrt{2d}/2 = \sqrt{d/2}$.

(b) For $d = 2$ the mean is $-1$ and the standard deviation 1. For 151 independent points the mean has the error $1/\sqrt{151} = 0.081$. The two chains differ from $-1$ by 0.13 and 0.17, that is 1.6 and 2.1 of these errors. The reference is the value at the mean of the grid, which lies close to the peak.

(c) Neighbouring points of a chain are close, and the chain of @fig:mcm-path moves only one step in five. The 151 points then hold far fewer independent values than 151, and the error of their mean is several times 0.081. The differences are well inside it.
:::

::: answer exr:mcm-moving
(a) The target is narrow across the ellipse. (b) 0.436 and 0.141. (c) The chain has not explored the whole ellipse.
:::

::: solution exr:mcm-moving
(a) Across the ellipse the target has the width $\sqrt{1 - r^2}$, a slice of the kind of @eq:bay-slice. A step much longer than that width lands outside the target in most directions and is refused. (b) $\sqrt{1 - 0.81} = 0.436$ and $\sqrt{1 - 0.9801} = 0.141$. At $r = 0.99$ the step 1 is seven times that width, and only 11.8 percent of the steps are accepted. (c) A standard deviation of 0.71 means that the chain has seen only part of the length of the ellipse. Its short steps move along the valley like a slow random walk, and 1000 of them are too few. The steps must be short to be accepted and long to travel, which @sec:mcm-ensemble resolves.
:::

## An ensemble of walkers

::: answer exr:mcm-zdraw
(a) $1/[2(\sqrt{a} - 1/\sqrt{a})]$, which is $1/\sqrt{2}$ for $a = 2$. (c) The mean $7/6 = 1.167$ and the median $1.125$.
:::

::: solution exr:mcm-zdraw
(a) $\int_{1/a}^{a} z^{-1/2}\, \mathrm{d}z = 2(\sqrt{a} - 1/\sqrt{a})$, so the constant is its inverse. For $a = 2$ it is $1/(2 \times 0.7071) = 0.7071$.

(b) $\sqrt{z} = u/\sqrt{a}$ is uniform on $[1/\sqrt{a}, \sqrt{a}]$, so its density is constant in $w = \sqrt{z}$. With $\mathrm{d}w/\mathrm{d}z = 1/(2\sqrt{z})$, @eq:prb-density-change gives a density proportional to $1/\sqrt{z}$.

(c) The mean is $c \int z^{1/2}\, \mathrm{d}z = c\, \tfrac{2}{3} (a^{3/2} - a^{-3/2})$. For $a = 2$ that is $0.7071 \times \tfrac23 \times 2.475 = 1.167$, exactly $7/6$. The median of $\sqrt{z}$ is the middle of its range, $(0.7071 + 1.4142)/2 = 1.0607$, so the median of $z$ is $1.0607^2 = 1.125$. The mean lies above 1: the moves away from $x_j$ are a little longer than those toward it.
:::

::: answer exr:mcm-zfactor
(a) $g(z)/(r^d z^{d-1})$, up to a constant. (b) The ratio of the reverse proposal to the forward one is $z^{d-1}$.
:::

::: hint exr:mcm-zfactor
For (a), the factor $z$ fixes the distance $\rho = zr$, so $\mathrm{d}\rho = r\, \mathrm{d}z$, and the probability spreads over a shell of the area $\rho^{d-1}\, \mathrm{d}\Omega$. For (b), the point $y$ lies at the distance $zr$ from $x_j$, so the move back has $zr$ in place of $r$ and $1/z$ in place of $z$.
:::

::: solution exr:mcm-zfactor
(a) The proposal lies at the distance $\rho = z r$ from $x_j$, so $\mathrm{d}\rho = r\, \mathrm{d}z$. The probability $g(z)\, \mathrm{d}z = g(z)\, \mathrm{d}\rho/r$ is spread over the volume $\rho^{d-1}\, \mathrm{d}\rho\, \mathrm{d}\Omega$, with the direction fixed. So the density in $d$ dimensions is proportional to $g(z)/(r \rho^{d-1}) = g(z)/(r^d z^{d-1})$.

(b) The move back starts from $y$, at the distance $zr$ from $x_j$, and needs the factor $1/z$. Its density is proportional to $g(1/z)/[(zr)^d z^{-(d-1)}] = g(1/z)/(z r^d)$. With $g(z) = c\, z^{-1/2}$, $g(1/z) = c\, z^{1/2} = z\, g(z)$. So the density back is $g(z)/r^d$, and the ratio of back to forward is $z^{d-1}$.

(c) Put this ratio into @eq:mcm-hastings: $\alpha = \min[1, z^{d-1}\, p(y)/p(x_k)]$, which is @eq:mcm-stretch-accept. The walker $x_j$ stays where it is during the move, and it is chosen the same way in both directions, so it adds no factor.
:::

::: answer exr:mcm-line
(a) A proposal is a combination of two points of the plane. (b) The ensemble grows by a factor of up to $a$ each sweep. (c) $d + 1$ walkers can span the space; more keep the ensemble from collapsing, and after the burn-in they cost nothing per evaluation.
:::

::: solution exr:mcm-line
(a) $y = (1 - z)\, x_j + z\, x_k$, and the weights add up to 1. Two points with $j_0 = 1$ give $j_0 = (1 - z) + z = 1$. So every proposal and every walker stays in the plane.

(b) The cloud is small, but it has a spread in every direction, so the walkers span the space. Each move can stretch the distance between two walkers by up to $a = 2$. The cloud grows to the size of the posterior during the burn-in of 250 sweeps. By affine invariance a small cloud is no harder than a large one of the same shape.

(c) Lines between $d + 1$ points that do not lie in one plane reach every direction of a space of $d$ dimensions. With so few walkers, though, each moves along lines through a handful of others. The ensemble can then come close to a lower-dimensional set and stay near it for a long time. Twice the number of parameters is the usual minimum. Once the walkers are in the posterior, more of them cost nothing per evaluation. Every walker pays its own burn-in, though. The 250 sweeps of `TestJerk` cost $250 \times 32 = 8000$ evaluations, and twice the walkers would cost about twice as many.
:::

::: answer exr:mcm-per-eval
(a) About 30 evaluations for the best Metropolis chain. A walker of the ensemble needs 9 sweeps, 288 evaluations, but in them all 32 walkers move: 9 evaluations for each. (b) 56 000 points; 5600 are drawn.
:::

::: solution exr:mcm-per-eval
(a) The variance is $0.78^2 = 0.61$. The best Metropolis chain jumps 0.0205 in the mean square per evaluation, so it needs $0.61/0.0205 = 30$ evaluations. A walker of the ensemble jumps 0.0675 in each sweep, so it needs $0.61/0.0675 = 9$ sweeps, or $9 \times 32 = 288$ evaluations. In those sweeps every one of the 32 walkers moves as far, so the cost is $288/32 = 9$ evaluations for each walker. (b) After the burn-in 1750 sweeps remain, $1750 \times 32 = 56\,000$ points. Every tenth sweep from 250 on gives 175 sweeps, $175 \times 32 = 5600$ points.
:::
