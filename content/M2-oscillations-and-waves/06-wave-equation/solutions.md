---
title: Solutions
---

## Check yourself

::: answer chk:weq-ready
1. $\partial f/\partial x = \cos(x - 3t)$, $\partial f/\partial t = -3\cos(x - 3t)$, $\partial^2 f/\partial x^2 = -\sin(x - 3t)$ and $\partial^2 f/\partial t^2 = -9\sin(x - 3t)$.
2. $\qty{6.0}{mm} - 2 \times \qty{5.0}{mm} + \qty{2.0}{mm} = \qty{-2.0}{mm}$. The chord is at \qty{4.0}{mm} in the middle, so the middle bead is above it, by \qty{1.0}{mm}.
3. The rope holds the weight of the bag: $F_\mathrm{T} = (\qty{2.0}{kg})\,\const{g} = \qty{19.6}{N}$.
4. $y(x + a) = y(x) + a\,y'(x) + \tfrac12 a^2 y''(x) + \tfrac16 a^3 y'''(x) + \dots$
5. $\sin 0.10 = 0.0998$ and $\tan 0.10 = 0.1003$. Both differ from $0.10$ by less than 0.4 percent.
:::

::: answer chk:weq-continuum
1. The speed is within 1.6 percent for $\lambda \ge 10a = \qty{0.20}{m}$. The wave on the beads is slower, by @eq:weq-chain-speed.
2. $(1 + a)^3 - 2 + (1 - a)^3 = 6a^2$, and $a^2 y''(1) = 6a^2$. The two agree exactly, because $y'''' = 0$ for a cubic.
3. $v^2 = \kappa a^2/m = (\kappa a)/(m/a)$, and both $\kappa a$ and $m/a$ stay fixed in the limit.
:::

::: answer chk:weq-string
1. The speed grows by the factor $\sqrt{2}$. To get the old speed back, $\mu$ must double.
2. $\mu = (\qty{1.0}{kg})/(\qty{5.0}{m}) = \qty{0.20}{kg/m}$, $v = \sqrt{(\qty{80}{N})/(\qty{0.20}{kg/m})} = \qty{20}{m/s}$, and the time is $(\qty{5.0}{m})/(\qty{20}{m/s}) = \qty{0.25}{s}$.
3. The tension is the same at both ends, and the slopes are small, so that $\cos\theta_1 \approx \cos\theta_2 \approx 1$.
4. $v = \sqrt{(\qty{70e9}{Pa})/(\qty{2.70e3}{kg/m^3})} = \qty{5090}{m/s}$, a little faster than the \qty{5050}{m/s} of steel.
:::

::: answer chk:weq-dalembert
1. The shape is a function of $x + 3t$, so it moves toward $-x$ at \qty{3}{m/s}.
2. $\partial^2 y/\partial x^2 = 6(x - vt)$ and $\partial^2 y/\partial t^2 = 6v^2(x - vt)$, so $\partial^2 y/\partial t^2 = v^2\,\partial^2 y/\partial x^2$.
3. At $t = (\qty{3.0}{m})/(\qty{20}{m/s}) = \qty{0.15}{s}$.
4. The flat top is at rest. The two ramps, each $2\ell$ wide, rise at the speed $u/2$. Their momentum is $2 \times \mu(2\ell) \times u/2 = 2\mu\ell u$, the momentum that the hammer gave.
:::

::: answer chk:weq-harmonic
1. $\lambda = 2\pi/k = \qty{1.26}{m}$, $T = 2\pi/\omega = \qty{0.314}{s}$, $v = \omega/k = \qty{4.0}{m/s}$, toward $+x$.
2. The pieces at the crests and the troughs, because their acceleration is $\partial^2 y/\partial t^2 = -\omega^2 y$.
3. A third of the wavelength, and the same speed.
4. $y = \operatorname{Re}\left(\tilde{y}\,e^{i(\omega t + kx)}\right)$ with $\tilde{y} = A$. It is a shape $g(x + vt)$, so it moves toward $-x$.
:::

::: answer chk:weq-linearity
1. All of it is kinetic. The string is straight, so it is not stretched, but its pieces move fast there.
2. The error is $1 - \cos\theta$ with $\tan\theta = 0.2$: $1 - 1/\sqrt{1.04} = 0.019$, or 1.9 percent.
3. $\sqrt{1.096} = 1.047$, so the speed rises by 4.7 percent.
:::

::: answer chk:weq-pulse-speed
1. By @eq:weq-lab-line, $v^2$ is proportional to $F_\mathrm{T}$. Its plot is a straight line through the origin, which is easy to test and to fit. A plot of $v$ against $F_\mathrm{T}$ is a curve.
2. Each tension is 2 percent too large, so each point moves 2 percent to the right. The slope falls by the factor $1/1.02$, and $\mu = 1/\text{slope}$ comes out 2 percent too large.
3. $v = \sqrt{(\qty{40}{N})/(\qty{0.080}{kg/m})} = \qty{22.4}{m/s}$. The time is $(\qty{2.00}{m})/(\qty{22.4}{m/s}) = \qty{0.0893}{s}$, which is $0.0893 \times 240 = 21.4$ frames.
:::

## Exercises

::: answer exr:weq-necklace
(a) $\mu = \qty{0.050}{kg/m}$, $v = \qty{9.90}{m/s}$. (b) $\kappa = \qty{245}{N/m}$, $2\sqrt{\kappa/m} = \qty{990}{rad/s}$. (c) \qty{9.74}{m/s} and \qty{48.7}{Hz}, against \qty{9.90}{m/s} and \qty{49.5}{Hz} on the smooth string.
:::

::: solution exr:weq-necklace
(a) $\mu = m/a = (\qty{1.0e-3}{kg})/(\qty{0.020}{m}) = \qty{0.050}{kg/m}$, and $v = \sqrt{(\qty{4.9}{N})/(\qty{0.050}{kg/m})} = \qty{9.90}{m/s}$. (b) Each length of thread acts as a link with $\kappa = F_\mathrm{T}/a = (\qty{4.9}{N})/(\qty{0.020}{m}) = \qty{245}{N/m}$. Then $2\sqrt{\kappa/m} = 2\sqrt{(\qty{245}{N/m})/(\qty{1.0e-3}{kg})} = \qty{990}{rad/s}$, which is \qty{158}{Hz}. (c) $ka = 2\pi a/\lambda = 2\pi \times 0.020/0.20 = 0.628$, so $ka/2 = 0.314$ and $\sin(ka/2)/(ka/2) = 0.309/0.314 = 0.984$. The speed is $0.984 \times \qty{9.90}{m/s} = \qty{9.74}{m/s}$, and the frequency is $(\qty{9.74}{m/s})/(\qty{0.20}{m}) = \qty{48.7}{Hz}$. On the smooth string the frequency is $(\qty{9.90}{m/s})/(\qty{0.20}{m}) = \qty{49.5}{Hz}$. The wave spans ten beads, and the necklace is 1.6 percent slow, as @sec:weq-continuum found.
:::

::: answer exr:weq-dimensions
(a) $p = \tfrac12$, $q = -\tfrac12$, $r = 0$. (b) $A/L$ has no units, so $v = C\sqrt{F_\mathrm{T}/\mu}\;\phi(A/L)$ for any function $\phi$. The linearity of @eq:weq-string rules out the dependence: $2y$ moves as $y$ does.
:::

::: solution exr:weq-dimensions
(a) The units are $\mathrm{m\,s^{-1}} = (\mathrm{kg\,m\,s^{-2}})^{p}\,(\mathrm{kg\,m^{-1}})^{q}\,\mathrm{m}^{r}$. The powers of the second give $-2p = -1$, so $p = \tfrac12$. The powers of the kilogram give $p + q = 0$, so $q = -\tfrac12$. The powers of the metre give $p - q + r = 1$, so $r = 0$. The units by themselves show that $v = C\sqrt{F_\mathrm{T}/\mu}$, and the derivation gives $C = 1$. (b) With $L$ there is a pure number $A/L$, and every function of it has no units. So the units allow $v = C\sqrt{F_\mathrm{T}/\mu}\;\phi(A/L)$. @sec:weq-string rules out the dependence on $A$: if $y(x, t)$ solves @eq:weq-string, so does $2y(x, t)$, so a pulse twice as tall moves at the same speed. That argument holds only while the slopes are small.
:::

::: answer exr:weq-guitar-strings
(a) 16. (b) 4. (c) The ratio is 4.7. The wound wire leaves gaps, so the low string is less dense than solid steel, and the low string has a little more tension.
:::

::: solution exr:weq-guitar-strings
(a) For the same $L$, the frequency is proportional to $v = \sqrt{F_\mathrm{T}/\mu}$. The ratio of the frequencies is $329.6/82.4 = 4.0$, so with the same tension the ratio of $\mu$ is $4.0^2 = 16$. (b) For one material $\mu = \rho\pi d^2/4$, so $d$ is proportional to $\sqrt{\mu}$, and the ratio of the diameters is $\sqrt{16} = 4$. (c) $1.17/0.25 = 4.7$. The wound wire is round and does not fill its layer, so the mean density of the low string is less than the density of solid steel. A string of lower density needs a larger diameter for the same $\mu$. Also, the tensions are only almost equal. In common sets the low string has a little more tension than the high string, and a higher tension needs a larger $\mu$ for the same frequency.
:::

::: answer exr:weq-rail
(a) \qty{2.38}{ms} through the rail, \qty{35.0}{ms} through the air, \qty{32.6}{ms} apart. (b) At least \qty{36.8}{m}.
:::

::: solution exr:weq-rail
(a) Steel carries sound at \qty{5050}{m/s} by @eq:weq-rod-speed, so the sound through the rail takes $(\qty{12}{m})/(\qty{5050}{m/s}) = \qty{2.38}{ms}$. The sound through the air takes $(\qty{12}{m})/(\qty{343}{m/s}) = \qty{35.0}{ms}$. The gap is $\qty{35.0}{ms} - \qty{2.38}{ms} = \qty{32.6}{ms}$. (b) At the distance $D$ the gap is $D(1/v_\mathrm{air} - 1/v_\mathrm{rail}) = D \times (\qty{2.915e-3}{s/m} - \qty{0.198e-3}{s/m}) = D \times \qty{2.717e-3}{s/m}$. For a gap of \qty{0.10}{s}, $D = (\qty{0.10}{s})/(\qty{2.717e-3}{s/m}) = \qty{36.8}{m}$.
:::

::: answer exr:weq-read-wave
(a) $A = \qty{1.5}{cm}$, $\lambda = \qty{0.80}{m}$, $T = \qty{0.20}{s}$, $k = \qty{7.85}{rad/m}$, $\omega = \qty{31.4}{rad/s}$, $v = \qty{4.0}{m/s}$. (b) Toward $-x$. (c) $y = (\qty{1.5}{cm})\sin(kx + \omega t)$. (d) \qty{0.471}{m/s}.
:::

::: solution exr:weq-read-wave
(a) The crests are at \qty{1.5}{cm}, so $A = \qty{1.5}{cm}$. The snapshot repeats every \qty{0.80}{m} and the history every \qty{0.20}{s}. So $k = 2\pi/\lambda = \qty{7.85}{rad/m}$, $\omega = 2\pi/T = \qty{31.4}{rad/s}$ and $v = \lambda/T = \qty{4.0}{m/s}$. (b) At $x = 0$ and $t = 0$ the snapshot rises, so $\partial y/\partial x > 0$, and the history rises, so $\partial y/\partial t > 0$. A wave to $+x$ has $\partial y/\partial t = -v\,\partial y/\partial x$, with opposite signs. Here the signs are the same, so $\partial y/\partial t = +v\,\partial y/\partial x$, and the wave moves toward $-x$. (c) The snapshot is $(\qty{1.5}{cm})\sin kx$, and a shape that moves toward $-x$ is a function of $x + vt$. So $y = (\qty{1.5}{cm})\sin(k(x + vt)) = (\qty{1.5}{cm})\sin(kx + \omega t)$. At $x = 0$ this gives $(\qty{1.5}{cm})\sin\omega t$, the history in the figure. (d) $A\omega = \qty{0.015}{m} \times \qty{31.4}{rad/s} = \qty{0.471}{m/s}$.
:::

::: answer exr:weq-which-solve
(a) Yes. (b) Yes. (c) Yes. (d) No. (e) Yes.
:::

::: solution exr:weq-which-solve
With $v = 2$, a solution must have $\partial^2 y/\partial t^2 = 4\,\partial^2 y/\partial x^2$. (a) It is $f(x - 2t)$ with $f(\xi) = \xi^2$. (b) $\sin x\cos 2t = \tfrac12\sin(x - 2t) + \tfrac12\sin(x + 2t)$. (c) $x^2 + 4t^2 = \tfrac12(x - 2t)^2 + \tfrac12(x + 2t)^2$. Directly: $\partial^2 y/\partial t^2 = 8$ and $4\,\partial^2 y/\partial x^2 = 4 \times 2 = 8$. (d) Here $\partial^2 y/\partial x^2 = (4x^2 - 2)\,y$ and $\partial^2 y/\partial t^2 = (8 + 64t^2)\,y$. At $x = t = 0$, $4\,\partial^2 y/\partial x^2 = -8y$ but $\partial^2 y/\partial t^2 = +8y$. So it is not a solution. (e) It is $g(x + 2t)$ with $g(\eta) = \ln\eta$.
:::

::: answer exr:weq-one-way
(b) $u_0 = -vh/w$ on the rising side, $-w < x < 0$, and $u_0 = +vh/w$ on the falling side, $0 < x < w$. The front of the pulse, on the right, moves up. (c) The pulse moves only to $-x$.
:::

::: solution exr:weq-one-way
(a) A pulse that moves only to $+x$ has $g$ constant in @eq:weq-general, so $g'(x) = 0$. From @der:weq-initial, $g(x) = \tfrac12 y_0(x) + \frac{1}{2v}\int_0^x u_0(x')\,\mathrm{d}x' + C/2$, so $g'(x) = \tfrac12 y_0'(x) + u_0(x)/(2v)$. This is zero when $u_0 = -v\,y_0'$. (b) The triangle has the slope $h/w$ for $-w < x < 0$ and $-h/w$ for $0 < x < w$. So $u_0 = -vh/w$ on the left side, which moves down, and $u_0 = +vh/w$ on the right side, which moves up. The string rises in front of the pulse and falls behind it, as @fig:weq-piece-motion shows for a harmonic wave. (c) With $u_0 = +v\,y_0'$, $f'(x) = \tfrac12 y_0' - u_0/(2v) = 0$. Then $f$ is constant, and the whole pulse moves to $-x$.
:::

::: answer exr:weq-meet
(a) At \qty{0.75}{s} the string has straight pieces through the points $(-0.75, 0)$, $(-0.25, 2.0)$, $(0.25, -1.0)$ and $(0.75, 0)$, with $x$ in metres and $y$ in centimetres. At \qty{1.0}{s} it is one upward triangle, \qty{1.0}{cm} tall, from $x = \qty{-0.50}{m}$ to \qty{0.50}{m}. At \qty{2.0}{s} the two pulses have their first shapes, the upward one centred at \qty{1.0}{m} and the downward one at \qty{-1.0}{m}. (b) The left half moves down at \qty{6.0}{cm/s} and the right half moves up at \qty{6.0}{cm/s}.
:::

::: solution exr:weq-meet
(a) At \qty{0.75}{s} the upward pulse is centred at \qty{-0.25}{m} and spans $-0.75$ to $0.25$, and the downward pulse is centred at \qty{0.25}{m} and spans $-0.25$ to $0.75$. Each is straight between its corners, so the sum is straight between the corners of both. The sum is 0 at $x = -0.75$, \qty{2.0}{cm} at $-0.25$, where the downward pulse begins, $0 - \qty{1.0}{cm} = \qty{-1.0}{cm}$ at $0.25$, and 0 at $0.75$. At \qty{1.0}{s} both are centred at $x = 0$, and the sum is a triangle of height $\qty{2.0}{cm} - \qty{1.0}{cm} = \qty{1.0}{cm}$. At \qty{2.0}{s} they no longer overlap. (b) For a pulse that moves to $+x$, $\partial y/\partial t = -v\,\partial y/\partial x$, and for a pulse that moves to $-x$, $\partial y/\partial t = +v\,\partial y/\partial x$. On the left half the upward pulse has the slope $+\qty{4.0}{cm/m}$, so it gives $-\qty{4.0}{cm/s}$. The downward pulse has the slope $-\qty{2.0}{cm/m}$ there, so it gives $-\qty{2.0}{cm/s}$. The sum is $-\qty{6.0}{cm/s}$. On the right half both slopes change sign, and the sum is $+\qty{6.0}{cm/s}$.
:::

::: answer exr:weq-sharp
(b) $h = \qty{4.6}{mm}$. (c) 0.13 percent. The nylon string keeps its pitch better.
:::

::: solution exr:weq-sharp
(a) The frequency is proportional to $v$, so to $F_\mathrm{T}^{1/2}$. For a small change, $\Delta f/f = \tfrac12\,\Delta F_\mathrm{T}/F_\mathrm{T}$. (b) A note 1 percent sharp needs $\Delta F_\mathrm{T} = 0.02 \times \qty{70}{N} = \qty{1.4}{N}$. With $YA_\mathrm{c} = \qty{1.414e4}{N}$ from @sec:weq-linearity, @eq:weq-tension-rise gives
$$ h = L\sqrt{\frac{\Delta F_\mathrm{T}}{2YA_\mathrm{c}}} = \qty{0.65}{m} \times \sqrt{\frac{\qty{1.4}{N}}{2 \times \qty{1.414e4}{N}}} = \qty{4.6e-3}{m} . $$
(c) For the nylon string $A_\mathrm{c} = \pi(\qty{0.70e-3}{m})^2/4 = \qty{3.85e-7}{m^2}$ and $YA_\mathrm{c} = \qty{4.0e9}{Pa} \times \qty{3.85e-7}{m^2} = \qty{1540}{N}$. The pull of \qty{4.6}{mm} gives $\Delta F_\mathrm{T} = \qty{1540}{N} \times 2 \times (\qty{4.6e-3}{m})^2/(\qty{0.65}{m})^2 = \qty{0.154}{N}$, which is 0.26 percent of \qty{60}{N}. The pitch rises by half of that, 0.13 percent. The rise is set by $YA_\mathrm{c}/F_\mathrm{T}$, which is 202 for the steel string and 26 for the nylon string. A soft string keeps its pitch better.
:::

::: answer exr:weq-lab-weight
(a) $\mu = \qty{0.0823}{kg/m}$, 2.9 percent above the kitchen scale. (b) About 0.96 in each row. (c) A pulley that turns freely in place of the broom handle.
:::

::: solution exr:weq-lab-weight
(a) $\mu = 1/(\qty{12.15}{m/kg}) = \qty{0.0823}{kg/m}$, with a standard error of $\qty{0.0823}{kg/m} \times 0.16/12.15 = \qty{0.0011}{kg/m}$. The kitchen scale gives \qty{0.0800}{kg/m}, which is 2.9 percent lower and about two standard errors away. Each tension is too large, so each point is too far to the right, and the slope is too small. (b) The ratios are $0.96/1.00 = 0.96$, $1.91/2.00 = 0.955$, $2.88/3.00 = 0.96$, $3.86/4.00 = 0.965$ and $4.80/5.00 = 0.96$. The tension in the level part is about 4 percent smaller than the weight at every load. Friction where the rope turns over the broom handle holds this part of the weight. A friction force that grows in proportion to the load changes all the tensions by the same fraction, so the points still lie on a line through the origin, and only the slope is wrong. A straight line does not show this error, and only a second measurement of $\mu$ finds it. (c) Lay the rope over a pulley that turns freely on its axle, such as the wheel of a clothesline. Then the tension is the same on both sides of the pulley, and equal to the weight of the load at rest.
:::

::: answer exr:weq-grid-exact
(c) $\Delta t \le \qty{5.0e-5}{s}$.
:::

::: solution exr:weq-grid-exact
(a) With $v\,\Delta t/\Delta x = 1$ the rule is $y_j^{n+1} = 2y_j^n - y_j^{n-1} + y_{j+1}^n - 2y_j^n + y_{j-1}^n$. The terms in $2y_j^n$ cancel, and $y_j^{n+1} + y_j^{n-1} = y_{j+1}^n + y_{j-1}^n$. (b) With $v\,\Delta t = \Delta x$, $f(j\,\Delta x - nv\,\Delta t) = f((j - n)\,\Delta x)$, which depends only on $j - n$. Write it $F_{j-n}$. The left side of (a) is $F_{j-n-1} + F_{j-n+1}$, and the right side is $F_{j+1-n} + F_{j-1-n}$, the same two terms. For $g$, the value depends only on $j + n$. Write it $G_{j+n}$. The left side is $G_{j+n+1} + G_{j+n-1}$, and the right side is $G_{j+1+n} + G_{j-1+n}$, again the same. The rule is linear, so the sum $f + g$ obeys it too. So the grid gives d'Alembert's solution at its points with no error at all, the result of @sim:weq-string. (c) $\Delta x = (\qty{1.0}{m})/200 = \qty{5.0e-3}{m}$, and $\Delta t \le \Delta x/v = (\qty{5.0e-3}{m})/(\qty{100}{m/s}) = \qty{5.0e-5}{s}$.
:::

::: answer exr:weq-hammer-energy
(a) $\mu\ell u^2$, all kinetic. (b) The kinetic energy is $\tfrac12\mu\ell u^2$ and the potential energy is $\tfrac12\mu\ell u^2$. (c) The total is the same; at a late time it is shared equally.
:::

::: hint exr:weq-hammer-energy
For (a), only the struck length $2\ell$ moves, and it has no slope yet. For (b), each ramp moves up at $u/2$ and rises by $u\ell/v$ over its length $2\ell$. Use $F_\mathrm{T} = \mu v^2$.
:::

::: solution exr:weq-hammer-energy
(a) At the start the string is straight, and the length $2\ell$ moves at $u$. The energy is $\tfrac12\mu u^2 \times 2\ell = \mu\ell u^2$. (b) At a late time the flat top is at rest and has no slope, so it has no energy. Each ramp is $2\ell$ long and moves up at $u/2$, so the two ramps have the kinetic energy $2 \times \tfrac12\mu(u/2)^2 \times 2\ell = \tfrac12\mu\ell u^2$. Each ramp rises by $u\ell/v$ over the length $2\ell$, so its slope is $u/(2v)$. The two ramps have the potential energy $2 \times \tfrac12 F_\mathrm{T}\,(u/2v)^2 \times 2\ell = F_\mathrm{T}\ell u^2/(2v^2)$. With $F_\mathrm{T} = \mu v^2$ this is $\tfrac12\mu\ell u^2$. (c) The sum is $\mu\ell u^2$, the energy that the hammer gave. Energy is conserved, and in a pulse that moves one way the kinetic and the potential energy are equal, because $\partial y/\partial t = \pm v\,\partial y/\partial x$.
:::

::: answer exr:weq-spring-mass
(d) $\beta = 0.8603$, $\omega^2 = 0.7401\,k_\mathrm{s}/m$, and the effective mass is $0.351M$, 5 percent more than $M/3$.
:::

::: hint exr:weq-spring-mass
In (b), $\partial^2 s/\partial t^2 = -\omega^2 s$ at $x = L$, and $\partial s/\partial x = kB\cos(kL)\cos(\omega t)$. Divide the two sides by $B\cos(\omega t)$. In (d), $\beta\tan\beta$ grows with $\beta$, so try values between 0.8 and 0.9.
:::

::: solution exr:weq-spring-mass
(a) The spring obeys the wave equation with $v = L\sqrt{k_\mathrm{s}/M}$ (@eq:weq-spring-speed). For $s = B\sin(kx)\cos(\omega t)$, $\partial^2 s/\partial t^2 = -\omega^2 s$ and $\partial^2 s/\partial x^2 = -k^2 s$, so the equation holds when $\omega^2 = v^2k^2$. At $x = 0$, $\sin 0 = 0$. (b) Newton's second law for the body at $x = L$ is $m\,\partial^2 s/\partial t^2 = -k_\mathrm{s}L\,\partial s/\partial x$. This gives $-m\omega^2 B\sin(kL) = -k_\mathrm{s}LkB\cos(kL)$, so $\tan\beta = k_\mathrm{s}\beta/(m\omega^2)$ with $\beta = kL$. Also $\beta = \omega L/v = \omega\sqrt{M/k_\mathrm{s}}$, so $\omega^2 = \beta^2 k_\mathrm{s}/M$. Put this in: $\tan\beta = M/(m\beta)$, or $\beta\tan\beta = M/m$. (c) With $\tan\beta \approx \beta + \beta^3/3$, $\beta^2(1 + \beta^2/3) = M/m$. Then $\omega^2 = \beta^2 k_\mathrm{s}/M = k_\mathrm{s}/(m(1 + \beta^2/3))$, and $m\beta^2 \approx M$ to the first order, so $\omega^2 \approx k_\mathrm{s}/(m + M/3)$. (d) $\beta = 0.86$ gives $\beta\tan\beta = 0.999$, and $\beta = 0.861$ gives $1.002$, so $\beta = 0.8603$. Then $\omega^2 = \beta^2 k_\mathrm{s}/M = 0.7401\,k_\mathrm{s}/m$. Write $\omega^2 = k_\mathrm{s}/(m + m_\mathrm{eff})$: $m_\mathrm{eff} = m/0.7401 - m = 0.351m = 0.351M$. The rule $M/3$ is 5 percent low for a spring as heavy as its load.
:::
