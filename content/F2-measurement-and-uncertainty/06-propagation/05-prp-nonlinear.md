---
title: Where the line fails
---

The law of propagation keeps the first term of a Taylor expansion and drops the rest. Where the curve bends across the band of an input, the dropped terms matter. This section measures their size, finds the places where they matter, and gives a test that catches them without any calculus.

## The second-order term

Take one input with the estimate $x$ and an error $\delta$ of mean zero and standard deviation $u(x)$. Keep one more term of @eq:prp-taylor, $f(x + \delta) \approx f(x) + f'(x)\delta + \tfrac{1}{2} f''(x) \delta^2$. Two things change.

- *The mean shifts.* The mean of $\delta^2$ is $u^2(x)$, so the mean of $f(x + \delta)$ is about $f(x) + \tfrac{1}{2} f''(x) u^2(x)$, not $f(x)$. A curve that bends up pushes the outputs up on average.
- *The spread grows.* If the error $\delta$ is normal, the variance of the output, kept to terms in $u^4$, is [@jcgm2008gum]
$$ u^2(y) = f'^2 u^2 + \tfrac{1}{2} f''^2 u^4 + f' f''' u^4 , $$ {#eq:prp-second-order}
with every derivative taken at $x$ and $u = u(x)$. The first term is the law. The other two are the corrections, and they are small when $\lvert f'' \rvert u \ll \lvert f' \rvert$ and $\lvert f''' \rvert u^2 \ll \lvert f' \rvert$.

@eq:prp-second-order needs a normal input, because it uses the fourth moment of $\delta$. It still drops terms in $u^6$. Where those matter too, the simulation of Chapter 11 replaces all of them.

## A tower at 85 degrees

The tangent grows without limit as the angle nears 90 degrees, and its curvature grows faster. Sighting a tall tower from its foot is the case where the line fails.

::: example ex:prp-tower (The height of a tower at 85 degrees)
From $d = \qty{5.00}{m}$, taken as exact here, the top of a tower is at $\theta = 85^\circ$ with $u(\theta) = 0.5^\circ$, normal. Find $H = d\tan\theta$ and $u(H)$ by the law, by steps of $\pm u(\theta)$ and by @eq:prp-second-order.

*Estimate.* $\tan 85^\circ$ is near 11.4, so $H$ is near 57 m. By @eq:prp-best-angle the angle contributes $2 \times 0.0087/\sin 170^\circ$, about 10 percent, near 6 m.

*The law.* $H = \qty{5.00}{m} \times \tan 85^\circ = \qty{57.1503}{m}$. The slope is $c_\theta = d/\cos^2\theta = \qty{658.230}{m/rad}$, so $u(H) = 658.230 \times \qty{0.0087266}{m} = \qty{5.7441}{m}$.

*Steps.* $H(85.5^\circ) - H = \qty{+6.3808}{m}$ and $H(84.5^\circ) - H = \qty{-5.2233}{m}$. The two steps differ by 20 percent of the law's value. By the test of Chapter 5, the line has failed (@sec:bdg-combining).

*Second order.* The next derivatives are $f'' = 2d \tan\theta/\cos^2\theta = \qty{15047.2}{m/rad^2}$ and $f''' = \qty{517288}{m/rad^3}$. The mean shifts by $\tfrac{1}{2} f'' u^2(\theta) = \tfrac{1}{2} \times 15047.2 \times 0.0087266^2\ \mathrm{m} = \qty{0.573}{m}$. In @eq:prp-second-order the three terms are 32.995, 0.657 and 1.975 m², so $u(H) = \qty{5.969}{m}$, 3.9 percent above the law.

*Check.* 100 000 simulated angles, normal about 85 degrees with $u = 0.5$ degree, give heights with the mean 57.708 m, the standard deviation 6.006 m and the median 57.113 m. The mean sits 0.558 m above $H$, close to the shift, and the spread is 4.6 percent above the law. @fig:prp-second-order shows their histogram and @fig:prp-tower the steps.
:::

::: figure fig:prp-second-order {fig=f2-06-second-order width=1}
The heights of the tower of @ex:prp-tower from 100 000 simulated angles, normal about 85 degrees with a standard deviation of 0.5 degree. (a) The histogram of the heights from 40 to 80 m. It has a longer tail to the right. A normal curve with the mean 57.15 m and the standard deviation 5.74 m of the law is drawn over it. Marks show the median, 57.11 m, and the mean, 57.71 m. (b) The standard deviation of the heights by three methods as bars: the law, 5.74 m; the second-order rule, 5.97 m; the simulation, 6.01 m.
:::

::: figure fig:prp-tower {fig=f2-06-tower width=1}
Two places where the line fails. (a) The height $H = d \tan\theta$ for $d = \qty{5}{m}$ against the angle from 80 to 88 degrees, with the tangent at 85 degrees. A band of $\pm 0.5$ degree goes up to the curve and to the tangent. The curve gives $+6.38$ and $-5.22$ m, the tangent $\pm 5.74$ m. (b) The speed $v = s/t$ for $s = \qty{1}{m}$ against the time from 0.03 to 0.09 s, with the tangent at 0.050 s. A band of $\pm \qty{0.010}{s}$ gives $+5.0$ and $-3.3$ m/s on the curve, $\pm 4.0$ m/s on the tangent.
:::

## A short time and a flat top

Two more places break the conditions of @sec:prp-one-input.

*Near a zero of the input.* A ball crosses two gates 1.00 m apart in $t = \qty{0.050}{s}$, timed with $u(t) = \qty{0.010}{s}$. The speed $v = s/t = \qty{20}{m/s}$, and the law gives $u(v) = s\, u(t)/t^2 = \qty{4.0}{m/s}$. Steps give $+5.0$ and $-3.3$ m/s, as in @fig:prp-tower. The relative uncertainty of $t$ is 20 percent, so the condition $\lvert p \rvert u_\mathrm{r}(t) \ll 1$ of @sec:prp-products fails. Report the two steps, or time a longer path.

*Where the slope is zero.* At $\theta = 90^\circ$, $\sin\theta$ has the slope zero, and the law gives $u = 0$. The output still moves: $1 - \sin 89.5^\circ = 3.8 \times 10^{-5}$. The first term of @eq:prp-second-order vanishes, and the second gives $u = \lvert f'' \rvert u^2/\sqrt{2} = 5.4 \times 10^{-5}$. The output moves only one way, down, so its mean shifts as much as it spreads.

## The test

The steps of Chapter 5 are the test for all three cases. Compute $f(x + u)$ and $f(x - u)$ for each input in turn, with the others at their estimates, and compare the changes with $\pm \lvert c_i \rvert u(x_i)$:

1. If both changes agree with the law to a few percent, the law holds for that input.
2. If they differ by more than about 10 percent, as for the tower, the line fails. Use @eq:prp-second-order for one normal input, or the simulation of Chapter 11.
3. If both changes have the same sign, the slope is near zero, as for the sine at 90 degrees. The law is wrong there by any margin.

The test costs two evaluations of the model for each input and needs no derivative. Make it part of every budget.

::: check chk:prp-nonlinear
1. For $y = x^2$ with $x = 0$ and $u(x) = 0.1$, what does the law give for $u(y)$? What do the steps give?
2. Find the shift of the mean of $y = e^x$ for $x = 0$ with $u(x) = 0.2$.
3. A tower is sighted at 60 degrees with $u(\theta) = 0.5$ degree. Compute the two steps of $\tan\theta$ and say if the law holds.
:::
