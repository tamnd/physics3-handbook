---
title: Solutions
---

## Check yourself

::: answer chk:mcp-ready
1. Each resistor has $u = 1/\sqrt{3}\ \Omega = \qty{0.577}{\ohm}$, so $u(R) = \sqrt{2} \times \qty{0.57735}{\ohm} = \qty{0.816}{\ohm}$.
2. 95.0 percent.
3. $120/(1000 \times 0.5) = 0.24$ per unit of the variable.
:::

::: answer chk:mcp-idea
1. The estimate is 0 Ω and $u = \qty{0.8165}{\ohm}$, as for the sum. The histogram is a triangle from $-2$ Ω to $+2$ Ω.
2. By $u/\sqrt{M} = \qty{0.80}{\ohm}/100 = \qty{0.008}{\ohm}$.
3. Only step 1, the draw of $R_1$. The model and the repeats stay the same.
:::

::: answer chk:mcp-method
1. $x = \qty{9.98}{m} + \qty{0.04}{m} \times 0.25 = \qty{9.99}{m}$. With $U_1 = U_2 = 0.5$, the root is $\sqrt{-2\ln 0.5} = 1.1774$, so $z_1 = \cos\pi \times 1.1774 = -1.1774$ and $z_2 = \sin\pi \times 1.1774 = 0$.
2. To one digit, $u = 4 \times 10^{-2}$ mm and $\delta = \qty{0.005}{mm}$. To two digits, $u = 37 \times 10^{-3}$ mm and $\delta = \qty{0.0005}{mm}$.
3. Few outputs lie near an end, so a few trials more or less in the tail move it. For a normal output an end scatters by $2.67\,u/\sqrt{M}$, against $u/\sqrt{M}$ for the mean.
:::

::: answer chk:mcp-coverage
1. $q = 0.95 \times 200\,000 = 190\,000$ and $r = 5000$, so the ends are $y_{(5000)}$ and $y_{(195\,000)}$.
2. The shortest interval lies where the outputs are densest, and that depends on the shape of the distribution. The mean and the standard deviation do not fix the shape.
3. 98 of the $10^5$ ratios, about 0.1 percent. The other 4.9 percent lie above the upper end.
:::

::: answer chk:mcp-nonlinear
1. By $47.2182 - 45.3661 = \qty{1.85}{m}$ at the lower end and by $70.7414 - 68.0595 = \qty{2.68}{m}$ at the upper end.
2. Yes, closely. Then $u(t)/t$ is 4 percent instead of 20 percent. So $1/t$ bends little across the spread of $t$, and a normal $t$ almost never comes near zero.
3. $v = s/t$ falls steadily as $t$ grows, so half the speeds lie above $s$ divided by the median time, 0.050 s. The mean is pulled up by the long tail of short times.
:::

## Random numbers and trials

::: answer exr:mcp-predict-check
(a) A triangle from 198 Ω to 202 Ω. (b) The scatter of $\tilde{y}$ falls from 0.06 m to 0.006 m, while $u(\tilde{y})$ stays near 6.03 m. (c) Shorter: the two resistors, $\pm 1.552$ Ω against $\pm 1.600$ Ω. Longer: the tower at 80 degrees, 0.83 m longer.
:::

::: solution exr:mcp-predict-check
(a) Two equal rectangles add to a triangle (@ex:mcp-resistors). Sums near 200 Ω arise in many ways, sums near 198 Ω or 202 Ω in few. (b) The standard deviation of the outputs is the spread of the heights that the inputs allow. It does not depend on $M$: $10^4$ trials give 6.027 m and $10^6$ give 6.028 m. The scatter of the mean from run to run is $u/\sqrt{M}$, which falls tenfold (@mis:mcp-more-trials). (c) Other longer cases are the speed of the ball and the upper end of the intensity from a level (@mis:mcp-wider). The law assumes a normal output, so it errs both ways.
:::

::: answer exr:mcp-inverse
(b) $x = -\tau \ln(1 - U) = \qty{2.626}{s}$. (c) $x = -1 + \sqrt{2U}$ for $U \le 1/2$ and $x = 1 - \sqrt{2(1 - U)}$ for $U \ge 1/2$; $U = 0.731$ gives $x = 0.2665$, from one uniform number instead of two.
:::

::: solution exr:mcp-inverse
(a) $G$ is continuous and increasing, so $G^{-1}(U) \le x$ holds exactly when $U \le G(x)$. For a uniform $U$, $P(U \le c) = c$ for any $c$ between 0 and 1. So $P(X \le x) = P(U \le G(x)) = G(x)$.

(b) Set $U = 1 - e^{-x/\tau}$ and solve: $e^{-x/\tau} = 1 - U$, so $x = -\tau \ln(1 - U)$. For $\tau = \qty{2.0}{s}$ and $U = 0.731$, $x = -\qty{2.0}{s} \times \ln 0.269 = \qty{2.626}{s}$.

(c) For $U \le 1/2$, $(1 + x)^2 = 2U$ and $x = -1 + \sqrt{2U}$. For $U \ge 1/2$, $(1 - x)^2 = 2(1 - U)$ and $x = 1 - \sqrt{2(1 - U)}$. Since $0.731 > 1/2$, $x = 1 - \sqrt{0.538} = 0.2665$. This rule needs one uniform number and a square root, while @eq:mcp-rect-tri needs two numbers and a sum. Both give the same distribution.
:::

::: answer exr:mcp-trials-needed
(a) $5.8 \times 10^4$. (c) $4.2 \times 10^5$. (d) $2 \times 10^5$ and $10^6$.
:::

::: solution exr:mcp-trials-needed
(a) $2u/\sqrt{M} \le \delta$ gives $M \ge (2u/\delta)^2 = (2 \times 6.03/0.05)^2 = 58\,177$, about $5.8 \times 10^4$.

(b) The end $\eta$ of a 95 percent interval is the value with $G(\eta) = 0.975$, or 0.025. The count below it scatters by $\sqrt{M \times 0.025 \times 0.975}$. A shift $\Delta\eta$ changes the count by $M g(\eta)\,\Delta\eta$, so the shift that matches the scatter of the count is
$$ \Delta\eta = \frac{\sqrt{0.025 \times 0.975/M}}{g(\eta)} . $$
For a normal output the end lies at $1.96\,u$ from the mean, where $g = 0.05844/u$. So $\Delta\eta = 0.15612/0.05844 \times u/\sqrt{M} = 2.67\,u/\sqrt{M}$.

(c) $M \ge (2 \times 2.67 \times 6.03/0.05)^2 = 4.15 \times 10^5$. The tower has a long upper tail, where $g$ is smaller than for a normal output, so it needs more: $5.6 \times 10^5$ in @fig:mcp-settle.

(d) $10^4/0.05 = 2 \times 10^5$ and $10^4/0.01 = 10^6$.
:::

::: answer exr:mcp-lcg
(a) 1, 6, 31, 156, 13, 66. (b) The points lie on 5 parallel lines of slope 5. (c) The triples lie on 15 parallel planes.
:::

::: solution exr:mcp-lcg
(a) $5 \times 0 + 1 = 1$, $5 \times 1 + 1 = 6$, $5 \times 6 + 1 = 31$, $5 \times 31 + 1 = 156$, $5 \times 156 + 1 = 781 = 3 \times 256 + 13$, and $5 \times 13 + 1 = 66$.

(b) The value $5x_n + 1$ lies between 1 and 1276. Taking it modulo 256 subtracts $256k$ with $k$ the whole part of $(5x_n + 1)/256$, a whole number from 0 to 4. So each pair lies on one of the 5 lines $x_{n+1} = 5x_n + 1 - 256k$, all of slope 5. The numbers fill all 256 values, yet the pairs leave most of the square empty (@fig:mcp-exr-lcg).

(c) $65539^2 = (2^{16} + 3)^2 = 2^{32} + 6 \times 2^{16} + 9$. Modulo $2^{31}$ the first term vanishes, and $6 \times 2^{16} + 9 = 6(2^{16} + 3) - 9 = 6 \times 65539 - 9$. So $x_{n+2} = 65539^2 x_n = (6 \times 65539 - 9)\,x_n = 6x_{n+1} - 9x_n$, all modulo $2^{31}$. Divide by $2^{31}$ to put the numbers between 0 and 1. Then $u_{n+2} - 6u_{n+1} + 9u_n$ is a whole number, and since it lies between $-6$ and $+10$, it takes one of 15 values. Every triple lies on one of 15 parallel planes in the unit cube, and a simulation that uses triples sees only those planes.
:::

::: answer exr:mcp-adaptive
(a) The mean is 57.2602 m and $s_\mathrm{b} = \qty{0.0340}{m}$. (b) No: $2s_\mathrm{b} = \qty{0.068}{m} > \delta$. (c) About 10 batches; the figure shows 13.
:::

::: solution exr:mcp-adaptive
(a) The mean of the five values is 57.2602 m. The squared deviations sum to 0.023131 m², so by @eq:mcp-adaptive $s_\mathrm{b} = \sqrt{0.023131/(5 \times 4)}\ \mathrm{m} = \qty{0.0340}{m}$.

(b) $2s_\mathrm{b} = \qty{0.068}{m}$, above $\delta = \qty{0.05}{m}$, so the mean is not yet stable.

(c) The test needs $2s_\mathrm{b}$ to fall by $0.05/0.068$, so $n_\mathrm{b}$ must grow by $(0.068/0.05)^2 = 1.85$, to about 9.3. So about 10 batches. In @fig:mcp-settle the mean passes by batch 13, because $s_\mathrm{b}$ itself scatters from batch to batch.

(d) The test assumes that the batch results are independent. A batch that started again from the same seed would repeat the same trials, and its results would agree exactly with the first. Then $s_\mathrm{b}$ would be zero and the test would pass with no new information.
:::

## Shapes and intervals

::: answer exr:mcp-sphere
(a) $V = \qty{523.6}{mm^3}$, $u(V) = \qty{157.1}{mm^3}$, from 215.7 mm³ to 831.5 mm³. (c) 539.3 mm³. (d) The simulated mean 539 mm³, or the median 523 mm³, with the shortest interval and its name.
:::

::: solution exr:mcp-sphere
(a) $V = \pi \times 10.0^3/6\ \mathrm{mm^3} = \qty{523.60}{mm^3}$. In relative form $u(V)/V = 3\,u(D)/D = 0.30$, so $u(V) = \qty{157.08}{mm^3}$, and $V \pm 1.96\,u$ runs from 215.73 mm³ to 831.47 mm³.

(b) Both simulated intervals lie higher than the law's. The symmetric one lies higher by 56 mm³ at the lower end and by 65 mm³ at the upper end. The cube stretches the large diameters, so the output has a long tail to the right. The simulated standard deviation is 3 percent larger than the law's.

(c) $\langle V \rangle = (\pi/6)(\mu^3 + 3\mu\sigma^2) = (\pi/6)(1000 + 30)\ \mathrm{mm^3} = \qty{539.31}{mm^3}$, which the simulation gives as 539.34 mm³. The shift of 15.7 mm³ is the term $3\mu\sigma^2$ that the law drops.

(d) The mean 539 mm³ is the expectation of $V$ and the median 523 mm³ is the volume at the median diameter. Either can be reported, if it is named. A skewed output suits the shortest interval, from 252 mm³ to 864 mm³. With 10 percent on the diameter, the better step is to measure $D$ with a caliper.
:::

::: answer exr:mcp-square
(a) $y = 0$ and $u(y) = 0$. (c) The mean 1, the standard deviation 1.414, the symmetric interval from 0.00098 to 5.024 and the shortest from 0 to 3.841.
:::

::: solution exr:mcp-square
(a) The estimate is $0^2 = 0$, and the sensitivity coefficient $2x$ is zero at $x = 0$, so the law gives $u(y) = 0$. That is the vanishing slope of @sec:prp-nonlinear.

(b) The density of $Y$ is largest at 0 and falls from there. So the densest 95 percent of the outputs starts at the smallest value. The shortest interval therefore starts at 0, and it is $y_{(r)}$ with $r$ near 1.

(c) $\langle X^2 \rangle = 1$ and $\langle X^4 \rangle = 3$ give the mean 1 and the variance 2, so the standard deviation is $\sqrt{2} = 1.414$. $Y \le y$ holds when $|X| \le \sqrt{y}$. The shortest interval is $|X| \le 1.960$, so it runs from 0 to $1.960^2 = 3.841$. The symmetric one has $P(|X| \le \sqrt{y}) = 0.025$ and 0.975, so $\sqrt{y} = 0.0313$ and 2.2414, and $y = 0.00098$ and 5.024. The simulation gives 0.998, 1.411, 5.019 and 3.833, within its numerical scatter.
:::

::: answer exr:mcp-short-pendulum
(a) $g = \qty{9.870}{m/s^2}$, $u(g) = \qty{0.990}{m/s^2}$, from 7.929 m/s² to 11.810 m/s². (b) 0.074 m/s². (c) 0.255 m/s² and 0.334 m/s², below $\delta$ for one digit and above it for two. (d) Time about 50 periods at once.
:::

::: solution exr:mcp-short-pendulum
(a) $g = 4\pi^2 \times 0.250/1.00^2\ \mathrm{m/s^2} = \qty{9.8696}{m/s^2}$. In relative form $u(g)/g = \sqrt{(0.002/0.250)^2 + (2 \times 0.05/1.00)^2} = 0.10032$, so $u(g) = \qty{0.9901}{m/s^2}$ and $g \pm 1.96\,u$ runs from 7.929 m/s² to 11.810 m/s².

(b) $\partial^2 g/\partial T^2 = 24\pi^2 L/T^4 = 6g/T^2 = \qty{59.22}{m/s^4}$, so the shift is $\tfrac{1}{2} \times 59.22 \times 0.05^2\ \mathrm{m/s^2} = \qty{0.074}{m/s^2}$. The simulated mean lies $9.946 - 9.870 = \qty{0.076}{m/s^2}$ above $g$.

(c) The lower ends differ by $8.184 - 7.929 = \qty{0.255}{m/s^2}$ and the upper ends by $12.145 - 11.810 = \qty{0.334}{m/s^2}$. To one digit, $u = \qty{1}{m/s^2}$ and $\delta = \qty{0.5}{m/s^2}$, and both differences are smaller. To two digits, $u = \qty{0.99}{m/s^2}$ and $\delta = \qty{0.005}{m/s^2}$, and both are far larger.

(d) Time 50 periods at once. The reaction error stays the same, so $u(T)$ falls to 0.001 s, or 0.1 percent of $T$, and $u(g)$ to 0.081 m/s². The factor $1/T^2$ is then close to a line across the spread of $T$. The ends of the simulated interval lie less than 0.0002 m/s² above those of the law, well within $\delta = \qty{0.0005}{m/s^2}$. With 20 periods they still lie about 0.0009 m/s² above, which is too much.
:::

::: answer exr:mcp-angle
(a) 0.0350 at 45 degrees. (b) Up to about 70 degrees. (c) Yes.
:::

::: solution exr:mcp-angle
(a) $\partial h/\partial d = \tan\theta$ and $\partial h/\partial\theta = d/\cos^2\theta$. Divided by $h = d\tan\theta$, the second gives $1/(\sin\theta\cos\theta)$, and the relative form adds the two terms in quadrature. The term of the angle is least where $\sin\theta\cos\theta = \tfrac{1}{2}\sin 2\theta$ is largest, at 45 degrees. There $u(h)/h = \sqrt{0.002^2 + (0.017453/0.5)^2} = 0.0350$.

(b) At 70 degrees the simulation lies 0.6 percent above the law, at 75 degrees 1.2 percent and at 85 degrees 18 percent. So they agree within 1 percent up to about 70 degrees.

(c) Yes. Both give 0.0350 at 45 degrees, where the model is closest to linear over the spread of the angle. The simulation agrees with @eq:prp-best-angle there.
:::
