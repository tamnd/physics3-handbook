---
title: Summary
---

- The record of Bolt's 100 m in Berlin 2009 gives the times at the 10 m marks, not his speed. The mean speed over each 10 m is a difference quotient. With 0.02 s on each time it is uncertain by about 0.4 m/s near the top speed, and a shorter stretch would make it worse.
- The forward difference @eq:drv-forward, the backward difference @eq:drv-backward and the central difference @eq:drv-central are slopes of secants. The mean of the forward and backward differences is the central difference.
- Taylor's theorem gives their errors. If $f''$ is continuous on the interval used, the forward error is $h f''(\xi)/2$, @eq:drv-forward-error, of order 1. If $f'''$ is continuous, the central error is $h^2 f'''(\xi)/6$, @eq:drv-central-error, of order 2. Without those derivatives the order can drop, as for $x\lvert x \rvert$ at 0.
- The central second difference @eq:drv-second estimates $f''$ with an error $h^2 f''''(\xi)/12$, if $f''''$ is continuous.
- For the sine at 1 the errors follow these laws down to about $h = 10^{-7}$ for the forward difference and $10^{-4}$ for the central one. Below that they grow as the step shrinks.
- The record gives $t(x)$, so the speed is $1/(\mathrm{d}t/\mathrm{d}x)$. At 50 m the three quotients give $12.20 \pm 0.42$, $12.05 \pm 0.41$ and $12.12 \pm 0.21$ m/s. A common offset of all the times cancels in every difference.
- The forward and backward speeds share the time at 50 m and have a correlation of $-1/2$. Their mean has the uncertainty 0.21 m/s, not the 0.29 m/s that independent speeds would give.
- Each value of $f$ carries a round-off error of up to $\epsilon_\mathrm{m}\lvert f \rvert/2$. A difference keeps these errors and divides them by the step, which gives the bounds @eq:drv-forward-bound and @eq:drv-central-bound, each with a truncation term and a round-off term.
- The bounds are smallest at the best steps @eq:drv-forward-best and @eq:drv-central-best. For the sine at 1 they are $2.11 \times 10^{-8}$ and $8.03 \times 10^{-6}$, with errors of at most $1.77 \times 10^{-8}$ and $1.74 \times 10^{-11}$. The best forward difference has about half the digits of a `float64`, and the best central one about two thirds.
- Below the best step the error is not predictable, only bounded. Two sine routines give different errors at the same small step, and both lie inside the bound.
- If $f$ changes on a scale of about 1, the best steps are near $\sqrt{\epsilon_\mathrm{m}}$ and $\epsilon_\mathrm{m}^{1/3}$, and they scale with the size of $x$ and of $f$. The code divides by `xp - x`, which is exact by the lemma of Sterbenz when $0 < h \le x$.
- The central difference has an error in even powers of $h$, @eq:drv-even, if $f$ has enough continuous derivatives. Richardson extrapolation @eq:drv-richardson-step cancels the term in $h^2$, and the table @eq:drv-richardson-table cancels one more even power per column.
- For the sine at 1, five rows from $h = 0.4$ reach an error of two gaps between floats, with no step below 0.025. Each column amplifies round-off by at most $(4^j + 1)/(4^j - 1)$.
- Three results at the steps $h$, $h/2$ and $h/4$ give the order @eq:drv-order, and the error of the last as $(b - c)/(2^p - 1)$. The order is the first test of new code for a derivative.
- On the splits, one step of Richardson extrapolation moves the speed at 50 m from 12.12 to 12.15 m/s. It raises the uncertainty from 0.21 to 0.28 m/s. On noisy data it mostly amplifies the noise.
- Through $n + 1$ distinct nodes passes exactly one polynomial of degree at most $n$, @eq:drv-lagrange. If $f$ has $n + 1$ continuous derivatives, its error is @eq:drv-interp-error: a derivative of $f$ over $(n + 1)!$, times the node product $w$.
- On equally spaced nodes the polynomials through Runge's function $1/(1 + 25x^2)$ diverge near the ends. With 21 nodes the largest error is 60. The high derivatives grow as $5^{n+1}$, and $\lvert w \rvert$ near the ends is 87 times its size in the middle for 11 nodes.
- Chebyshev nodes @eq:drv-chebyshev give $\lvert w \rvert \le 2^{-n}$ on $[-1; 1]$, the smallest possible maximum. On them the error for Runge's function falls from 0.40 with 5 nodes to 0.015 with 21. They help only where you choose where to sample.
- A natural cubic spline joins cubics @eq:drv-spline-piece with continuous first and second derivatives, and $s'' = 0$ at both ends. Its second derivatives solve the tridiagonal system @eq:drv-spline-system in a time proportional to $n$. If $f$ has four continuous derivatives and meets the end conditions, the error falls as $h^4$ and that of the slope as $h^3$. A wrong end condition spoils both near the ends.
- A spline through Bolt's splits puts his top speed at 12.37 m/s at 64.6 m. The point at 0 m, where he starts from rest, gives a false dip near 25 m. The slope of a spline is a weighted sum of the times, with the uncertainty @eq:drv-spline-u. It is 0.35 m/s at 50 m and 0.56 m/s at the top. The splits cannot place the top between two marks.
- Independent noise $\sigma$ on the readings gives a central difference the noise $\sigma/(\sqrt2\,h)$ and a second difference $\sqrt6\,\sigma/h^2$, @eq:drv-noise. The best step for a slope, @eq:drv-noisy-step, grows as $\sigma^{1/3}$. For the simulated spring it is 0.044 s. The step 0.04 s gives the error 0.019 m/s, against 0.065 m/s at 0.01 s.
- The slope of the least-squares line through $2m + 1$ readings, @eq:drv-line-slope, uses every reading. Its noise falls as $m^{-3/2}$ and its truncation error is @eq:drv-line-bias. Through 13 readings it halves the error of the best central difference. It is the simplest Savitzky-Golay filter.
- In the lab, simulated readings of a phone pushed across a table have the noise 0.0314 m/s². The noise of the jerk follows $\sigma/(\sqrt2\,h)$ within 4 percent at three steps. At the stop the acceleration jumps, and the difference grows as $1/h$ without converging.
- The deceleration $2.451$ m/s² and the time of the slide give the speed $v_\mathrm{p} = 1.140 \pm 0.010$ m/s at its start. The slide is $0.265 \pm 0.005$ m long. With the ruler's 0.363 m, that leaves 0.098 m for the push, inside the range that the speeds allow.
- The chapter's evidence refutes three misconceptions. A smaller step is not always better, and a polynomial through more points need not fit better. A derivative of data is less certain than the data.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $h$ | the step of a difference | @sec:drv-differences |
| $D_+$, $D_-$, $D_0$ | the forward, backward and central differences | @sec:drv-differences |
| $D^2$ | the central second difference | @sec:drv-differences |
| $\xi$ | a point between the nodes in a Taylor remainder | @sec:drv-differences |
| $p$ | the order of a method | @sec:drv-differences |
| $v$ | the speed of the sprinter | @sec:drv-differences |
| $u(t)$ | the standard uncertainty of a split time | @sec:drv-differences |
| $E_+$, $E_0$ | the bounds on the error of the forward and central differences | @sec:drv-best-step |
| $h_+$, $h_0$ | the best steps of the forward and central differences | @sec:drv-best-step |
| $c_j$ | the constant of the term in $h^{2j}$ of the central error | @sec:drv-richardson |
| $T_{i,j}$ | the entry in row $i$ and column $j$ of Richardson's table | @sec:drv-richardson |
| $L_j$ | the Lagrange polynomial of node $j$ | @sec:drv-interpolation |
| $w$ | the node product $\prod_j (x - x_j)$ | @sec:drv-interpolation |
| $m_i$ | the second derivative of a spline at node $i$ | @sec:drv-interpolation |
| $w_j$ | the weight of the value at node $j$ in the slope of a spline | @sec:drv-interpolation |
| $\sigma$ | the standard deviation of the noise of a reading | @sec:drv-noisy-data |
| $h_\sigma$ | the best step of the central difference for noisy readings | @sec:drv-noisy-data |
| $\hat b$ | the slope of the least-squares line through a window | @sec:drv-noisy-data |
| $a_\mathrm{f}$ | the deceleration of the phone by friction | @sec:drv-phone-lab |
| $v_\mathrm{p}$ | the speed of the phone at the start of its slide | @sec:drv-phone-lab |
| $t_\mathrm{p}$, $t_\mathrm{s}$ | the times of the start of the slide and of the stop | @sec:drv-phone-lab |
