---
title: Solutions
---

## Check yourself

::: answer chk:lpl-ready
1. The time constant is $RC = \qty{10}{k\Omega}\times\qty{1.0}{\mu F} = \qty{10}{ms}$. After one time constant the voltage is $5(1 - 1/e) = \qty{3.16}{V}$.
2. The characteristic equation $r^2 + 2r + 10 = 0$ has the roots $-1 \pm 3i$. They describe a ring at the angular frequency $3$ that decays as $e^{-t}$.
3. With $u = t$ and $\mathrm{d}v = e^{-2t}\,\mathrm{d}t$, the integral is $\int_0^\infty e^{-2t}\,\mathrm{d}t/2 = 1/4$.
4. Cover the factor $z + 1$ and put $z = -1$ in the rest: $1/(-1 + 3) = 1/2$.
5. $\tilde{f}(\omega) = 1/(\gamma + i\omega)$, which is @eq:ftr-decay with $\omega_0 = 0$.
:::

::: answer chk:lpl-transform
1. $F(s) = 3/s - 2/(s + 4)$. The first term needs $\operatorname{Re}s > 0$ and the second $\operatorname{Re}s > -4$, so the transform exists for $\operatorname{Re}s > 0$.
2. By the shift rule the transform is $(s - 5)/\bigl((s - 5)^2 + 1\bigr)$, with the poles $5 \pm i$. It exists for $\operatorname{Re}s > 5$.
3. $6/s^4 = 3!/s^{3 + 1}$, so the signal is $t^3$.
:::

::: answer chk:lpl-derivatives
1. $F = s/(s^2 + 4)$ and $f(0) = 1$, so $sF - f(0) = s^2/(s^2 + 4) - 1 = -4/(s^2 + 4)$. The transform of $-2\sin 2t$ is $-2 \times 2/(s^2 + 4)$, the same.
2. $sY - 2 + 3Y = 0$, so $Y = 2/(s + 3)$ and $y = 2e^{-3t}$.
3. The start enters as $\tau v_0$ in the numerator of @eq:lpl-rc. It changes the size of the decay from $V_0$ to $V_0 - v_0$. For an empty capacitor, $V(s) = \qty{5}{V}/s - \qty{5}{V}/(s + 1/\tau)$.
:::

::: answer chk:lpl-partial-fractions
1. The cover-up gives $1/3$ at $s = -2$ and $-1/3$ at $s = -5$, so the signal is $\bigl(e^{-2t} - e^{-5t}\bigr)/3$.
2. By @ex:lpl-t-exp, $3t\,e^{-4t}$.
3. The pair $-1 \pm 5i$, the poles farthest to the right. The late motion is a ring at the angular frequency $5$ that fades as $e^{-t}$. The other modes fade as $e^{-2t}$ and $e^{-6t}$, faster.
:::

::: answer chk:lpl-transfer
1. The impulse response is $h = 3e^{-3t}$. The step response has $Y = 3/\bigl(s(s + 3)\bigr) = 1/s - 1/(s + 3)$, so it is $1 - e^{-3t}$, with the final value $H(0) = 1$.
2. Only the first. Its poles $-\tfrac{1}{2} \pm \tfrac{\sqrt{3}}{2}i$ lie on the left. The second has its poles at $\tfrac{1}{2} \pm \tfrac{\sqrt{3}}{2}i$, on the right. The third has its poles at $\pm 2i$ on the axis, and a drive at $\omega = 2$ makes it grow.
3. $Y$ has a pole at $s = 1$, in the right half plane, so $y = e^{t} - 1$ has no limit. The rule would give $\lim_{s \to 0} sY = -1$, a value that $y$ never approaches.
:::

::: answer chk:lpl-shifts
1. By @eq:lpl-t-shift, $e^{-3s}/(s + 2)$. The transform $1/s^2$ belongs to $t$, so $e^{-2s}/s^2$ belongs to $(t - 2)\,\Theta(t - 2)$, a ramp that starts at $t = 2$.
2. By @eq:lpl-pulse with $d = 0$, $2(1 - e^{-4s})/s$.
3. $\mathcal{L}\{\Theta * \Theta\} = (1/s)(1/s) = 1/s^2$, so $\Theta * \Theta = t\,\Theta(t)$, the ramp.
:::

::: answer chk:lpl-circuits
1. $Z = sL + 1/(sC) = (LC\,s^2 + 1)/(sC)$. It is zero at $s = \pm i/\sqrt{LC} = \pm\qty{10000}{s^{-1}}\,i$, where the coil and the capacitor cancel for a steady drive.
2. $\alpha = \qty{5000}{s^{-1}}$ and $\sqrt{\alpha^2 - \omega_0^2} = \qty{3873.0}{s^{-1}}$, so the poles are \qty{-1127.0}{s^{-1}} and \qty{-8873.0}{s^{-1}}. The circuit is overdamped, since \qty{1000}{\Omega} exceeds $R_\mathrm{c} = \qty{632}{\Omega}$.
3. The product of the two roots of $s^2 + 2\alpha s + \omega_0^2$ is $\omega_0^2$. Complex roots are conjugates, so $|p|^2 = p\,\bar{p} = \omega_0^2$.
:::

::: answer chk:lpl-rlc-lab
1. $2L\alpha = 2 \times \qty{0.100}{H} \times \qty{1500}{s^{-1}} = \qty{300}{\Omega}$.
2. Near a peak the curve is flat and bent, so a straight line misses the top, while a parabola has the right bend. Near a crossing the curve is steep and nearly straight, so a line finds the time well.
3. The period of \qty{0.50}{ms} holds $0.50/0.110 = 4.5$ samples. The highest sample can sit half a sample interval, \qty{55}{\mu s}, from a peak. That is a ninth of the period, so the swing can read up to \qty{23}{\%} low, and the answer is no.
:::

## Exercises

::: answer exr:lpl-predict-check
(b) A peaks at $\qty{1.047}{ms}$ with the height $1.3509$. B peaks at \qty{3.14}{ms} with the height $1.0000807$. C peaks at \qty{0.997}{ms} with the height $1.7795$. (c) Curve 1 is C, curve 2 is B and curve 3 is A. (d) The ring fades as $e^{\sigma t}$, so it lasts about $1/|\sigma|$: \qty{4}{ms} for C, \qty{1}{ms} for A and \qty{0.33}{ms} for B.
:::

::: solution exr:lpl-predict-check
(a) The slope of the step response is $y' = \bigl((\sigma^2 + \omega^2)/\omega\bigr)\,e^{\sigma t}\sin\omega t$, which first vanishes after the start at $\omega t = \pi$. There $\cos\omega t = -1$ and $\sin\omega t = 0$, so $y = 1 + e^{\sigma\pi/\omega}$.

(b) For A, $\sigma = -1$ and $\omega = 3$, so the peak comes at $\pi/3 = \qty{1.047}{ms}$ with the overshoot $e^{-\pi/3} = 0.3509$. For B, $\sigma = -3$ and $\omega = 1$, so the peak comes at $\pi = \qty{3.14}{ms}$ with the overshoot $e^{-3\pi} = 0.0000807$, too small to see. For C, $\omega = \sqrt{10 - 0.0625} = 3.1524$, so the peak comes at \qty{0.997}{ms} with the overshoot $e^{-0.25\pi/3.1524} = 0.7795$.

(c) Curve 1 overshoots most and rings longest, so it is C. Curve 2 never visibly overshoots, so it is B. Curve 3 overshoots once by about a third, so it is A.

(d) The overshoot depends on the angle of the pair, through the ratio $\sigma/\omega$. A pair close to the imaginary axis overshoots most. How long the ring lasts depends only on $\sigma$, the distance from the axis: about $1/|\sigma|$. All three pairs lie at the same distance $\sqrt{10}$ from the origin, so the distance from the origin decides neither.
:::

::: answer exr:lpl-table-practice
(a) $4/s - 3/s^2 + 2/s^3$, for $\operatorname{Re}s > 0$. (b) $3/\bigl((s + 2)^2 + 9\bigr)$, for $\operatorname{Re}s > -2$. (c) $(s^2 + 2)/\bigl(s(s^2 + 4)\bigr)$, for $\operatorname{Re}s > 0$. (d) $a/(s^2 - a^2)$, for $\operatorname{Re}s > a$.
:::

::: solution exr:lpl-table-practice
(a) The transform is linear, and @eq:lpl-power gives $1/s$, $1/s^2$ and $2/s^3$ for $1$, $t$ and $t^2$. So the answer is $4/s - 3/s^2 + 2/s^3$.

(b) The table gives $3/(s^2 + 9)$ for $\sin 3t$, and the shift rule @eq:lpl-s-shift replaces $s$ by $s + 2$.

(c) Write $\cos^2 t = \tfrac{1}{2}(1 + \cos 2t)$. Its transform is $1/(2s) + s/\bigl(2(s^2 + 4)\bigr)$. Over the common denominator this is $(2s^2 + 4)/\bigl(2s(s^2 + 4)\bigr) = (s^2 + 2)/\bigl(s(s^2 + 4)\bigr)$.

(d) Write $\sinh at = \tfrac{1}{2}(e^{at} - e^{-at})$. Its transform is $\tfrac{1}{2}\bigl(1/(s - a) - 1/(s + a)\bigr) = a/(s^2 - a^2)$. The growing part needs $\operatorname{Re}s > a$.
:::

::: answer exr:lpl-converge
(a) $\operatorname{Re}s > 3$, edge at the pole $3$. (b) $\operatorname{Re}s > -3$, edge at the pole $-3$. (c) $\operatorname{Re}s > 2$, edge at the pole $2$. (d) For no $s$.
:::

::: solution exr:lpl-converge
(a) The weighted signal is $e^{(3 - s)t}$, which dies only if $\operatorname{Re}s > 3$. The transform $1/(s - 3)$ has its pole on the edge.

(b) The same with $-3$: the transform $1/(s + 3)$ exists for $\operatorname{Re}s > -3$. A decaying signal has a transform on part of the left half plane too.

(c) The signal $\cosh 2t = \tfrac{1}{2}(e^{2t} + e^{-2t})$ needs both halves to converge, so $\operatorname{Re}s > 2$. The transform $s/(s^2 - 4)$ has poles at $\pm 2$, and the one farther to the right sits on the edge.

(d) For every $s$, the exponent $t^2 - st$ grows without end at large $t$. So $e^{t^2}$ beats every weight, and it has no transform.
:::

::: answer exr:lpl-powers
(b) $\sqrt{\pi/s}$. (c) $\mathcal{L}\{t^{1/2}\} = \sqrt{\pi}/(2s^{3/2})$. (d) Both give $6$.
:::

::: solution exr:lpl-powers
(a) With $u = t^n$ and $\mathrm{d}v = e^{-st}\,\mathrm{d}t$, the boundary terms vanish for $\operatorname{Re}s > 0$ and $n \ge 1$, and
$$ \int_0^\infty t^n e^{-st}\,\mathrm{d}t = \frac{n}{s}\int_0^\infty t^{n - 1}e^{-st}\,\mathrm{d}t . $$
Starting from $\mathcal{L}\{1\} = 1/s$, each step multiplies by $n/s$. After $n$ steps the product is $n!/s^{n + 1}$.

(b) With $t = x^2$, $\mathrm{d}t = 2x\,\mathrm{d}x$ and $t^{-1/2} = 1/x$. So
$$ \int_0^\infty t^{-1/2}e^{-st}\,\mathrm{d}t = 2\int_0^\infty e^{-sx^2}\,\mathrm{d}x = 2\times\frac{1}{2}\sqrt{\frac{\pi}{s}} = \sqrt{\frac{\pi}{s}} . $$
The signal is infinite at $t = 0$, but its area near zero is finite, and so is the transform.

(c) By @eq:lpl-times-t, $\mathcal{L}\{t \cdot t^{-1/2}\} = -\frac{\mathrm{d}}{\mathrm{d}s}\sqrt{\pi}\,s^{-1/2} = \tfrac{1}{2}\sqrt{\pi}\,s^{-3/2}$.

(d) At $s = 1$, @eq:lpl-power gives $3!/1 = 6$. By parts three times, $\int_0^\infty t^3 e^{-t}\,\mathrm{d}t = 3 \times 2 \times 1 \times \int_0^\infty e^{-t}\,\mathrm{d}t = 6$.
:::

::: answer exr:lpl-rl-switch
(a) $I(s) = V_0/\bigl(s(Ls + R)\bigr)$. (b) $i(t) = \qty{0.10}{A}\,\bigl(1 - e^{-t/\tau}\bigr)$. (c) $\tau = \qty{2.0}{ms}$, the final current is \qty{100}{mA}, and it reaches \qty{90}{mA} at $\tau\ln 10 = \qty{4.605}{ms}$.
:::

::: solution exr:lpl-rl-switch
(a) With $i(0) = 0$, @eq:lpl-derivative gives $L\,sI + R\,I = V_0/s$, so $I(s) = V_0/\bigl(s(Ls + R)\bigr)$.

(b) Write $I = (V_0/L)/\bigl(s(s + R/L)\bigr)$. The cover-up gives $V_0/R$ at $s = 0$ and $-V_0/R$ at $s = -R/L$. So $I = (V_0/R)\bigl(1/s - 1/(s + 1/\tau)\bigr)$, with $\tau = L/R$, and $i = (V_0/R)(1 - e^{-t/\tau})$.

(c) $\tau = \qty{0.10}{H}/\qty{50}{\Omega} = \qty{2.0}{ms}$, and $V_0/R = \qty{5.0}{V}/\qty{50}{\Omega} = \qty{100}{mA}$. The current reaches \qty{90}{\%} when $e^{-t/\tau} = 0.1$, at $t = \tau\ln 10 = \qty{4.605}{ms}$, as @fig:lpl-exr-rl shows.
:::

::: answer exr:lpl-thermometer
(a) $T(s) = \qty{80}{°C}/s - \qty{60}{°C}/(s + 1/\tau)$, so $T = 80 - 60e^{-t/\tau}$ in \unit{°C}. (b) After $\tau\ln 100 = \qty{92.1}{s}$.
:::

::: solution exr:lpl-thermometer
(a) This is @eq:lpl-rc with $V_0 = \qty{80}{°C}$ and $v_0 = \qty{20}{°C}$. So $T(s) = 80/s - 60/(s + 1/\tau)$ and $T(t) = 80 - 60e^{-t/\tau}$, in degrees Celsius.

(b) The gap is $60e^{-t/\tau}$, and it falls to \qty{0.6}{°C} when $e^{-t/\tau} = 0.01$. That happens at $t = \tau\ln 100 = 20 \times 4.6052 = \qty{92.1}{s}$, more than four time constants.
:::

::: answer exr:lpl-free-oscillator
(a) $x = \cos 2t + \sin 2t$, with the amplitude $\sqrt{2}$. (b) $x = e^{-t}\bigl(\cos\sqrt{3}t + \sqrt{3}\sin\sqrt{3}t\bigr)$.
:::

::: solution exr:lpl-free-oscillator
(a) By @eq:lpl-second, $s^2 X - s - 2 + 4X = 0$, so $X = (s + 2)/(s^2 + 4) = s/(s^2 + 4) + 2/(s^2 + 4)$. The table gives $x = \cos 2t + \sin 2t$. This equals $\sqrt{2}\cos(2t - \pi/4)$, with the amplitude $\sqrt{2} = 1.4142$.

(b) Now $s^2 X - s - 2 + 2(sX - 1) + 4X = 0$, so $X = (s + 4)/(s^2 + 2s + 4)$. Complete the square: $s^2 + 2s + 4 = (s + 1)^2 + 3$, and $s + 4 = (s + 1) + 3$. With $\omega = \sqrt{3}$ the damped rows give $x = e^{-t}\bigl(\cos\sqrt{3}t + (3/\sqrt{3})\sin\sqrt{3}t\bigr) = e^{-t}\bigl(\cos\sqrt{3}t + \sqrt{3}\sin\sqrt{3}t\bigr)$.

(c) In (a), $x(0) = 1$ and $x'(0) = 2\cos 0 = 2$. In (b), $x(0) = 1$ and $x'(0) = -1 + \sqrt{3}\times\sqrt{3} = 2$. Both match the start.
:::

::: answer exr:lpl-fractions-practice
(a) $2e^{-t} - e^{-2t}$. (b) $t - 1 + e^{-t}$. (c) $e^{-t}\bigl(2\cos 2t + \tfrac{1}{2}\sin 2t\bigr)$.
:::

::: solution exr:lpl-fractions-practice
(a) The cover-up gives $(-1 + 3)/(-1 + 2) = 2$ at $s = -1$ and $(-2 + 3)/(-2 + 1) = -1$ at $s = -2$. So $f = 2e^{-t} - e^{-2t}$. At $t = 0$ it is $1$, and $\lim sF = 1$ as $s$ grows.

(b) Write $1/\bigl(s^2(s + 1)\bigr) = A/s + B/s^2 + C/(s + 1)$. The cover-up gives $C = 1$ at $s = -1$ and $B = 1$ for the double pole at $s = 0$. The derivative of $1/(s + 1)$ at $s = 0$ gives $A = -1$. So $f = t - 1 + e^{-t}$, which is $0$ at $t = 0$, and $sF \to 0$ as $s$ grows.

(c) Complete the square: $s^2 + 2s + 5 = (s + 1)^2 + 4$, and $2s + 3 = 2(s + 1) + 1$. The damped rows with $\omega = 2$ give $f = 2e^{-t}\cos 2t + \tfrac{1}{2}e^{-t}\sin 2t$. At $t = 0$ it is $2$, and $sF \to 2$ as $s$ grows.
:::

::: answer exr:lpl-residue
(b) and (c) $f(t) = \tfrac{1}{2}e^{-t} - e^{-2t} + \tfrac{1}{2}e^{-3t}$. (d) $f''(0) = 1$.
:::

::: solution exr:lpl-residue
(a) Write $Q(s) = (s - p_k)\,R(s)$ with $R(p_k) \ne 0$. Then $Q'(p_k) = R(p_k)$, and $(s - p_k)F = P/R \to P(p_k)/Q'(p_k)$.

(b) The cover-up gives $1/\bigl((1)(2)\bigr) = 1/2$ at $s = -1$, $1/\bigl((-1)(1)\bigr) = -1$ at $s = -2$ and $1/\bigl((-2)(-1)\bigr) = 1/2$ at $s = -3$. So $f = \tfrac{1}{2}e^{-t} - e^{-2t} + \tfrac{1}{2}e^{-3t}$.

(c) The function $F(s)\,e^{st}$ has simple poles at $-1$, $-2$ and $-3$. By the rule $g/h'$ of Chapter 2 its residues are the coefficients of (b) times $e^{-t}$, $e^{-2t}$ and $e^{-3t}$. Their sum is the same $f$, as @eq:lpl-inverse says.

(d) $f(0) = \tfrac{1}{2} - 1 + \tfrac{1}{2} = 0$, $f'(0) = -\tfrac{1}{2} + 2 - \tfrac{3}{2} = 0$ and $f''(0) = \tfrac{1}{2} - 4 + \tfrac{9}{2} = 1$. The transform falls as $1/s^3$ at large $s$. By the initial value rule, $f(0) = \lim sF = 0$. The transform of $f'$ is $sF - f(0) = sF$, so the same rule gives $f'(0) = \lim s^2 F = 0$. For $f''$ it gives $\lim s^3 F = 1$.
:::

::: answer exr:lpl-critical
(a) $R = 2\sqrt{L/C} = \qty{632.46}{\Omega}$. (b) $v_C = V_0\bigl[1 - (1 + \omega_0 t)\,e^{-\omega_0 t}\bigr]$, with $\omega_0 = \qty{3162.3}{s^{-1}}$. (c) After \qty{1.8448}{ms}. (d) Poles at \qty{-513.17}{s^{-1}} and \qty{-19486.83}{s^{-1}}, and \qty{7.675}{ms}. The critical resistance settles first; \qty{200}{\Omega} takes \qty{3.536}{ms}.
:::

::: solution exr:lpl-critical
(a) The poles solve $s^2 + (R/L)s + 1/(LC) = 0$. They meet when $(R/2L)^2 = 1/(LC)$, that is, at $R = 2\sqrt{L/C} = 2\sqrt{0.1/10^{-6}} = \qty{632.46}{\Omega}$. Both then sit at $-\omega_0 = \qty{-3162.3}{s^{-1}}$.

(b) Now $V = V_0\,\omega_0^2/\bigl(s(s + \omega_0)^2\bigr)$. Put $s = \omega_0 u$: this is $(V_0/\omega_0)/\bigl(u(u + 1)^2\bigr)$, which @sec:lpl-partial-fractions split into $1/u - 1/(u + 1) - 1/(u + 1)^2$. Back in $s$, $V = V_0\bigl[1/s - 1/(s + \omega_0) - \omega_0/(s + \omega_0)^2\bigr]$, and so $v_C = V_0\bigl[1 - (1 + \omega_0 t)\,e^{-\omega_0 t}\bigr]$.

(c) There is no overshoot, so $v_C$ stays within \qty{2}{\%} once $(1 + x)\,e^{-x} = 0.02$, with $x = \omega_0 t$. Halving the interval gives $x = 5.83392$, so $t = 5.83392/\omega_0 = \qty{1.8448}{ms}$.

(d) At \qty{2000}{\Omega}, $\alpha = R/2L = \qty{10000}{s^{-1}}$. The poles are $-\alpha \pm \sqrt{\alpha^2 - \omega_0^2} = -10000 \pm 9486.83$, at \qty{-513.17}{s^{-1}} and \qty{-19486.83}{s^{-1}}. The cover-up at the slow pole gives the coefficient $V_0\omega_0^2/\bigl(p_1(p_1 - p_2)\bigr) = \qty{-5.1353}{V}$. The gap $5.1353\,e^{-513.17t}$ volts falls to \qty{0.1}{V} at $t = \ln(51.353)/513.17 = \qty{7.675}{ms}$. The fast mode is gone long before. At \qty{200}{\Omega} the ring last leaves the band at \qty{3.536}{ms}. So the critical circuit settles first, as @fig:lpl-exr-critical shows. Less damping rings, and more damping creeps.
:::

::: hint exr:lpl-inverted-control
Transform the equation at rest for (a), and with the start $\theta_0$ for (d). A quadratic $s^2 + Ds + c$ has both roots on the left if and only if $D > 0$ and $c > 0$. In (d), complete the square, and find the lowest value where $\theta' = 0$.
:::

::: answer exr:lpl-inverted-control
(a) $H(s) = 1/\bigl(s^2 + Ds + (K - 4)\bigr)$. (b) For $K > \qty{4}{s^{-2}}$ and $D > 0$. (c) $(-2 \pm 2i)\,\unit{s^{-1}}$. (d) $\theta = \theta_0 e^{-2t}(\cos 2t + \sin 2t)$, with its lowest value $-\theta_0 e^{-\pi} = \qty{-0.0432}{mrad}$ at $t = \pi/2 = \qty{1.571}{s}$.
:::

::: solution exr:lpl-inverted-control
(a) Here $\Theta(s)$ is the transform of the tilt, not the step $\Theta(t)$ of Chapter 4. At rest, $s^2\Theta = (4 - K)\Theta - Ds\,\Theta + U$, so $\Theta = U/\bigl(s^2 + Ds + (K - 4)\bigr)$.

(b) The roots are $-D/2 \pm \sqrt{D^2/4 - (K - 4)}$. If $K - 4 < 0$, the root with the plus sign is positive. If $K - 4 > 0$, the real parts of both roots are negative exactly when $D > 0$. So the stick is stable for $K > 4$ and $D > 0$. The spring term $K$ must beat gravity, and the damping $D$ must stop the swing.

(c) $s^2 + 4s + 8 = (s + 2)^2 + 4$, with the roots $-2 \pm 2i$. @fig:lpl-exr-control shows how the feedback has moved the poles from $\pm 2$.

(d) With $\theta(0) = \theta_0$ and $\theta'(0) = 0$, the transform is $s^2\Theta - s\theta_0 + 4(s\Theta - \theta_0) + 8\Theta = 0$. So $\Theta = \theta_0(s + 4)/\bigl((s + 2)^2 + 4\bigr)$, and $s + 4 = (s + 2) + 2$. The damped rows give $\theta = \theta_0 e^{-2t}(\cos 2t + \sin 2t)$. Its slope is $-4\theta_0 e^{-2t}\sin 2t$, which first vanishes after the start at $t = \pi/2$. There $\theta = -\theta_0 e^{-\pi} = \qty{-0.0432}{mrad}$, a dip of \qty{4.3}{\%} of the start below the vertical.
:::

::: hint exr:lpl-resonance
In (a), $X = s/\bigl((s^2 + 1)(s^2 + \omega^2)\bigr)$; split $1/\bigl((s^2 + 1)(s^2 + \omega^2)\bigr)$ as fractions in $s^2$. In (b), differentiate $1/(s^2 + 1)$ with respect to $s$. In (c), bound each cosine by $1$.
:::

::: answer exr:lpl-resonance
(a) $X = s/\bigl((s^2 + 1)(s^2 + \omega^2)\bigr)$. (b) $x = \tfrac{1}{2}t\sin t$. (c) $|x| \le 2/(\omega^2 - 1) = 2/0.44 = 4.545$, while the envelope at $\omega = 1$ reaches $t/2 = 20$ at $t = 40$, more than four times larger.
:::

::: solution exr:lpl-resonance
(a) From rest, $s^2X + X = s/(s^2 + \omega^2)$, so $X = s/\bigl((s^2 + 1)(s^2 + \omega^2)\bigr)$. As fractions in $s^2$,
$$ \frac{1}{(s^2 + 1)(s^2 + \omega^2)} = \frac{1}{\omega^2 - 1}\Bigl(\frac{1}{s^2 + 1} - \frac{1}{s^2 + \omega^2}\Bigr) . $$
Multiply by $s$ and use the table: $x = (\cos t - \cos\omega t)/(\omega^2 - 1)$.

(b) At $\omega = 1$, $X = s/(s^2 + 1)^2$. Now $-\frac{\mathrm{d}}{\mathrm{d}s}(s^2 + 1)^{-1} = 2s/(s^2 + 1)^2$, and by @eq:lpl-times-t this is the transform of $t\sin t$. So $x = \tfrac{1}{2}t\sin t$. It is also the limit of (a) as $\omega \to 1$.

(c) Each cosine lies between $-1$ and $1$, so $|\cos t - \cos\omega t| \le 2$. For $\omega = 1.2$, $\omega^2 - 1 = 0.44$, so $|x| \le 4.545$ for all time. At $\omega = 1$ the envelope at $t = 40$ is $20$, and $20/4.545 = 4.4$.

(d) In (a) the poles of $X$ are the simple pairs $\pm i$ and $\pm i\omega$ on the imaginary axis. Each gives a cosine that neither grows nor fades. At $\omega = 1$ the drive puts its poles on top of those of the system, and the double pole gives the factor $t$ of @eq:lpl-times-t. @fig:lpl-exr-resonance shows the steady growth and the bounded beats.
:::

::: answer exr:lpl-delay-practice
(a) $3e^{-2s}/s$. (b) $e^{-s}/s^2$. (c) $e^{-(t - 3)}\,\Theta(t - 3)$. (d) $2(e^{-s} - e^{-4s})/s$.
:::

::: solution exr:lpl-delay-practice
(a) The step $\Theta(t)$ has $1/s$, and the delay by \qty{2}{s} multiplies it by $e^{-2s}$ (@eq:lpl-t-shift). (b) The ramp $t$ has $1/s^2$, and $(t - 1)\,\Theta(t - 1)$ is that ramp delayed by \qty{1}{s}. Note that $t\,\Theta(t - 1)$ would differ: it jumps to $1$ at $t = 1$. (c) $1/(s + 1)$ belongs to $e^{-t}$, and the factor $e^{-3s}$ delays it to start at $t = 3$. (d) By @eq:lpl-pulse with $V_0 = 2$, $d = 1$ and $T = 3$.
:::

::: answer exr:lpl-convolution-check
(a) $e^{-t} - e^{-2t}$. (b) $(1 - e^{-at})/a$, from $\frac{1}{s(s + a)} = \frac{1}{a}\bigl(\frac{1}{s} - \frac{1}{s + a}\bigr)$.
:::

::: solution exr:lpl-convolution-check
(a) In time, $\int_0^t e^{-(t - u)}\,e^{-2u}\,\mathrm{d}u = e^{-t}\int_0^t e^{-u}\,\mathrm{d}u = e^{-t}(1 - e^{-t}) = e^{-t} - e^{-2t}$. In $s$, the product is $1/\bigl((s + 1)(s + 2)\bigr)$. The cover-up gives $1$ at $s = -1$ and $-1$ at $s = -2$, so the product is $1/(s + 1) - 1/(s + 2)$, the transform of $e^{-t} - e^{-2t}$.

(b) In time, $\int_0^t \Theta(t - u)\,e^{-au}\,\mathrm{d}u = \int_0^t e^{-au}\,\mathrm{d}u = (1 - e^{-at})/a$. In $s$, $\frac{1}{s}\cdot\frac{1}{s + a} = \frac{1}{a}\bigl(\frac{1}{s} - \frac{1}{s + a}\bigr)$, which goes back to the same. This is the step response of a system with $h = e^{-at}$: the integral of $h$ up to the time $t$.
:::

::: answer exr:lpl-ramp
(a) $v_C = k\bigl(t - \tau + \tau e^{-t/\tau}\bigr)$. (b) $v_C = \qty{4.0067}{V}$ at \qty{5}{ms}, against \qty{5}{V} at the input. The gap tends to $k\tau = \qty{1}{V}$, a delay of $\tau = \qty{1}{ms}$.
:::

::: solution exr:lpl-ramp
(a) The ramp has $X = k/s^2$, so $V_C = k/\bigl(s^2(1 + \tau s)\bigr)$. In fractions,
$$ \frac{1}{s^2(1 + \tau s)} = \frac{1}{s^2} - \frac{\tau}{s} + \frac{\tau}{s + 1/\tau} , $$
which a common denominator confirms. So $v_C = k\bigl(t - \tau + \tau e^{-t/\tau}\bigr)$.

(b) At \qty{5}{ms}, $v_C = \qty{1}{V/ms} \times (5 - 1 + e^{-5})\,\unit{ms} = \qty{4.0067}{V}$. Once $e^{-t/\tau}$ has died, $v_C = k(t - \tau)$: the output repeats the input $\tau$ later, as @fig:lpl-exr-ramp shows. At $s = 0$, $1/(1 + \tau s) \approx e^{-\tau s}$, a delay by $\tau$ to first order.
:::

::: answer exr:lpl-two-pulses
(a) $V_C = V_0\bigl(e^{-sd_1} - e^{-s(d_1 + T)} + e^{-sd_2} - e^{-s(d_2 + T)}\bigr)/\bigl(s(1 + \tau s)\bigr)$, with $d_1 = \qty{1}{ms}$, $d_2 = \qty{3}{ms}$ and $T = \qty{1}{ms}$. (b) \qty{3.5883}{V}, which is \qty{0.4277}{V} above the single peak of \qty{3.1606}{V}.
:::

::: solution exr:lpl-two-pulses
(a) The input is the sum of two pulses of @eq:lpl-pulse, so its transform is the sum of two such terms. Each is multiplied by $H = 1/(1 + \tau s)$.

(b) The circuit is linear, so $v_C$ is the sum of two copies of @eq:lpl-rc-pulse. At $t = \qty{4}{ms}$ the first pulse has been decaying for \qty{2}{ms} from its peak, so it leaves $3.1606\,e^{-2} = \qty{0.4277}{V}$. The second pulse ends at that moment, and it gives its own peak, \qty{3.1606}{V}. The sum is \qty{3.5883}{V}. A train of such pulses climbs peak by peak, as @fig:lpl-exr-two-pulses shows, towards a steady pattern.
:::

::: answer exr:lpl-rl-divider
(a) $H_R = 1/(1 + sL/R)$, with the pole at $-R/L = \qty{-10000}{s^{-1}}$. (b) $v_R = 2.0\bigl(1 - e^{-t/\tau}\bigr)$ volts, with $\tau = L/R = \qty{0.1}{ms}$. (c) $H_L = sL/(R + sL)$. It has a zero at $s = 0$, so $H_L(0) = 0$ and the voltage on the coil ends at zero.
:::

::: solution exr:lpl-rl-divider
(a) The impedances $R$ and $sL$ are in series, and the resistor takes the share $R/(R + sL) = 1/(1 + sL/R)$. The pole is at $s = -R/L = -100/0.010 = \qty{-10000}{s^{-1}}$, the time constant $L/R = \qty{0.1}{ms}$.

(b) $V_R = 2/\bigl(s(1 + s L/R)\bigr) = 2/s - 2/(s + R/L)$, so $v_R = 2(1 - e^{-Rt/L})$ volts.

(c) The coil takes the share $sL/(R + sL)$. For a steady current the coil is a plain wire, with no voltage. Its step response is $2e^{-Rt/L}$ volts, which starts at the full \qty{2.0}{V} and ends at zero.
:::

::: answer exr:lpl-charged-start
(a) $V_C = v_0(s + 2\alpha)/(s^2 + 2\alpha s + \omega_0^2)$. (b) $v_C = v_0\,e^{-\alpha t}\bigl(\cos\omega_\mathrm{d}t + \tfrac{1}{3}\sin\omega_\mathrm{d}t\bigr)$. (c) Zero at \qty{0.63085}{ms}; lowest $-5e^{-\pi/3} = \qty{-1.7546}{V}$ at \qty{1.0472}{ms}. (d) $V_C = v_0/s - v_0 H_C/s$.
:::

::: solution exr:lpl-charged-start
(a) The loop holds $R$, $sL$, $1/(sC)$ and the source $v_0/s$. With $I$ the current towards the plate that starts positive, the voltages round the loop give $(R + sL)I + I/(sC) + v_0/s = 0$. So $I = -v_0 C/(LC\,s^2 + RC\,s + 1)$, and
$$ V_C = \frac{I}{sC} + \frac{v_0}{s} = \frac{v_0}{s}\Bigl(1 - \frac{1}{LC\,s^2 + RC\,s + 1}\Bigr) = \frac{v_0\,(s + 2\alpha)}{s^2 + 2\alpha s + \omega_0^2} . $$
This is @eq:lpl-free with $v'(0) = 0$.

(b) Write $s + 2\alpha = (s + \alpha) + \alpha$ over $(s + \alpha)^2 + \omega_\mathrm{d}^2$. The damped rows give $v_C = v_0\,e^{-\alpha t}\bigl(\cos\omega_\mathrm{d}t + (\alpha/\omega_\mathrm{d})\sin\omega_\mathrm{d}t\bigr)$, with $\alpha/\omega_\mathrm{d} = 1/3$.

(c) $v_C = 0$ where $\tan\omega_\mathrm{d}t = -3$, first at $\omega_\mathrm{d}t = \pi - \arctan 3 = 1.8925$, so $t = \qty{0.63085}{ms}$. The slope is $-v_0(\omega_0^2/\omega_\mathrm{d})\,e^{-\alpha t}\sin\omega_\mathrm{d}t$, which next vanishes at $t = \pi/\omega_\mathrm{d} = \qty{1.0472}{ms}$. There $v_C = -5\,e^{-\pi/3} = \qty{-1.7546}{V}$, and the charge on the plates has reversed.

(d) From (a), $V_C = v_0/s - v_0 H_C(s)/s$. The second term is the step response of @ex:lpl-rlc-step with $V_0 = v_0$. So the free ring is \qty{5}{V} minus that step, and its lowest point mirrors the peak of \qty{6.7546}{V} about \qty{5}{V}.
:::

::: hint exr:lpl-overshoot-design
In (a), the slope of the step is the impulse response, which vanishes first at $t = \pi/\omega_\mathrm{d}$. In (b), divide $\omega_\mathrm{d} = \sqrt{\omega_0^2 - \alpha^2}$ by $\alpha$. In (c), solve for $Q$ first, then use $R = \sqrt{L/C}/Q$.
:::

::: answer exr:lpl-overshoot-design
(a) The peak at $t = \pi/\omega_\mathrm{d}$ is $V_0(1 + e^{-\pi\alpha/\omega_\mathrm{d}})$. (b) $e^{-\pi/\sqrt{4Q^2 - 1}}$. (c) $Q = 0.84580$, so $R = \qty{373.88}{\Omega}$, with the peak at \qty{1.2317}{ms}.
:::

::: solution exr:lpl-overshoot-design
(a) By @ex:lpl-rlc-step, $v_C = V_0\bigl[1 - e^{-\alpha t}(\cos\omega_\mathrm{d}t + (\alpha/\omega_\mathrm{d})\sin\omega_\mathrm{d}t)\bigr]$. Its slope is $V_0(\omega_0^2/\omega_\mathrm{d})\,e^{-\alpha t}\sin\omega_\mathrm{d}t$, which first vanishes after the start at $t = \pi/\omega_\mathrm{d}$. There the cosine is $-1$ and the sine is $0$, so $v_C = V_0(1 + e^{-\pi\alpha/\omega_\mathrm{d}})$.

(b) $\omega_\mathrm{d}/\alpha = \sqrt{\omega_0^2/\alpha^2 - 1} = \sqrt{4Q^2 - 1}$, so the fraction is $e^{-\pi/\sqrt{4Q^2 - 1}}$. At \qty{200}{\Omega}, $Q = 1.5811$ and $\sqrt{4Q^2 - 1} = 3$, which gives $e^{-\pi/3} = 0.351$, as in @ex:lpl-rlc-step.

(c) Set the fraction to $0.1$: $\sqrt{4Q^2 - 1} = \pi/\ln 10 = 1.3644$, so $4Q^2 = 2.8615$ and $Q = 0.84580$. Since $Q = \omega_0 L/R = \sqrt{L/C}/R$, $R = \qty{316.23}{\Omega}/0.84580 = \qty{373.88}{\Omega}$. Then $\alpha = R/2L = \qty{1869.4}{s^{-1}}$ and $\omega_\mathrm{d} = \sqrt{\omega_0^2 - \alpha^2} = \qty{2550.6}{s^{-1}}$. The peak comes at $\pi/\omega_\mathrm{d} = \qty{1.2317}{ms}$. @fig:lpl-exr-overshoot shows that the overshoot falls steeply near \qty{374}{\Omega} and vanishes at $R_\mathrm{c}$.
:::

::: answer exr:lpl-lab-poles
(a) $\alpha = \qty{1000.1}{s^{-1}}$, $\omega_\mathrm{d} = \qty{3000.4}{s^{-1}}$, poles $(-1000.1 \pm 3000.4i)\,\unit{s^{-1}}$ and $Q = 1.581$. (b) $R = \qty{245.3}{\Omega}$ and $C = \qty{0.972}{\mu F}$.
:::

::: solution exr:lpl-lab-poles
(a) By @eq:lpl-decrement, $\alpha = \Lambda/T_\mathrm{d} = 2.0943/\qty{2.0941}{ms} = \qty{1000.1}{s^{-1}}$, and $\omega_\mathrm{d} = 2\pi/T_\mathrm{d} = \qty{3000.4}{s^{-1}}$. Then $\omega_0 = \sqrt{\alpha^2 + \omega_\mathrm{d}^2} = \qty{3162.7}{s^{-1}}$ and $Q = \omega_0/2\alpha = 1.581$.

(b) Now $\alpha = 2.6/\qty{2.12}{ms} = \qty{1226.4}{s^{-1}}$ and $\omega_\mathrm{d} = 2\pi/\qty{2.12}{ms} = \qty{2963.8}{s^{-1}}$. The total resistance is $2L\alpha = \qty{245.3}{\Omega}$. Also $\omega_0 = \sqrt{\alpha^2 + \omega_\mathrm{d}^2} = \qty{3207.5}{s^{-1}}$, so $C = 1/(L\omega_0^2) = \qty{0.972}{\mu F}$. That capacitor lies \qty{2.8}{\%} below its mark, within a usual tolerance. The extra \qty{45}{\Omega} may come from the coil's core or its wire.
:::

::: hint exr:lpl-lab-sampling
In (a), $v_C' = I/C$, with the current of @ex:lpl-rlc-current. Differentiate once more and put $t = \pi/\omega_\mathrm{d}$. In (b), put $|t - t_\mathrm{p}| = \Delta/2$.
:::

::: answer exr:lpl-lab-sampling
(a) $v_C''(t_\mathrm{p}) = -\omega_0^2 A_1$. (b) Up to $\omega_0^2\Delta^2/8 = 0.0151$, that is \qty{1.5}{\%} of $A_1$. (c) $\Delta \le \sqrt{0.008}/\omega_0 = \qty{28.3}{\mu s}$, about \qty{35}{kHz}.
:::

::: solution exr:lpl-lab-sampling
(a) By @ex:lpl-rlc-current, $v_C' = I/C = V_0(\omega_0^2/\omega_\mathrm{d})\,e^{-\alpha t}\sin\omega_\mathrm{d}t$. Its derivative is $V_0(\omega_0^2/\omega_\mathrm{d})\,e^{-\alpha t}(\omega_\mathrm{d}\cos\omega_\mathrm{d}t - \alpha\sin\omega_\mathrm{d}t)$. At $t_\mathrm{p}$ the cosine is $-1$ and the sine is $0$, so $v_C'' = -\omega_0^2 V_0 e^{-\pi\alpha/\omega_\mathrm{d}} = -\omega_0^2 A_1$. The slope is zero there, so Taylor's series gives the overshoot $A_1\bigl[1 - \tfrac{1}{2}\omega_0^2(t - t_\mathrm{p})^2\bigr]$.

(b) The highest sample lies within $\Delta/2$ of the peak. So it reads low by at most $\tfrac{1}{2}\omega_0^2(\Delta/2)^2 = \omega_0^2\Delta^2/8 = (3162.3 \times 110 \times 10^{-6})^2/8 = 0.0151$ of $A_1$. In the lab the sample at \qty{1.10}{ms} lies \qty{52.8}{\mu s} from the peak, and the formula gives $1.7546 \times 0.9861 = \qty{1.7301}{V}$, against \qty{1.7310}{V} in the model.

(c) $\omega_0^2\Delta^2/8 \le 0.001$ gives $\Delta \le \sqrt{0.008}/\omega_0 = \qty{28.3}{\mu s}$, about four times faster than analogRead. A parabola through three samples, as in @fig:lpl-exr-sampling, comes within \qty{0.2}{\%} at the slower rate.
:::
