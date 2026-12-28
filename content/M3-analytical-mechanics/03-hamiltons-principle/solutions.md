---
title: Solutions
---

## Check yourself

::: answer chk:act-ready
1. $\int_0^T t(T - t)\,\mathrm{d}t = T^3/2 - T^3/3 = T^3/6$, and $\int_0^T (T - 2t)^2\,\mathrm{d}t = T^3/3$.
2. It returns after $T = 2v_0/g$, so $v_0 = \tfrac12 gT = \qty{4.91}{m/s}$. Its greatest height is $v_0^2/(2g) = gT^2/8 = \qty{1.23}{m}$.
3. Both are $T/2$: they add up to $T$, and they are equal by the symmetry of the half wave.
4. $\mathcal{L} = \tfrac12 m\dot x^2 - \tfrac12 kx^2$, so $m\ddot x + kx = 0$.
5. After half a period, \qty{1.0}{s}. No: $x = (v_0/\omega_0)\sin\omega_0 t$ is zero at $t = \pi/\omega_0$ for every $v_0$.
:::

::: answer chk:act-action
1. A joule is $\mathrm{kg\,m^2/s^2}$, so a joule second is $\mathrm{kg\,m^2/s}$, the unit of $mvr$.
2. With $v_x = 0$ and $a = 1$, $S = -mg^2T^3/24 = \qty{-4.81}{J.s}$. A ball held still at the height of the hand has $K = U = 0$, so $S = 0$. The true path has the smaller action.
3. $\qty{0.370}{J.s/m^2} \times (\qty{0.20}{m})^2 = \qty{0.0148}{J.s}$.
4. Every path has the same motion across, $x = v_xt$, and the across part of $K$ does not depend on the height.
:::

::: answer chk:act-principle
1. The paths must start and end where the motion does, at the given times. If $\eta$ were not zero there, the term $[(\partial\mathcal{L}/\partial\dot q)\,\eta]$ at the ends would survive.
2. $\partial\mathcal{L}/\partial x = -kx$ and $\frac{\mathrm{d}}{\mathrm{d}t}(\partial\mathcal{L}/\partial\dot x) = m\ddot x$, so $m\ddot x = -kx$.
3. $\delta S = +\qty{0.937}{J.s/m} \times \qty{0.010}{m} = \qty{0.0094}{J.s}$: the action rises.
4. $v_x = \qty{6.0}{m}/\qty{1.2}{s} = \qty{5.0}{m/s}$ across, and $\tfrac12 gT = \qty{5.89}{m/s}$ up.
:::

::: answer chk:act-minimum
1. For $U = mgz$, $U'' = 0$, so the change is $\tfrac12 m\int\dot\eta^2\,\mathrm{d}t$, positive for every bend and every time of flight.
2. Half a period of small swings, $\pi\sqrt{l/g} = \qty{1.00}{s}$.
3. The bend $n$ lowers the action if $n < \omega_0 T/\pi$. For $T = \qty{1.5}{s}$ only $n = 1$ does; for $T = \qty{2.5}{s}$, $n = 1$ and $n = 2$ do.
4. At $x = 0$, after half a period, $t = \qty{1.0}{s}$, whatever their speeds.
:::

::: answer chk:act-why
1. $\varepsilon_\hbar = \sqrt{4\hbar T/(\pi^2 m)}$ with $m = \qty{1.0e-9}{kg}$ gives \qty{2.1e-13}{m}, a five-hundredth of the size of an atom.
2. $S/h = \qty{0.599}{J.s}/\qty{6.63e-34}{J.s} = 9.0 \times 10^{32}$ turns.
3. Far from the stationary path the action changes by many $\hbar$ between neighbouring paths, so their arrows point every way. Near it the action has no first-order change, so neighbouring arrows point nearly the same way.
4. The true path is stationary, not always least. A principle of paths says only that the first-order change is zero.
:::

## Exercises

::: answer exr:act-earth-orbit
(a) \qty{2.5e41}{J.s}. (b) $2.4 \times 10^{75}\,\hbar$.
:::

::: solution exr:act-earth-orbit
(a) The kinetic energy is $\tfrac12 Mv^2 = \tfrac12 (\qty{5.97e24}{kg})(\qty{2.98e4}{m/s})^2 = \qty{2.65e33}{J}$. With $U = -2K$, $\mathcal{L} = K - U = 3K$, the same at every instant. So $S = 3KT = 3 \times \qty{2.65e33}{J} \times \qty{3.156e7}{s} = \qty{2.5e41}{J.s}$. (b) Divide by \qty{1.055e-34}{J.s}: $2.4 \times 10^{75}$. The orbit of the Earth is as far from quantum mechanics as anything can be.
:::

::: answer exr:act-triangle
(a) $S = 2mh^2/T - \tfrac12 mghT$. (b) $h = gT^2/8 = \qty{1.23}{m}$, and $S = -mg^2T^3/32 = \qty{-0.451}{J.s}$. (c) The true path has \qty{-0.601}{J.s}, which is \qty{0.150}{J.s} lower.
:::

::: solution exr:act-triangle
(a) The speed is $2h/T$ on both halves, so $\int\dot z^2\,\mathrm{d}t = 4h^2/T$. The height rises and falls along straight lines, so its mean is $h/2$ and $\int z\,\mathrm{d}t = hT/2$. Then $S = \tfrac12 m(4h^2/T) - mg(hT/2) = 2mh^2/T - \tfrac12 mghT$. (b) $\mathrm{d}S/\mathrm{d}h = 4mh/T - \tfrac12 mgT = 0$ gives $h = gT^2/8$, the top of the true path. Then $S = 2m g^2T^3/64 - mg^2T^3/16 = -mg^2T^3/32$. With $m = \qty{0.15}{kg}$ and $T = \qty{1.0}{s}$ this is \qty{-0.451}{J.s}. (c) The true path has $-mg^2T^3/24 = \qty{-0.601}{J.s}$. Even the best path of this shape loses to the parabola, as Hamilton's principle says it must.
:::

::: answer exr:act-wrong-sign
(a) $\ddot z = +g$. (b) It would speed up upward, away from the ground, at \const{g}.
:::

::: solution exr:act-wrong-sign
(a) With $\mathcal{L}' = \tfrac12 m\dot z^2 + mgz$, $\partial\mathcal{L}'/\partial z = +mg$ and $\frac{\mathrm{d}}{\mathrm{d}t}(\partial\mathcal{L}'/\partial\dot z) = m\ddot z$, so $m\ddot z = +mg$. (b) The ball would never come down: it would gain speed upward as fast as a real ball gains it downward. The sign of $U$ in $\mathcal{L}$ is what makes the force point down the slope of the potential.
:::

::: answer exr:act-lemma
(c) $f = 0$ at every time between the ends.
:::

::: solution exr:act-lemma
(a) Since $f$ is continuous and $f(t_0) > 0$, it stays above $\tfrac12 f(t_0)$ on some span $a < t < b$ around $t_0$. (b) The function $(t - a)^2(b - t)^2$ and its first derivative are zero at $a$ and at $b$. So $\eta$ and $\dot\eta$ are continuous across the ends of the span, which is all that the integration by parts needs. On the span both $f$ and $\eta$ are positive, and outside it $\eta = 0$, so $\int f\eta\,\mathrm{d}t > 0$. This contradicts the assumption. (c) So $f(t_0) > 0$ is impossible, and the same argument with $-f$ rules out $f(t_0) < 0$. Hence $f = 0$ everywhere between the ends.
:::

::: answer exr:act-free-end
(b) $z = gTt - \tfrac12 gt^2$: the ball starts at $gT = \qty{7.85}{m/s}$ and is at its top, \qty{3.14}{m}, at $T$. (c) $S(v_0) = \tfrac12 mv_0^2 T - mgv_0T^2 + \tfrac13 mg^2T^3$, smallest at $v_0 = gT$, with $S = -mg^2T^3/6 = \qty{-1.23}{J.s}$.
:::

::: hint exr:act-free-end
Repeat the derivation of @der:act-euler-lagrange, but keep the bracket at $t_2$, where $\eta(t_2)$ need not be zero. Bends with $\eta(t_2) = 0$ are still allowed, and they give Lagrange's equation. Then the bracket must vanish by itself. For (b), $\partial\mathcal{L}/\partial\dot z = m\dot z$.
:::

::: solution exr:act-free-end
(a) With $\eta(t_1) = 0$ only, the integration by parts leaves $\delta S = \varepsilon(\partial\mathcal{L}/\partial\dot q)\,\eta\,|_{t_2} + \varepsilon\int(\partial\mathcal{L}/\partial q - \frac{\mathrm{d}}{\mathrm{d}t}\partial\mathcal{L}/\partial\dot q)\,\eta\,\mathrm{d}t$. Bends with $\eta(t_2) = 0$ are among the allowed ones, and they make the integral vanish only if Lagrange's equation holds. Then a bend with $\eta(t_2) \ne 0$ leaves the first term, which vanishes for all such bends only if $\partial\mathcal{L}/\partial\dot q = 0$ at $t_2$. (b) Lagrange's equation gives $\ddot z = -g$, so $z = v_0 t - \tfrac12 gt^2$. The end condition is $m\dot z(T) = 0$, so $v_0 = gT = \qty{7.85}{m/s}$ for $T = \qty{0.80}{s}$. The height at $T$ is $\tfrac12 gT^2 = \qty{3.14}{m}$, the top of the throw. (c) With $\dot z = v_0 - gt$, $\int_0^T\dot z^2\,\mathrm{d}t = v_0^2T - v_0gT^2 + \tfrac13 g^2T^3$ and $\int_0^T z\,\mathrm{d}t = \tfrac12 v_0T^2 - \tfrac16 gT^3$. So $S = \tfrac12 mv_0^2T - mgv_0T^2 + \tfrac13 mg^2T^3$. Its slope $mT(v_0 - gT)$ is zero at $v_0 = gT$, and its second derivative $mT$ is positive, so this is a minimum. There $S = -\tfrac16 mg^2T^3 = \qty{-1.23}{J.s}$ for $m = \qty{0.15}{kg}$.
:::

::: answer exr:act-pendulum-focus
(a) $\pi\sqrt{l/g} = \qty{0.709}{s}$. (b) A saddle, since it ends after the first kinetic focus.
:::

::: solution exr:act-pendulum-focus
(a) For small swings $\omega_0 = \sqrt{g/l} = \qty{4.43}{rad/s}$, and the first focus comes after half a period, $\pi/\omega_0 = \qty{0.709}{s}$. All small swings that leave the lowest point at the same time are back there together after this time. (b) The path of \qty{1.0}{s} runs past the focus, so the bend $\sin(\pi t/T)$ lowers its action, by @eq:act-osc-bend with $\omega_0 T = 4.43 > \pi$. Its action is a saddle, not a minimum.
:::

::: answer exr:act-osc-action
(c) The true path has $S = 0$, and the straight path has $S = \qty{0.00178}{J.s}$. (d) The swing grows without limit, and $S$ falls without limit; at half a period no true path reaches $X \ne 0$.
:::

::: hint exr:act-osc-action
For (b), write $\dot x^2 = \frac{\mathrm{d}}{\mathrm{d}t}(x\dot x) - x\ddot x$ and use $\ddot x = -\omega_0^2 x$. Then the integrand is a total derivative, and only the ends count. For the straight path use $\int_0^T t^2\,\mathrm{d}t = T^3/3$.
:::

::: solution exr:act-osc-action
(a) The solutions of $\ddot x = -\omega_0^2 x$ with $x(0) = 0$ are $x = A\sin\omega_0 t$. The end $x(T) = X$ gives $A = X/\sin\omega_0 T$, which exists if $\sin\omega_0 T \ne 0$. (b) Along a true path, $\dot x^2 = \frac{\mathrm{d}}{\mathrm{d}t}(x\dot x) + \omega_0^2 x^2$. So $\mathcal{L} = \tfrac12 m\dot x^2 - \tfrac12 m\omega_0^2 x^2 = \tfrac12 m\,\frac{\mathrm{d}}{\mathrm{d}t}(x\dot x)$, and $S = \tfrac12 m\,x\dot x\,|_0^T = \tfrac12 mX\dot x(T)$. With $\dot x(T) = X\omega_0\cos\omega_0 T/\sin\omega_0 T$ this is $\tfrac12 m\omega_0 X^2\cot\omega_0 T$. (c) Here $\omega_0 T = \pi/2$ and $\cot(\pi/2) = 0$, so $S = 0$. The straight path has $\dot x = X/T$, and $S = \tfrac12 mX^2/T - \tfrac16 m\omega_0^2X^2T = \qty{0.0100}{J.s} - \qty{0.00822}{J.s} = \qty{0.00178}{J.s}$. The true path has the smaller action, since $T$ is shorter than half a period. (d) As $\omega_0 T$ approaches $\pi$, $\sin\omega_0 T$ goes to zero. The true path swings out further and further before it comes back to $X$, and $\cot\omega_0 T$ falls toward minus infinity. At half a period every true path from $x = 0$ is back at $x = 0$, the kinetic focus, and none reaches $X \ne 0$.
:::

::: answer exr:act-mixed-bend
(b) $\varepsilon_2/\varepsilon_1 = \pm 0.415$. (c) Along the two dashed lines through the centre of @fig:act-saddle (b), between the hyperbolas.
:::

::: solution exr:act-mixed-bend
(a) The cross terms hold $\int_0^T\sin(\pi t/T)\sin(2\pi t/T)\,\mathrm{d}t$ and $\int_0^T\cos(\pi t/T)\cos(2\pi t/T)\,\mathrm{d}t$, which are both zero, as for the Fourier series. So $\Delta S = \Delta S_1 + \Delta S_2$. (b) By @eq:act-osc-bend with $m = \qty{1.0}{kg}$, $\omega_0 = \pi$ in $\mathrm{rad/s}$ and $T = \qty{1.2}{s}$, $\Delta S = -0.905\,\varepsilon_1^2 + 5.26\,\varepsilon_2^2$ in $\mathrm{J\,s/m^2}$. It is zero for $\varepsilon_2/\varepsilon_1 = \pm\sqrt{0.905/5.26} = \pm 0.415$. (c) These are the two straight lines through the saddle, where the action neither rises nor falls.
:::

::: answer exr:act-globe
(a) $200^\circ$ to the east and $160^\circ$ to the west. (c) The point opposite the first town, $180^\circ$ to the east.
:::

::: solution exr:act-globe
(a) The two ways along the equator add up to $360^\circ$, so the western way is $160^\circ$. (b) The eastern way runs past the point opposite the first town. All great circles from the first town meet again there. So a small bend of the way near that point costs nothing at the second order, and past it bends shorten the way. (c) The point opposite the first town, $180^\circ$ along, is the focus of the great circles from the start. The end of half a period plays the same part for the oscillator.
:::

::: answer exr:act-buckyball
(a) \qty{4.2e-7}{m}. (b) About 400 times the size of the molecule. (c) Yes.
:::

::: solution exr:act-buckyball
(a) The flight lasts $T = \qty{1.0}{m}/\qty{200}{m/s} = \qty{5.0e-3}{s}$. Then $\varepsilon_\hbar = \sqrt{4\hbar T/(\pi^2 m)} = \sqrt{4 \times \qty{1.055e-34}{J.s} \times \qty{5.0e-3}{s}/(9.87 \times \qty{1.2e-24}{kg})} = \qty{4.2e-7}{m}$. (b) This is about 400 times the size of the molecule. (c) The paths that add up spread over far more than the molecule itself. So a molecule sent through two slits a few hundred nanometres apart can go through both. Such molecules do show the stripes of interference.
:::
