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
- A delay by $d$ multiplies the transform by $e^{-sd}$, and keeps the poles. A square pulse is the difference of two shifted steps, $V_0\bigl(e^{-sd} - e^{-s(d + T)}\bigr)/s$.
- The convolution $h * x$ is a sum of delayed kicks, and its transform is the product $HX$. An input of any shape thus meets the same $H$.
- A pulse of \qty{5.0}{V} for \qty{1.0}{ms} on an RC circuit with $\tau = \qty{1.0}{ms}$ is the difference of two shifted charging curves. It peaks at $5(1 - e^{-1}) = \qty{3.1606}{V}$ as the pulse ends, and falls to \qty{1.1627}{V} a millisecond later.
- In $s$, a resistor, a coil and a capacitor have the impedances $R$, $sL$ and $1/(sC)$. A start is a source, such as $v_0/s$. A divider then gives $H_C = 1/(LC\,s^2 + RC\,s + 1)$ with no differential equation.
- The poles $-\alpha \pm \sqrt{\alpha^2 - \omega_0^2}$ have the product $\omega_0^2$. Below $R_\mathrm{c} = 2\sqrt{L/C} = \qty{632.46}{\Omega}$ they lie on the circle of the radius $\omega_0$ and the step rings. At $R_\mathrm{c}$ they meet at $-\omega_0$, and above it they split along the real axis and the step creeps.
- After the step of \qty{5.0}{V}, the current in the circuit of the opening is $16.667\,e^{-\alpha t}\sin\omega_\mathrm{d}t$ milliamperes, with its peak \qty{10.427}{mA} at \qty{0.41635}{ms}.
- A ring gives its poles back: $\omega_\mathrm{d} = 2\pi/T_\mathrm{d}$ and $\alpha = \Lambda/T_\mathrm{d}$. Model samples every \qty{110}{\mu s} give $T_\mathrm{d} = \qty{2.0941}{ms}$ and $\Lambda = 2.0943$, so $\alpha = \qty{1000.1}{s^{-1}}$, $\omega_\mathrm{d} = \qty{3000.4}{s^{-1}}$ and a total resistance of \qty{200.0}{\Omega}.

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
| $d$ | the delay of a signal or a pulse | @sec:lpl-shifts |
| $T$ | the length of a pulse | @sec:lpl-shifts |
| $Z(s)$ | the impedance | @sec:lpl-circuits |
| $I(s)$ | the transform of a current | @sec:lpl-circuits |
| $R_\mathrm{c}$ | the critical resistance $2\sqrt{L/C}$ | @sec:lpl-circuits |
| $Q$ | the quality factor $\omega_0/2\alpha$ of an RLC circuit | @sec:lpl-circuits |
| $T_\mathrm{d}$ | the period of a damped ring | @sec:lpl-rlc-lab |
| $\Lambda$ | the logarithmic decrement | @sec:lpl-rlc-lab |
