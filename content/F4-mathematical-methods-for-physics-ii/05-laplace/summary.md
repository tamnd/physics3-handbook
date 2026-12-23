---
title: Summary
---

- The Laplace transform $F(s) = \int_{0^-}^{\infty} f(t)\,e^{-st}\,\mathrm{d}t$ weighs a signal by a decaying exponential and looks only forward from $t = 0$. For a real $s$ it is an area: $\sin t$ at $s = 0.5$ gives $0.8$. The variable $s$ is a rate, in $\unit{s^{-1}}$.
- A decay $e^{-at}$ goes to $1/(s + a)$, a pole at $s = -a$. The constant goes to $1/s$, $t^n$ to $n!/s^{n + 1}$, $\cos\omega t$ to $s/(s^2 + \omega^2)$ and $\sin\omega t$ to $\omega/(s^2 + \omega^2)$. The delta goes to $1$.
- A factor $e^{-at}$ shifts $s$ to $s + a$, and a factor $t$ gives $-F'(s)$. So $t\,e^{-at}$ goes to $1/(s + a)^2$, which is $1/9 = 0.111111$ at $a = 2$ and $s = 1$.
- The transform exists in a half plane to the right of its rightmost pole: $e^{at}$ needs $\operatorname{Re}s > a$. The formula then serves on the whole plane. Only a signal that grows faster than every exponential, such as $e^{t^2}$, has none. On the imaginary axis, $F(i\omega)$ is the Fourier transform of a signal that starts at $t = 0$.
- A derivative becomes a product: $f'$ goes to $sF - f(0)$, and $f''$ to $s^2 F - sf(0) - f'(0)$. A linear equation with constant coefficients becomes algebra, with its starting values inside.
- A capacitor of \qty{1.0}{\mu F} at \qty{1.0}{V}, switched through \qty{10}{k\Omega} onto \qty{5.0}{V}, has $V = 5/s - 4/(s + 1/\tau)$. So $v = 5 - 4e^{-t/\tau}$ volts with $\tau = \qty{10}{ms}$, \qty{3.5285}{V} after one time constant, and \qty{4.0}{V} at \qty{13.863}{ms}.
- The free ring of a circuit has the same denominator for every start. The starts set the numerator, and the circuit sets the poles, here $(-1000 \pm 3000i)\,\unit{s^{-1}}$ for \qty{200}{\Omega}, \qty{100}{mH} and \qty{1.0}{\mu F}.
- Partial fractions take a ratio of polynomials back to time, one pole at a time. The coefficient of a simple pole is the cover-up limit $P(p)/Q'(p)$, the residue of Chapter 2. A pole of order $m$ adds the terms $t\,e^{pt}$ up to $t^{m - 1}e^{pt}/(m - 1)!$.
- Complex poles come in conjugate pairs and give a damped ring. The step of \qty{5.0}{V} on the circuit of the opening gives $v_C = 5\bigl[1 - e^{-\alpha t}(\cos\omega_\mathrm{d}t + \tfrac{1}{3}\sin\omega_\mathrm{d}t)\bigr]$ volts. It peaks at \qty{6.7546}{V} at \qty{1.0472}{ms}, an overshoot of $e^{-\pi/3} = 0.35092$ of the step.
- Each pole $\sigma + i\omega$ is a mode $e^{\sigma t}$ that rings at $\omega$. The poles set the shapes, the residues set the sizes, and the pole farthest to the right wins at late times.
- A system at rest has $Y(s) = H(s)\,X(s)$. The transfer function $H$ is the transform of the impulse response, and it does not depend on the input. Convolution in time is a product in $s$.
- The poles of a response are the roots of the denominator of $H$. A system is stable if and only if they all lie in the left half plane. A stick balanced on its end, $\theta'' = 4\theta$, has a pole at $+2$, and its tilt grows from \qty{1}{mrad} to \qty{100}{mrad} in \qty{2.6491}{s}.
- The step response is $H(s)/s$. When all the poles of $sY$ lie on the left, the final value is $\lim_{s \to 0} sY = H(0)$, and the value at the start is $\lim_{s \to \infty} sY$. On the circuit of the opening the capacitor ends at \qty{5}{V}, and the resistor peaks at \qty{2.0854}{V} at \qty{0.416}{ms} and ends at zero.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $s$ | the complex variable of the Laplace transform | @sec:lpl-transform |
| $\sigma$ | the real part of $s$ or of a pole | @sec:lpl-transform |
| $\omega$ | the imaginary part of $s$ or of a pole, an angular frequency | @sec:lpl-transform |
| $F(s)$ | the Laplace transform of $f(t)$ | @sec:lpl-transform |
| $\mathcal{L}$ | the Laplace transform | @sec:lpl-transform |
| $V(s)$ | the transform of a voltage $v(t)$ | @sec:lpl-transform |
| $\tau$ | the time constant $RC$ of an RC circuit | @sec:lpl-derivatives |
| $R$ | the resistance | @sec:lpl-derivatives |
| $L$ | the self-inductance of a coil | @sec:lpl-derivatives |
| $C$ | the capacitance | @sec:lpl-derivatives |
| $\alpha$ | the decay rate $R/2L$ of an RLC circuit | @sec:lpl-derivatives |
| $\omega_0$ | the angular frequency $1/\sqrt{LC}$ of an LC circuit | @sec:lpl-derivatives |
| $\omega_\mathrm{d}$ | the angular frequency of a damped swing | @sec:lpl-derivatives |
| $v_C$ | the voltage on the capacitor | @sec:lpl-partial-fractions |
| $H(s)$ | the transfer function | @sec:lpl-transfer |
| $h(t)$ | the impulse response | @sec:lpl-transfer |
| $X(s)$ | the transform of the input $x(t)$ | @sec:lpl-transfer |
| $Y(s)$ | the transform of the output $y(t)$ | @sec:lpl-transfer |
