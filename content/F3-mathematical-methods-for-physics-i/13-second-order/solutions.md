---
title: Solutions
---

## Check yourself

::: answer chk:sod-ready
1. $e^{-t}(\cos 2t + i\sin 2t)$.
2. $\lvert 3 + 4i \rvert = 5$ and $\arg(3 + 4i) = \arctan(4/3) = \qty{0.9273}{rad}$; $1/(3 + 4i)$ has the modulus $0.2$ and the argument $\qty{-0.9273}{rad}$.
3. $X = 5$ and $\varphi = \arctan(4/3) = \qty{0.9273}{rad}$, so $5\cos(\omega t - 0.9273)$.
4. $\dot x = (1 - 2t)\,e^{-2t}$ and $\ddot x = (4t - 4)\,e^{-2t}$.
5. $y = 3(1 - e^{-2t})$.
:::

::: answer chk:sod-constant-coefficients
1. $s^2 + 6s + 9 = (s + 3)^2$, a double root $s = -3$, and $x = (C_1 + C_2 t)\,e^{-3t}$.
2. $b^2 - 4ac = 1 - 24 = -23 < 0$: a pair of complex roots.
3. $\ddot x = -4\cos 2t = -4x$. The general solution is $A\cos 2t + B\sin 2t$; $x(0) = A = 0$ and $\dot x(0) = 2B = 1$ give $x = \tfrac12\sin 2t$.
4. The equation gives the second derivative from $x$ and $\dot x$, so it needs both at the start, and its general solution has two constants to fix.
:::

::: answer chk:sod-damped
1. $\gamma = b/2m = \qty{4.0}{s^{-1}}$ and $\omega_0 = \sqrt{400} = \qty{20}{s^{-1}}$: underdamped.
2. $\gamma = \ln(12/9.0)/\qty{0.40}{s} = \qty{0.719}{s^{-1}}$.
3. The inductance: it resists a change of the current as a mass resists a change of the velocity. And it stores the energy $\tfrac12 LI^2$ as a mass stores $\tfrac12 mv^2$.
4. $R_\mathrm{c} = 2\sqrt{L/C} = 2\sqrt{(\qty{0.10}{H})/(\qty{4.0e-5}{F})} = \qty{100}{Ω}$.
:::

::: answer chk:sod-driven
1. The transient solves the free equation, so its rate and frequency belong to the system, and only its two constants depend on the start. The steady state is one solution fixed by the drive, with no constant left to fit to a start.
2. $\tilde x = 10/(16 + 6i) = 0.54795 - 0.20548i$, with the modulus $0.58521$ and $\varphi = \arctan(6/16) = \qty{0.3588}{rad}$.
3. Almost along the drive arrow, with the length $F_0/k$: the body follows the force.
4. $e^{-0.1t} = 0.01$ at $t = \ln 100/0.1 = \qty{46.1}{s}$.
:::

::: answer chk:sod-resonance
1. At $\omega = \omega_0$, where the real part of the denominator is zero, for every damping.
2. $Q = 50/2.0 = 25$, and $2\gamma = 2\pi \times \qty{2.0}{Hz}$ gives $\gamma = \qty{6.28}{s^{-1}}$.
3. For $\gamma \ge \omega_0/\sqrt 2$, that is $Q \le 1/\sqrt 2$, the amplitude falls from $F_0/k$ at every frequency. The peak of @sec:sod-resonance lies at $\sqrt{\omega_0^2 - 2\gamma^2}$, and this is then not real.
4. $f \propto 1/\sqrt C$, so the capacitance must fall to a quarter.
:::

::: answer chk:sod-superposition
1. $2\cos(t - 0.1) + 0.5\cos(4t - 3.0)$.
2. The transient solves the free equation, which is linear and homogeneous, so a sum of free motions is again one. The initial values of the parts add up to the initial values of the whole.
3. By 1.74 percent: the ratio is 1.0174.
4. The suspension of its cone stiffens at large swings, and the air in a closed box is not a linear spring at large compressions.
:::

## Exercises

::: answer exr:sod-predict-check
(a) $\sqrt{A^2 + B^2} = \qty{12.756}{mm}$. (b) At $t = \qty{2.305}{s}$, 5.87 periods of the drive. (c) At \qty{16}{s^{-1}}, with \qty{12.69}{mm}, 2.54 times the static stretch.
:::

::: solution exr:sod-predict-check
(a) @ex:sod-steady gives $X = \qty{12.692}{mm}$, $A = \qty{-11.598}{mm}$ and $B = \qty{-5.310}{mm}$, so the transient starts with $\sqrt{11.598^2 + 5.310^2} = \qty{12.756}{mm}$, almost the size of the steady state.

(b) The transient has the envelope $\qty{12.756}{mm} \times e^{-2t}$, with $t$ in seconds. It equals $0.01 X = \qty{0.12692}{mm}$ when $e^{2t} = 12.756/0.12692 = 100.50$, at $t = \ln(100.50)/2 = \qty{2.305}{s}$. The drive has the period $2\pi/16 = \qty{0.3927}{s}$, so that is 5.87 of its periods.

(c) At five seconds the transient is $12.756 \times e^{-10} = \qty{5.8e-4}{mm}$, nothing next to the steady state. The body swings at the drive's \qty{16}{s^{-1}}, not at its own \qty{20}{s^{-1}}, with $X = \qty{12.69}{mm}$, which is $12.69/5.00 = 2.54$ times the static stretch $F_0/k = (\qty{2}{m/s^2})/(\qty{400}{s^{-2}}) = \qty{5.00}{mm}$. The first half second of the figure mixes the two frequencies; the mixture dies with the transient.
:::

::: answer exr:sod-roots-read
(a) a: $\ddot x + 2\dot x + 17x = 0$, $e^{-t}(A\cos 4t + B\sin 4t)$; b: $\ddot x + 6\dot x + 9x = 0$, $(C_1 + C_2 t)\,e^{-3t}$; c: $\ddot x + 2.5\dot x + x = 0$, $C_1 e^{-t/2} + C_2 e^{-2t}$. (b) Only a, at \qty{4}{s^{-1}}. (c) b fastest, c slowest.
:::

::: solution exr:sod-roots-read
(a) The figure gives a at $-1 \pm 4i$, b as a double root at $-3$, and c at $-0.5$ and $-2$. A monic quadratic with the roots $s_1$ and $s_2$ is $(s - s_1)(s - s_2) = s^2 - (s_1 + s_2)s + s_1 s_2$. For a, $s_1 + s_2 = -2$ and $s_1 s_2 = 1 + 16 = 17$, so $s^2 + 2s + 17$, and by @eq:sod-complex-roots $x = e^{-t}(A\cos 4t + B\sin 4t)$. For b, $(s + 3)^2 = s^2 + 6s + 9$, and by @eq:sod-double-root $x = (C_1 + C_2 t)\,e^{-3t}$. For c, $(s + 0.5)(s + 2) = s^2 + 2.5s + 1$, and by @eq:sod-real-roots $x = C_1 e^{-t/2} + C_2 e^{-2t}$.

(b) Only a has roots off the real axis, so only a swings, with the angular frequency \qty{4}{s^{-1}}, the height of its roots.

(c) In the long run each solution falls as the exponential of its root nearest to the imaginary axis: $e^{-t}$ for a, $t\,e^{-3t}$ for b and $e^{-t/2}$ for c. The factor $t$ of b does not stop $e^{-3t}$ from winning, so b dies fastest and c, with its slow root at $-0.5$, slowest.
:::

::: answer exr:sod-classify
(a) $\pm 3$; $C_1 e^{3t} + C_2 e^{-3t}$; grows. (b) $\pm 3i$; $A\cos 3t + B\sin 3t$; swings. (c) $-2$, double; $(C_1 + C_2 t)\,e^{-2t}$; decays. (d) $-1 \pm 3i$; $e^{-t}(A\cos 3t + B\sin 3t)$; swings and decays. (e) $-1/2$ and $-2$; $C_1 e^{-t/2} + C_2 e^{-2t}$; decays. (f) $1 \pm 2i$; $e^{t}(A\cos 2t + B\sin 2t)$; swings and grows.
:::

::: solution exr:sod-classify
Put $x = e^{st}$ into each equation and solve the quadratic.

(a) $s^2 - 9 = 0$, $s = \pm 3$. The general solution $C_1 e^{3t} + C_2 e^{-3t}$ grows unless $C_1 = 0$: a ball balanced on a hill.

(b) $s^2 + 9 = 0$, $s = \pm 3i$, so $\gamma = 0$ in @eq:sod-complex-roots and $x = A\cos 3t + B\sin 3t$ swings for ever.

(c) $s^2 + 4s + 4 = (s + 2)^2$, a double root at $-2$, and $x = (C_1 + C_2 t)\,e^{-2t}$ decays without a swing.

(d) $s = (-2 \pm \sqrt{4 - 40})/2 = -1 \pm 3i$, and $x = e^{-t}(A\cos 3t + B\sin 3t)$ swings inside a falling envelope.

(e) $2s^2 + 5s + 2 = (2s + 1)(s + 2)$, with $s = -1/2$ and $s = -2$, so $x = C_1 e^{-t/2} + C_2 e^{-2t}$ decays.

(f) $s = (2 \pm \sqrt{4 - 20})/2 = 1 \pm 2i$, and $x = e^{t}(A\cos 2t + B\sin 2t)$ swings inside a growing envelope: a negative damping, which feeds energy in.
:::

::: answer exr:sod-door
(a) $\theta = 1.2(1 + 2t)\,e^{-2t}$, within \qty{0.01}{rad} at $t = \qty{3.42}{s}$. (b) $\theta = 1.2928\,e^{-0.5359t} - 0.0928\,e^{-7.4641t}$, at $t = \qty{9.07}{s}$. (c) The slow root $-\gamma + \sqrt{\gamma^2 - \omega_0^2}$ nears zero as $\gamma$ grows.
:::

::: solution exr:sod-door
(a) With $\gamma = \omega_0 = \qty{2.0}{s^{-1}}$ the root $-2$ is double, and $\theta = (C_1 + C_2 t)\,e^{-2t}$. Then $\theta(0) = C_1 = 1.2$, and $\dot\theta(0) = C_2 - 2C_1 = 0$ gives $C_2 = 2.4$, so $\theta = 1.2(1 + 2t)\,e^{-2t}$ with $t$ in seconds. The condition $1.2(1 + 2t)\,e^{-2t} = 0.01$ has no closed solution; bisection on $t$ gives $t = \qty{3.424}{s}$.

(b) With $\gamma = \qty{4.0}{s^{-1}}$ the roots are $-4 \pm \sqrt{16 - 4} = -4 \pm 3.4641$, that is $s_1 = -0.5359$ and $s_2 = -7.4641$. The conditions $C_1 + C_2 = 1.2$ and $s_1 C_1 + s_2 C_2 = 0$ give $C_1 = 1.2\,s_2/(s_2 - s_1) = 1.2928$ and $C_2 = -0.0928$. The fast part has died long before the door closes, so $1.2928\,e^{-0.5359t} = 0.01$ gives $t = \ln(129.28)/0.5359 = \qty{9.073}{s}$, which bisection on the whole solution confirms.

(c) The slow root $-\gamma + \sqrt{\gamma^2 - \omega_0^2}$ is close to $-\omega_0^2/(2\gamma)$ when $\gamma \gg \omega_0$, so it nears zero as the damping grows. A stiff damper holds the door back at every angle. The critical setting is the fastest return that does not swing past the frame.
:::

::: answer exr:sod-decay-record
(a) \qty{4.0}{s} for five periods, $T_\mathrm{d} = \qty{0.80}{s}$. (b) \qty{50}{mm} and \qty{12.3}{mm}, $\delta = 0.280$, $\gamma = \qty{0.350}{s^{-1}}$. (c) $\omega_0 = \qty{7.862}{s^{-1}}$, $k = \qty{30.9}{N/m}$, $b = \qty{0.350}{kg/s}$, $Q = 11.2$.
:::

::: solution exr:sod-decay-record
(a) The first peak is at $t = 0$ and the sixth at $t = \qty{4.0}{s}$, five periods later, so $T_\mathrm{d} = \qty{0.80}{s}$ and $\omega_\mathrm{d} = 2\pi/T_\mathrm{d} = \qty{7.854}{s^{-1}}$. Reading across five periods divides the error of reading by five.

(b) The first peak is \qty{50}{mm} high and the sixth \qty{12.3}{mm}. By @eq:sod-decrement over five periods, $5\delta = \ln(50/12.3) = 1.40$, so $\delta = 0.280$ and $\gamma = \delta/T_\mathrm{d} = \qty{0.350}{s^{-1}}$.

(c) $\omega_0 = \sqrt{\omega_\mathrm{d}^2 + \gamma^2} = \sqrt{61.685 + 0.1225} = \qty{7.862}{s^{-1}}$, so $k = m\omega_0^2 = (\qty{0.50}{kg})(\qty{61.81}{s^{-2}}) = \qty{30.9}{N/m}$, $b = 2m\gamma = \qty{0.350}{kg/s}$ and $Q = \omega_0/(2\gamma) = 11.2$. The damping changes the frequency by less than one part in a thousand.
:::

::: answer exr:sod-worn
(a) $\gamma = \qty{1.129}{s^{-1}}$, $\omega_\mathrm{d} = \qty{7.732}{s^{-1}}$, $Q = 3.46$, a peak ratio of 0.399. (b) 1.21 periods before, 2.51 after. (c) $\omega_\mathrm{d}/\omega_0$ goes from 0.957 to 0.990.
:::

::: solution exr:sod-worn
(a) The car has $m = \qty{350}{kg}$, $k = \qty{21368}{N/m}$ and $\omega_0 = \qty{7.8135}{s^{-1}}$, and its damping constant falls from \qty{1580.9}{kg/s} to \qty{790.45}{kg/s}. Then $\gamma = b/2m = \qty{1.1292}{s^{-1}}$, $\omega_\mathrm{d} = \sqrt{7.8135^2 - 1.1292^2} = \qty{7.7315}{s^{-1}}$, $T_\mathrm{d} = \qty{0.8127}{s}$, $Q = 7.8135/2.2584 = 3.46$, and $\delta = \gamma T_\mathrm{d} = 0.9177$, so each peak is $e^{-0.9177} = 0.399$ of the one before, against 0.150 when new.

(b) A fall to a tenth takes $\ln 10/\delta$ periods: $2.3026/1.8971 = 1.21$ when new and $2.3026/0.9177 = 2.51$ when worn. The worn car bounces about twice as long.

(c) $\omega_\mathrm{d}/\omega_0 = \sqrt{1 - (\gamma/\omega_0)^2}$, and $(\gamma/\omega_0)^2$ is small in both cases: $0.0835$ new and $0.0209$ worn. The ratio goes from 0.957 to 0.990, and the period from \qty{0.840}{s} to \qty{0.813}{s}. The decay per period changes far more, by more than a factor of two.
:::

::: answer exr:sod-ring-trace
(a) $T_\mathrm{d} = \qty{0.30}{ms}$; the amplitude halves in \qty{0.90}{ms}. (b) $\omega_\mathrm{d} = \qty{20944}{s^{-1}}$, $\gamma = \qty{770}{s^{-1}}$, $\omega_0 = \qty{20958}{s^{-1}}$. (c) $C = \qty{0.103}{\micro F}$, $R = \qty{33.9}{Ω}$, $Q = 13.6$; with $\omega_0 = \omega_\mathrm{d}$, $C$ is larger by 0.14 percent.
:::

::: solution exr:sod-ring-trace
(a) Seven periods fill \qty{2.1}{ms}, so $T_\mathrm{d} = \qty{0.30}{ms}$. The peaks fall from \qty{2.0}{V} to \qty{1.0}{V} in three periods, \qty{0.90}{ms}, and to \qty{0.5}{V} in six.

(b) $\omega_\mathrm{d} = 2\pi/T_\mathrm{d} = \qty{20944}{s^{-1}}$. The envelope $e^{-\gamma t}$ halves in \qty{0.90}{ms}, so $\gamma = \ln 2/(\qty{0.90}{ms}) = \qty{770.2}{s^{-1}}$. Then $\omega_0 = \sqrt{\omega_\mathrm{d}^2 + \gamma^2} = \qty{20958}{s^{-1}}$.

(c) By @eq:sod-rlc-constants, $C = 1/(L\omega_0^2) = 1/((\qty{0.022}{H})(\qty{4.3924e8}{s^{-2}})) = \qty{1.035e-7}{F}$, about \qty{0.103}{\micro F}; $R = 2L\gamma = \qty{33.9}{Ω}$; and $Q = \omega_0/(2\gamma) = 13.6$. Taking $\omega_0 = \omega_\mathrm{d}$ makes $C$ larger by the factor $(\omega_0/\omega_\mathrm{d})^2 = 1.00135$, which is below the error of reading the period from the trace.
:::

::: answer exr:sod-energy-q
(a) The mean of $\tfrac12 m\dot x^2 + \tfrac12 kx^2$ over a period is $\tfrac12 ka^2 e^{-2\gamma t}$ for $\gamma \ll \omega_0$. (b) $1 - e^{-2\gamma T_\mathrm{d}} \approx 2\gamma T_\mathrm{d} \approx 2\pi/Q$. (c) Fork: $4.5444 \times 10^{-4}$ exact and $4.5455 \times 10^{-4}$ from the rule; circuit: 0.603 exact and 0.921 from the rule. It fails when $Q$ is not large.
:::

::: hint exr:sod-energy-q
Write $x = a\,e^{-\gamma t}\cos(\omega_\mathrm{d} t - \alpha)$, and treat $e^{-\gamma t}$ as constant over one period when $\gamma T_\mathrm{d}$ is small. For (b), use $e^{-u} \approx 1 - u$ for small $u$.
:::

::: solution exr:sod-energy-q
(a) Take $x = a\,e^{-\gamma t}\cos\psi$ with $\psi = \omega_\mathrm{d} t - \alpha$. Then $\dot x = -a\,e^{-\gamma t}(\gamma\cos\psi + \omega_\mathrm{d}\sin\psi)$. For $\gamma \ll \omega_0$, drop $\gamma$ next to $\omega_\mathrm{d}$ and take $\omega_\mathrm{d} \approx \omega_0$. The energy is then $\tfrac12 m a^2 \omega_0^2 e^{-2\gamma t}\sin^2\psi + \tfrac12 k a^2 e^{-2\gamma t}\cos^2\psi = \tfrac12 k a^2 e^{-2\gamma t}$, since $m\omega_0^2 = k$. The terms dropped are of the size $\gamma/\omega_0$ and swing with $2\psi$, so their mean over a period is small. The mean energy then falls as $e^{-2\gamma t}$, twice as fast as the amplitude.

(b) In one period the energy falls by the factor $e^{-2\gamma T_\mathrm{d}}$, so the fraction lost is $1 - e^{-2\gamma T_\mathrm{d}}$. For small $u = 2\gamma T_\mathrm{d}$ this is close to $u$, and with $T_\mathrm{d} \approx 2\pi/\omega_0$ and $\gamma = \omega_0/(2Q)$ it is $2\gamma(2\pi/\omega_0) = 2\pi/Q$.

(c) The fork has $Q = 13823$. With $\omega_\mathrm{d}/\omega_0 = \sqrt{1 - 1/(4Q^2)}$, $u = 2\pi/(Q\sqrt{1 - 1/(4Q^2)}) = 4.5455 \times 10^{-4}$, and $1 - e^{-u} = 4.5444 \times 10^{-4}$, against $2\pi/Q = 4.5455 \times 10^{-4}$: the rule is right to 0.02 percent. The circuit has $T_\mathrm{d} = 2\pi/9877 = \qty{0.63614}{ms}$ and $u = 2(725.7)(6.3614 \times 10^{-4}) = 0.92330$, so it loses $1 - e^{-0.92330} = 0.603$ of its energy in each period. With $\omega_0 = \sqrt{9877^2 + 725.7^2} = \qty{9903.6}{s^{-1}}$ and $Q = 6.82$, the rule gives $2\pi/Q = 0.921$, far too high: $u$ is not small, and $e^{-u} \approx 1 - u$ fails. The rule is for systems that ring for many periods.
:::

::: answer exr:sod-slow-fast
$0.1\,\omega_0$: $1.0099$, $\varphi = \qty{0.0202}{rad}$. $\omega_0$: $5$, $\varphi = \pi/2$. $10\,\omega_0$: $0.010099$, $\varphi = \pi - \qty{0.0202}{rad} = \qty{3.1214}{rad}$. The spring term, the damping term and the mass term win in turn.
:::

::: solution exr:sod-slow-fast
Divide the numerator and the denominator of @eq:sod-steady-state by $\omega_0^2$ and write $r = \omega/\omega_0$ and $2\gamma\omega/\omega_0^2 = r/Q$:
$$ \frac{X}{F_0/k} = \frac{1}{\sqrt{(1 - r^2)^2 + (r/Q)^2}} , \qquad \tan\varphi = \frac{r/Q}{1 - r^2} . $$

For $r = 0.1$: $1 - r^2 = 0.99$ and $r/Q = 0.02$, so $X k/F_0 = 1/\sqrt{0.9801 + 0.0004} = 1.0099$ and $\varphi = \arctan(0.02/0.99) = \qty{0.0202}{rad}$. The spring term wins, and the body follows the force with the static stretch.

For $r = 1$: $1 - r^2 = 0$ and $r/Q = 0.2$, so $X k/F_0 = 5 = Q$ and $\varphi = \pi/2$. The damping term is all that is left.

For $r = 10$: $1 - r^2 = -99$ and $r/Q = 2$, so $X k/F_0 = 1/\sqrt{9801 + 4} = 0.010099$, close to $1/r^2$, and $\varphi$ lies in the second quadrant, $\pi - \arctan(2/99) = \qty{3.1214}{rad}$. The mass term wins, and the body moves against the force.
:::

::: answer exr:sod-from-rest
(a) $\tilde x = 4/(8 + 6i) = 0.32 - 0.24i$, $x_\mathrm{p} = 0.32\cos 3t + 0.24\sin 3t$, $X = 0.40$, $\varphi = \qty{0.6435}{rad}$. (b) $A = -0.32$, $B = -0.26$. (c) $x(1) = -0.1336$, with $-0.2829$ from the steady state and $0.1493$ from the transient. (d) At $t = 4.64$.
:::

::: solution exr:sod-from-rest
(a) The equation has $2\gamma = 2$, $\omega_0^2 = 17$ and $\omega = 3$, so $\gamma = 1$ and $\omega_\mathrm{d} = \sqrt{17 - 1} = 4$. By @eq:sod-complex-amplitude, $\tilde x = 4/(17 - 9 + 6i) = 4(8 - 6i)/100 = 0.32 - 0.24i$. Its modulus is $X = 4/\sqrt{100} = 0.40$ and $\varphi = \arctan(6/8) = \qty{0.6435}{rad}$. The real part of $\tilde x\,e^{3it}$ is $x_\mathrm{p} = 0.32\cos 3t + 0.24\sin 3t$.

(b) By @eq:sod-general-driven, $x = x_\mathrm{p} + e^{-t}(A\cos 4t + B\sin 4t)$. At $t = 0$: $x(0) = 0.32 + A = 0$, so $A = -0.32$. The velocity is $\dot x(0) = 3(0.24) + (-A + 4B) = 0.72 + 0.32 + 4B = 0$, so $B = -0.26$.

(c) $x_\mathrm{p}(1) = 0.32\cos 3 + 0.24\sin 3 = -0.31680 + 0.03387 = -0.28293$, and the transient is $e^{-1}(-0.32\cos 4 - 0.26\sin 4) = 0.367879 \times (0.20917 + 0.19677) = 0.14934$. Together $x(1) = -0.13359$. After one second the transient still undoes half of the steady state.

(d) The transient has the amplitude $\sqrt{0.32^2 + 0.26^2} = 0.41231$ times $e^{-t}$, and it equals $0.01 \times 0.40$ when $e^t = 103.08$, at $t = 4.64$.
:::

::: answer exr:sod-lag-read
(a) \qty{2.5}{ms} of \qty{20}{ms}, so $\varphi = \pi/4$. (b) Below. (c) $\omega/\omega_0 = 0.9050$, $f_0 = \qty{55.2}{Hz}$, $X = 3.91\,F_0/k$.
:::

::: solution exr:sod-lag-read
(a) The period is $1/(\qty{50}{Hz}) = \qty{20}{ms}$, and each peak of the position comes \qty{2.5}{ms} after the peak of the force, an eighth of a period. So $\varphi = 2\pi/8 = \pi/4$.

(b) The lag is less than $\pi/2$, so by @fig:sod-resonance the drive is below $\omega_0$.

(c) With $r = \omega/\omega_0$, @eq:sod-steady-state gives $\tan\varphi = (r/Q)/(1 - r^2) = 1$, so $r^2 + r/Q - 1 = 0$ and $r = (-0.2 + \sqrt{0.04 + 4})/2 = 0.90499$, the positive root. Then $f_0 = \qty{50}{Hz}/0.90499 = \qty{55.25}{Hz}$. Since $1 - r^2 = r/Q = 0.18100$, the amplitude is $X k/F_0 = 1/(\sqrt 2 \times 0.18100) = 3.91$.
:::

::: answer exr:sod-curve-read
(a) \qty{2.50}{Hz}, \qty{12.0}{mW}, \qty{2.35}{Hz} and \qty{2.66}{Hz}. (b) $Q = 8.1$, $\gamma = \qty{0.97}{s^{-1}}$. (c) $F_0 = \qty{0.137}{N}$.
:::

::: solution exr:sod-curve-read
(a) The peak is at \qty{2.50}{Hz} with \qty{12.0}{mW}. The curve crosses \qty{6.0}{mW} at \qty{2.35}{Hz} and \qty{2.66}{Hz}.

(b) The width is $\Delta f = \qty{0.31}{Hz}$, so by @eq:sod-width $Q = f_0/\Delta f = 2.50/0.31 = 8.1$, and $2\gamma = 2\pi\Delta f$ gives $\gamma = \pi \times \qty{0.31}{Hz} = \qty{0.97}{s^{-1}}$. The curve was drawn with $Q = 8$, a width of \qty{0.3125}{Hz} and $\gamma = \qty{0.9817}{s^{-1}}$.

(c) At the peak $P = F_0^2/(4m\gamma)$, so $F_0 = \sqrt{4m\gamma P} = \sqrt{4(\qty{0.40}{kg})(\qty{0.97}{s^{-1}})(\qty{0.0120}{W})} = \qty{0.137}{N}$.
:::

::: answer exr:sod-washer
(a) $f_0 = \qty{5.03}{Hz}$. (b) \qty{0.500}{mm} at $f_0$ and \qty{0.133}{mm} at \qty{20}{Hz}. (c) \qty{0.50}{m/s^2} and \qty{2.10}{m/s^2}: the motion is larger at $f_0$, the shaking at \qty{20}{Hz}.
:::

::: solution exr:sod-washer
(a) $\omega_0 = \sqrt{k/M} = \sqrt{1000} = \qty{31.623}{s^{-1}}$, so $f_0 = \qty{5.033}{Hz}$, and $\gamma = \omega_0/(2Q) = \qty{3.953}{s^{-1}}$.

(b) At $\omega_0$ the force has the amplitude $(\qty{0.010}{kg.m})(\qty{1000}{s^{-2}}) = \qty{10}{N}$, and the response is $Q$ times its static stretch: $X = 4 \times (\qty{10}{N})/(\qty{8.0e4}{N/m}) = \qty{0.500}{mm}$. At 1200 turns a minute, \qty{20}{Hz}, $\omega = \qty{125.66}{s^{-1}}$ and the force is $0.010\,\omega^2 = \qty{157.9}{N}$, sixteen times larger. But by @eq:sod-steady-state, $X = (F_0/M)/\sqrt{(\omega_0^2 - \omega^2)^2 + 4\gamma^2\omega^2} = (\qty{1.974}{m/s^2})/\sqrt{14791^2 + 993.5^2}\,\unit{s^{-2}} = \qty{0.133}{mm}$. The mass term wins at the high speed.

(c) The acceleration of the top has the amplitude $X\omega^2$: $(\qty{0.500}{mm})(\qty{1000}{s^{-2}}) = \qty{0.50}{m/s^2}$ at $f_0$, and $(\qty{0.1332}{mm})(\qty{15791}{s^{-2}}) = \qty{2.10}{m/s^2}$ at \qty{20}{Hz}. The motion is largest as the drum passes through $f_0$ on its way up. But the phone feels four times more shaking at the full speed. There the force has grown with $\omega^2$, and the response has fallen only as $1/\omega^2$. Both stay below $g$, so the phone buzzes on the top without leaving it.
:::

::: answer exr:sod-beats
(a) $x = (\cos 18t - \cos 20t)/76 = \sin t\,\sin 19t/38$, in metres. (b) $1/38 = \qty{0.0263}{m}$ near $t = \pi/2 + n\pi$; at rest at $t = n\pi$. (c) The motion becomes $t\sin(\omega_0 t)/(2\omega_0)$ in units of $F_0/m$, which grows without limit. (d) The steady swing at \qty{18}{s^{-1}}, of \qty{0.0132}{m}.
:::

::: hint exr:sod-beats
With no damping the free part is $A\cos 20t + B\sin 20t$ and the steady state is $\cos 18t/(\omega_0^2 - \omega^2)$. For (a), use $\cos a - \cos b = 2\sin\tfrac{a + b}{2}\sin\tfrac{b - a}{2}$.
:::

::: solution exr:sod-beats
(a) With $\gamma = 0$ the steady state is $x_\mathrm{p} = \cos 18t/(400 - 324) = \cos 18t/76$, in phase with the drive. The free part is $A\cos 20t + B\sin 20t$. From rest, $A = -1/76$ and $20B = 0$, so $x = (\cos 18t - \cos 20t)/76$. With the hint, $\cos 18t - \cos 20t = 2\sin 19t\,\sin t$, and $x = \sin t\,\sin 19t/38$: a fast swing at \qty{19}{s^{-1}} inside the slow envelope $\lvert\sin t\rvert/38$.

(b) The envelope is largest, $1/38 = \qty{0.0263}{m}$, at $t = \pi/2 + n\pi$, and zero at $t = n\pi$, every \qty{3.14}{s}, as the figure shows. These are beats. The transient and the steady state have nearby frequencies and drift in and out of step. The swing comes and goes with the beat period $2\pi/(\omega_0 - \omega) = \qty{3.14}{s}$, the time between two silences.

(c) As $\omega$ nears $\omega_0$ the beats get longer and taller. In the limit, $(\cos\omega t - \cos\omega_0 t)/(\omega_0^2 - \omega^2)$ is a difference quotient, and it goes to $t\sin(\omega_0 t)/(2\omega_0)$, in units of $F_0/m$. This swing grows in proportion to the time, the undamped case of @mis:sod-infinite.

(d) A small damping makes the transient die with the rate $\gamma$. The beats fade, and after a few times $1/\gamma$ only the steady state is left. It has the drive frequency \qty{18}{s^{-1}} and an amplitude close to $1/76 = \qty{0.0132}{m}$, half the height of the largest beat.
:::

::: answer exr:sod-nine
(a) 0.555 at \qty{1009}{kHz} and 0.550 at \qty{991}{kHz}. (b) $Q \ge 167.4$. (c) \qty{5.97}{kHz}; a tone \qty{4.5}{kHz} from the carrier keeps 0.31 of its power.
:::

::: solution exr:sod-nine
(a) By @eq:sod-power, divided by its peak value $F_0^2/(4m\gamma)$, the fraction of the peak power at $f$ is
$$ \frac{P}{P_\mathrm{max}} = \frac{1}{1 + Q^2\,(f_0/f - f/f_0)^2} . $$
At \qty{1009}{kHz}, $f_0/f - f/f_0 = -0.017920$, $Q^2(\dots)^2 = 0.8028$ and the fraction is 0.555. At \qty{991}{kHz}, $0.018082$ gives 0.550.

(b) A fraction of a tenth needs $Q\,\lvert f_0/f - f/f_0 \rvert = 3$. The upper neighbour, the nearer one in this measure, needs $Q = 3/0.017920 = 167.4$; the lower needs 165.9. So $Q \ge 167.4$.

(c) The width is $f_0/Q = \qty{5.97}{kHz}$, less than the \qty{9}{kHz} band of the station. A tone \qty{4.5}{kHz} above the carrier keeps $1/(1 + 167.4^2 \times 0.008980^2) = 0.307$ of its power, and one below 0.305: the high notes are cut down. A single tuned circuit cannot both take a whole station and shut out its neighbours, which is why a good receiver uses several.
:::

::: answer exr:sod-square
(a) $\sin t$: \qty{0.12498}{m}, \qty{0.0187}{rad}; $\tfrac13\sin 3t$: \qty{0.7407}{m}, $\pi/2$; $\tfrac15\sin 5t$: \qty{0.01249}{m}, \qty{3.0948}{rad}. (b) The second, 5.93 times the first. (c) Almost a pure $-\cos 3t$.
:::

::: solution exr:sod-square
(a) $Q = 20$ gives $\gamma = 3/40 = \qty{0.075}{s^{-1}}$. Each term $F\sin\omega t$ is the real part of $-iF\,e^{i\omega t}$. So it gives the response $X\sin(\omega t - \varphi)$, with the same $X$ and $\varphi$ as for $F\cos\omega t$. With $m = \qty{1}{kg}$, by @eq:sod-complex-amplitude $\tilde x = F/(9 - \omega^2 + 0.15i\omega)$, in metres. For $\omega = 1$: $1/(8 + 0.15i)$, modulus $0.12498$ and lag $\arctan(0.15/8) = \qty{0.0187}{rad}$. For $\omega = 3$: $(1/3)/(0.45i)$, modulus $0.7407$ and lag $\pi/2$. For $\omega = 5$: $(1/5)/(-16 + 0.75i)$, modulus $0.012486$ and lag $\pi - \arctan(0.75/16) = \qty{3.0948}{rad}$.

(b) The term at $3t$ is the second-weakest drive and gives the largest motion: $0.7407/0.12498 = 5.93$ times the first, and 59 times the third.

(c) The steady state is $0.12498\sin(t - 0.0187) - 0.7407\cos 3t + 0.0125\sin(5t - 3.0948)$, almost a pure $-\cos 3t$ with a ripple of a sixth of its size at the frequency \qty{1}{s^{-1}}. The oscillator picks the term of the series at its own frequency, as the tuner picks a station.
:::

::: answer exr:sod-lab-resistor
(a) $\gamma = \qty{2593}{s^{-1}}$, $\omega_0 = \qty{10027}{s^{-1}}$, $\omega_\mathrm{d} = \qty{9686}{s^{-1}}$, $Q = 1.93$. (b) By 0.431; three extremes. (c) About \qty{1973}{Ω}.
:::

::: hint exr:sod-lab-resistor
Compare the characteristic equation with $s^2 + 2\gamma s + \omega_0^2 = 0$. For (c), write $u = R/(2L)$ and $a = 1/(2R_\mathrm{d}C)$; the condition $\gamma = \omega_0$ becomes $(u + a)^2 = 1/(LC) + 4au$.
:::

::: solution exr:sod-lab-resistor
(a) The loop now has $R = 470 + 38 = \qty{508}{Ω}$. Then $2\gamma = R/L + 1/(R_\mathrm{d}C)$ gives $\gamma = 2540 + 53.19 = \qty{2593.2}{s^{-1}}$, and $\omega_0^2 = (1 + 508/94000)/(LC) = \qty{1.005404e8}{s^{-2}}$ gives $\omega_0 = \qty{10027.0}{s^{-1}}$. So $\omega_\mathrm{d} = \sqrt{\omega_0^2 - \gamma^2} = \qty{9685.9}{s^{-1}}$ and $Q = \omega_0/(2\gamma) = 1.93$.

(b) The extremes of $e^{-\gamma t}\cos(\omega_\mathrm{d} t - \alpha)$ come every half period, $\pi/\omega_\mathrm{d}$, and each is $e^{-\gamma\pi/\omega_\mathrm{d}} = e^{-0.8411} = 0.431$ of the one before. From \qty{2.1}{V}: 0.906, 0.391 and \qty{0.168}{V}, so only three lie more than \qty{0.20}{V} from the final value, too few for a good fit of $\gamma$.

(c) With the hint, $u^2 + 2au + a^2 = 1/(LC) + 4au$, that is $(u - a)^2 = 1/(LC)$, so $u = a + 1/\sqrt{LC} = 53.19 + 10000 = \qty{10053.2}{s^{-1}}$ and $R = 2Lu = \qty{2010.6}{Ω}$ for the loop. Less the coil, the resistor is \qty{1972.6}{Ω}, near the standard value of \qty{2.0}{kΩ}, which gives a circuit a little overdamped. Without the divider the answer would be $2\sqrt{L/C} - 38 = \qty{1962}{Ω}$.
:::
