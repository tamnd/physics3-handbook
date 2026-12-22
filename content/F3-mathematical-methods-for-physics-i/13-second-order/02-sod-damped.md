---
title: The damped oscillator
---

A car that rolls over a bump bounces on its springs, and its shock absorbers stop the bounce within a second or two. The springs and the absorbers give the equation of @sec:sod-constant-coefficients with physical coefficients. This section reads the three kinds of root as three kinds of motion, measures the damping of a car from its decay, and finds the same equation in a circuit.

## A mass, a spring and a damper

A body of mass $m$ on a spring of stiffness $k$ feels the force $-kx$ when it is a distance $x$ from its rest, and a damper, a piston in oil, adds a force $-b\dot x$ against the velocity. Newton's law $m\ddot x = -kx - b\dot x$ is @eq:sod-homogeneous with $a = m$. Divide by $m$ and name the two constants that matter:
$$ \ddot x + 2\gamma\,\dot x + \omega_0^2\,x = 0 , \qquad \gamma = \frac{b}{2m} , \qquad \omega_0 = \sqrt{\frac{k}{m}} . $$ {#eq:sod-damped}
The *damping rate* $\gamma$ is in inverse seconds, and $\omega_0$ is the angular frequency that the body would have with no damper, its *natural frequency*. The roots of the characteristic equation are $s = -\gamma \pm \sqrt{\gamma^2 - \omega_0^2}$, and the comparison of $\gamma$ with $\omega_0$ gives three cases (@fig:sod-three-cases).

- *Underdamped*, $\gamma < \omega_0$: complex roots, and by @eq:sod-complex-roots the body swings inside the envelope $e^{-\gamma t}$ with the angular frequency
$$ \omega_\mathrm{d} = \sqrt{\omega_0^2 - \gamma^2} . $$ {#eq:sod-damped-frequency}
- *Critically damped*, $\gamma = \omega_0$: a double root, and $x = (C_1 + C_2 t)\,e^{-\omega_0 t}$ by @eq:sod-double-root.
- *Overdamped*, $\gamma > \omega_0$: two negative real roots, and the body creeps back without a swing. The slower root, $-\gamma + \sqrt{\gamma^2 - \omega_0^2}$, nears zero as $\gamma$ grows, so a body with much more damping takes longer to return.

Of the motions that start at rest, the critical one returns fastest without a swing past zero. Shock absorbers, the needles of meters and the doors that close by themselves are set below it but near it, where a small swing past rest is allowed for a faster return.

::: figure fig:sod-three-cases {fig=f3-13-three-cases width=0.8}
The solutions of @eq:sod-damped with $\omega_0 = 2\pi\,\unit{s^{-1}}$, a period of one second with no damping, from $x(0) = 1$ at rest. Underdamped with $\gamma = 0.1\,\omega_0$ (solid), critically damped with $\gamma = \omega_0$ (dashed), and overdamped with $\gamma = 4\,\omega_0$ (dotted).
:::

## Reading the damping from a decay

In the underdamped case the peaks of the swing lie close to the envelope $e^{-\gamma t}$, and successive peaks on the same side are one period $T_\mathrm{d} = 2\pi/\omega_\mathrm{d}$ apart. The ratio of two of them is $e^{\gamma T_\mathrm{d}}$, and its logarithm is the *logarithmic decrement*
$$ \delta = \ln\frac{x_n}{x_{n+1}} = \gamma\,T_\mathrm{d} . $$ {#eq:sod-decrement}
A record of the swing gives $T_\mathrm{d}$ from the time between peaks and $\delta$ from their heights, so it gives $\gamma$, and then $\omega_0 = \sqrt{\omega_\mathrm{d}^2 + \gamma^2}$ by @eq:sod-damped-frequency. A single number measures how lightly a system is damped, the *quality factor*
$$ Q = \frac{\omega_0}{2\gamma} . $$ {#eq:sod-quality}
For light damping, $Q$ is $\pi$ times the number of swings in which the amplitude falls by the factor $e$, since that takes the time $1/\gamma = 2Q/\omega_0$. A tuning fork at \qty{440}{Hz} whose amplitude falls by the factor $e$ in ten seconds makes 4400 swings in that time, so its $Q$ is near $\pi \times 4400$, above ten thousand, and a car on its springs has a $Q$ near one.

::: figure fig:sod-envelope {fig=f3-13-envelope width=0.8}
The height of the body of the car of @ex:sod-car above its rest after it is pushed down and let go. The first two peaks are \qty{40}{mm} and \qty{6.0}{mm} (dots), one period of \qty{0.84}{s} apart. The envelopes $\pm(\qty{40}{mm})\,e^{-\gamma(t - t_1)}$ with $\gamma = \qty{2.258}{s^{-1}}$ (dashed) pass through them.
:::

::: example ex:sod-car (The damping of a car)
One corner of a car carries a mass of \qty{350}{kg}. A wheel is held still, the body above it is pushed down and let go, and a record of its height shows a first peak \qty{40}{mm} above rest and the next peak on the same side \qty{6.0}{mm} above it, \qty{0.84}{s} later (@fig:sod-envelope). Find the damping rate, the coefficient $b$ of the damper, the natural frequency, the stiffness of the spring and $Q$.

*Estimate.* The swing loses a factor near 7 in one period, so $\gamma T_\mathrm{d}$ is near 2 and $\gamma$ is near \qty{2}{s^{-1}}. The period is near one second, so $\omega_0$ is near \qty{7}{s^{-1}}, and $Q$ is near 2.

*Damping.* By @eq:sod-decrement, $\delta = \ln(40/6.0) = 1.89712$ and $\gamma = \delta/T_\mathrm{d} = 1.89712/\qty{0.84}{s} = \qty{2.25848}{s^{-1}}$. Then $b = 2m\gamma = 2 \times \qty{350}{kg} \times \qty{2.25848}{s^{-1}} = \qty{1580.9}{kg/s}$.

*Frequencies.* $\omega_\mathrm{d} = 2\pi/\qty{0.84}{s} = \qty{7.47998}{s^{-1}}$, so $\omega_0 = \sqrt{7.47998^2 + 2.25848^2}\,\unit{s^{-1}} = \qty{7.81350}{s^{-1}}$.

*Spring.* $k = m\omega_0^2 = \qty{350}{kg} \times (\qty{7.81350}{s^{-1}})^2 = \qty{21368}{N/m}$, about \qty{21.4}{kN/m}.

*Quality.* $Q = \omega_0/(2\gamma) = 7.81350/4.51695 = 1.730$.

*Check.* The damping lowers the frequency only to $\omega_\mathrm{d}/\omega_0 = 0.957$, though the swing loses 85 percent of its height in each period: the damping shows in the amplitude far more than in the period. The ratio $\gamma/\omega_0 = 0.289$ lies below one, so the car is underdamped, as the swing past rest showed.
:::

## The same equation in a circuit

A coil of inductance $L$, a resistor $R$ and a capacitor $C$ in one loop, with no source, obey Kirchhoff's rule that the voltages round the loop add to zero. With the charge $q$ on the capacitor and the current $I = \dot q$, the voltages are $L\dot I$ on the coil, $RI$ on the resistor and $q/C$ on the capacitor:
$$ L\,\ddot q + R\,\dot q + \frac{q}{C} = 0 . $$ {#eq:sod-rlc}
This is @eq:sod-damped, term by term (@fig:sod-spring-rlc), with
$$ \gamma = \frac{R}{2L} , \qquad \omega_0 = \frac{1}{\sqrt{LC}} . $$ {#eq:sod-rlc-constants}
The inductance plays the mass, since it resists a change of the current as a mass resists a change of the velocity; the resistance plays the damper, since it turns energy into heat at the rate $RI^2$ as the damper does at $b\dot x^2$; and $1/C$ plays the stiffness, since the energy $q^2/(2C)$ of the capacitor has the form $kx^2/2$ of the energy of a spring. The match is not a chance likeness: both systems trade a stored energy of motion against a stored energy of position and lose some of it in each swing, and the same equation follows from the same bookkeeping. The critical case $\gamma = \omega_0$ of the circuit comes at the resistance $R_\mathrm{c} = 2\sqrt{L/C}$.

::: figure fig:sod-spring-rlc {fig=f3-13-spring-rlc width=1}
(a) A mass $m$ on a spring $k$ with a damper $b$. (b) A coil $L$, a resistor $R$ and a capacitor $C$ in one loop. Each term of $m\ddot x + b\dot x + kx = 0$ has its match in $L\ddot q + R\dot q + q/C = 0$; each equation is written below its drawing.
:::

::: example ex:sod-critical (The critical resistance)
A coil of \qty{10}{mH} and a capacitor of \qty{1.0}{\micro F} form a loop with a resistor. Find the natural frequency, the resistance that damps the loop critically, and the damping rate, the frequency and $Q$ with a resistor of \qty{20}{Ω}.

*Estimate.* $LC = 10^{-8}$ in seconds squared, so $\omega_0$ is $10^4$ per second, and $\sqrt{L/C} = \sqrt{10^4}$ ohm is \qty{100}{Ω}.

*Natural frequency.* By @eq:sod-rlc-constants, $\omega_0 = 1/\sqrt{(\qty{0.010}{H})(\qty{1.0e-6}{F})} = \qty{1.0000e4}{s^{-1}}$, or $f_0 = \omega_0/(2\pi) = \qty{1591.5}{Hz}$.

*Critical resistance.* $R_\mathrm{c} = 2\sqrt{L/C} = 2\sqrt{\qty{1.0e4}{Ω^2}} = \qty{200}{Ω}$.

*With \qty{20}{Ω}.* $\gamma = R/(2L) = \qty{20}{Ω}/\qty{0.020}{H} = \qty{1000}{s^{-1}}$, so $\omega_\mathrm{d} = \sqrt{10^8 - 10^6}\,\unit{s^{-1}} = \qty{9949.87}{s^{-1}}$ and $Q = \omega_0/(2\gamma) = 5.000$.

*Check.* The units: a henry is an ohm second, so $R/L$ is an inverse second, and a farad is a second per ohm, so $LC$ is a second squared. The resistor of \qty{20}{Ω} is a tenth of $R_\mathrm{c}$, so $\gamma = \omega_0/10$, and the frequency falls by only half a percent.
:::

::: check chk:sod-damped
1. A body of \qty{0.50}{kg} hangs on a spring of \qty{200}{N/m} with a damper of \qty{4.0}{kg/s}. Find $\gamma$, $\omega_0$ and the case.
2. Two successive peaks on one side are \qty{12}{mm} and \qty{9.0}{mm} apart by \qty{0.40}{s}. Find $\gamma$.
3. Which plays the mass in an RLC circuit, and why?
4. Find the critical resistance for a coil of \qty{0.10}{H} and a capacitor of \qty{40}{\micro F}.
:::
