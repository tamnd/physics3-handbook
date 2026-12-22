---
title: Summary
---

- A short push changes the momentum by its impulse $J = \int F\,\mathrm{d}t$. Its shape hardly matters when it is short next to the times of the body. A tap of \qty{0.010}{N s} in \qty{1.0}{ms} may be a rectangle of \qty{10}{N}, half a sine of peak \qty{15.7}{N} or a triangle of peak \qty{20}{N}.
- Pulses of the area $1$ and the width $\varepsilon$ grow taller and narrower as $\varepsilon$ shrinks, whether Gaussian, rectangle or Lorentzian. Their limit is the delta $\delta(x)$, zero away from $0$, with the area $1$ and the units of $1/x$. A kick is $J\,\delta(t - t_0)$.
- The sifting rule $\int f(x)\,\delta(x - a)\,\mathrm{d}x = f(a)$ holds for every $f$ continuous at $a$. For $\cos x$ the Gaussian of the width $0.3$ gives $0.955997$ of $f(0)$, the rectangle $0.996254$ and the Lorentzian $0.740818$, and all three tend to $1$.
- A delta scales as $\delta(ax) = \delta(x)/|a|$. A delta of a function, $\delta(g(x))$, is a sum of deltas at the simple zeros of $g$ with the weights $1/|g'(x_i)|$, so that $\int e^{-x/4}\,\delta(x^2 - 4)\,\mathrm{d}x = \cosh(1/2)/2 = 0.563813$.
- The step $\Theta$ is the running area of the delta, and $\Theta' = \delta$. A function with a jump has a delta in its derivative, with the height of the jump as its weight.
- In three dimensions $\delta^3(\mathbf{r}) = \delta(x)\,\delta(y)\,\delta(z)$, and in cylindrical coordinates the factor $1/s_0$ appears. A point charge has the density $q\,\delta^3(\mathbf{r} - \mathbf{r}_0)$, a line charge $\lambda\,\delta(x)\,\delta(y)$. A ring of \qty{1.0}{nC} and \qty{5.0}{cm} has the potential \qty{179.75}{V} at its centre.
- The flux of the gradient of $1/r$ through every sphere round the origin is $-4\pi$, so $\nabla^2(1/r) = -4\pi\,\delta^3(\mathbf{r})$. With it, Poisson's equation gives the potential of a point charge, and a smooth bump of fixed integral shows the same limit.
- A delta has a flat spectrum: a kick of the impulse $J$ has $\tilde{F} = J$ at every frequency. A half sine of \qty{1.0}{ms} stays within $1\,\%$ of $J$ up to \qty{103.6}{Hz}, and one of \qty{0.10}{ms} up to \qty{1036}{Hz}. At \qty{880}{Hz} taps of \qty{1.0}{ms}, \qty{0.30}{ms} and \qty{0.10}{ms} give $0.443$, $0.936$ and $0.993$ of $J$.
- Plane waves of every wave number, with equal weights, add to $2\pi\,\delta(x)$. A cosine has two lines, $\pi\,\delta(\omega \mp \omega_0)$, and plane waves of different frequencies are orthogonal.
- A comb of kicks $T_\mathrm{s}$ apart has the transform $\omega_\mathrm{s}\sum_m\delta(\omega - m\omega_\mathrm{s})$, a comb of lines $\omega_\mathrm{s} = 2\pi/T_\mathrm{s}$ apart. Sampling multiplies a signal by the comb, and the copies of its spectrum are the teeth of the comb.
- A kick $J\,\delta(t)$ leaves the position of an oscillator at rest unchanged and sets its velocity to $J/m$. The ring that follows is $J\,h(t)$, with the impulse response $h(t) = \Theta(t)\,e^{-\gamma t}\sin\omega_\mathrm{d}t/m\omega_\mathrm{d}$. A mode of \qty{0.10}{kg} at \qty{880}{Hz} with $Q = 50$ rings with the first amplitude \qty{18.087}{\mu m} after a kick of \qty{0.010}{N s}.
- Any force is a row of kicks, so the answer of a linear system is the convolution $x = h * F$. Its upper limit is the present time, because a kick that has not come yet does nothing. A steady push lasting half a period leaves the ring $1.969\,F_0/k$, and one lasting a whole period leaves $0.0609\,F_0/k$.
- In the frequency domain the convolution is the product $\tilde{x} = \tilde{h}\tilde{F}$. A tap fixes only the weights of the modes, through $\tilde{F}$, and the glass fixes their frequencies and widths. A rubber tap of \qty{1.0}{ms} gives the mode at \qty{2311}{Hz} only $0.0275$ of the impulse.
- No function obeys the sifting rule, since a function that is zero away from $0$ has the integral $0$. The delta is a distribution, the rule $\langle\delta, \varphi\rangle = \varphi(0)$ on smooth test functions such as the bump $e^{-1/(1 - x^2)}$.
- The derivative of a distribution moves onto the test function with a minus sign. So $\Theta' = \delta$ exactly, and $\langle\delta', \varphi\rangle = -\varphi'(0)$. A point dipole of moment $p$ has the density $-p\,\delta'(x)$ and the energy $pV'(0)$. A pair \qty{2.0}{mm} apart in a field that bends on \qty{1.0}{cm} differs from it by $0.17\,\%$.
- The lab measures the ring of a glass after a tap. Its two strongest modes, at \qty{880.4}{Hz} and \qty{2311}{Hz}, decay in \qty{0.3977}{s} and \qty{0.1474}{s}, with $Q = 1100$ and $1070$. The decay gives the line width of \qty{0.80}{Hz}, finer than the spectrum of one second can show.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $J$ | the impulse of a kick | @sec:dlt-impulse |
| $\delta(x)$ | the Dirac delta | @sec:dlt-impulse |
| $\delta_\varepsilon$ | a narrow pulse of the area $1$ and the width $\varepsilon$ | @sec:dlt-impulse |
| $\varepsilon$ | the width of a narrow pulse | @sec:dlt-impulse |
| $\Theta(x)$ | the step function | @sec:dlt-rules |
| $\delta^3(\mathbf{r})$ | the delta in three dimensions | @sec:dlt-rules |
| $\rho$ | the density of charge | @sec:dlt-point-sources |
| $\lambda$ | the linear charge density | @sec:dlt-point-sources |
| $T_\mathrm{s}$ | the spacing of the kicks of a comb | @sec:dlt-fourier |
| $\omega_\mathrm{s}$ | the angular sampling rate $2\pi/T_\mathrm{s}$ | @sec:dlt-fourier |
| $h(t)$ | the impulse response | @sec:dlt-response |
| $\omega_0$ | the natural angular frequency | @sec:dlt-response |
| $\gamma$ | the damping rate of an oscillator | @sec:dlt-response |
| $\omega_\mathrm{d}$ | the angular frequency of a damped oscillator | @sec:dlt-response |
| $Q$ | the quality factor of an oscillator | @sec:dlt-response |
| $\tilde{h}(\omega)$ | the transfer function, the transform of $h$ | @sec:dlt-response |
| $\varphi$ | a test function | @sec:dlt-distributions |
| $\langle T, \varphi\rangle$ | the number that the distribution $T$ gives the test function $\varphi$ | @sec:dlt-distributions |
| $p$ | the dipole moment $qd$ | @sec:dlt-distributions |
| $\tau$ | the decay time of the amplitude of a mode | @sec:dlt-tap-lab |
