---
title: LC and RLC circuits
---

Charge a capacitor, and then join it to a coil. The capacitor starts to discharge through the coil, but the current of the coil cannot stop when the capacitor is empty. It goes on and charges the capacitor the other way. Then the current reverses, and the cycle repeats. A coil and a capacitor make an **LC circuit**, and the charge in it swings to and fro as a mass on a spring does, @fig:lac-lc-cycle. In this section we find the frequency of the swing, and see how a resistance makes it die away.

::: figure fig:lac-lc-cycle {fig=e1-11-lc-cycle width=1 interactive=lc-oscillator}
One cycle of an LC circuit at $t = 0$, $T/4$, $T/2$ and $3T/4$, beside a mass on a spring. $q$ is the charge on the top plate of the capacitor, and the arrow shows the direction of the current. The bars are the energy of the capacitor and the energy of the coil. Their sum stays the same (dashed line). The mass moves as the charge does.
:::

## The ideal LC circuit

::: derivation der:lac-lc (The frequency of an LC circuit)
Let $q$ be the charge on the top plate of the capacitor, and let the current $I$ be positive when it flows onto that plate, so $I = \mathrm{d}q/\mathrm{d}t$. The capacitor has the voltage $q/C$ (@eq:cap-capacitance), and the coil has the voltage $L\,\mathrm{d}I/\mathrm{d}t$ (@eq:lac-inductor-voltage). The loop has no source and no resistance, so by Kirchhoff's rule of loops
$$ L\frac{\mathrm{d}^2q}{\mathrm{d}t^2} + \frac{q}{C} = 0 . $$ {#eq:lac-lc-ode}
<!-- phb:allow U003 k is the spring constant of M1 here, not the Coulomb constant -->
This is the equation of a mass on a spring, $m\ddot{x} + kx = 0$, with $L$ in place of $m$ and $1/C$ in place of $k$. Its solution with the charge $q_0$ and no current at $t = 0$ is $q = q_0\cos(\omega_0t)$, with the angular frequency
$$ \omega_0 = \frac{1}{\sqrt{LC}} . $$ {#eq:lac-lc-omega}
The current is $I = -q_0\omega_0\sin(\omega_0t)$. The energy of the capacitor is $q^2/(2C)$ (Chapter 5), and the energy of the coil is $\tfrac12 LI^2$ (@eq:lac-inductor-energy). With $L\omega_0^2 = 1/C$ their sum is
$$ U = \frac{q^2}{2C} + \frac12 LI^2 = \frac{q_0^2}{2C}\left(\cos^2\omega_0t + \sin^2\omega_0t\right) = \frac{q_0^2}{2C} . $$ {#eq:lac-lc-energy}
The energy stays the same.
:::

::: lean der:lac-lc
Lean checks the solution for $L > 0$, $C > 0$ and any charge $q_0$. With $\omega_0 = 1/\sqrt{LC}$, it shows that $q = q_0\cos(\omega_0t)$ has the derivative $I = -q_0\omega_0\sin(\omega_0t)$, that $I$ has the derivative $-q_0\omega_0^2\cos(\omega_0t)$, and that $q$ solves @eq:lac-lc-ode. It also checks the start, $q(0) = q_0$ and $I(0) = 0$, and @eq:lac-lc-energy at each time.
:::

Check the unit of $\omega_0$: $\mathrm{H\,F} = (\mathrm{V\,s/A})(\mathrm{C/V}) = \mathrm{s}$, since $\mathrm{C/A} = \mathrm{s}$. So $1/\sqrt{LC}$ is in $\mathrm{s^{-1}}$, as an angular frequency must be.

@fig:lac-lc-curves (a) shows the charge and the current. The current is largest when the capacitor is empty, and zero when the charge is largest: the current runs a quarter of a period ahead of the charge. @fig:lac-lc-curves (b) shows the two energies. They take turns, and each has the mean value $q_0^2/(4C)$ over a period, half of the total.

::: figure fig:lac-lc-curves {fig=e1-11-lc-curves width=1}
(a) The charge $q$ and the current $I$ of an LC circuit, each over its largest value, against $t/T$. The current is a quarter of a period ahead of the charge. (b) The energy of the capacitor, $U_E$ (solid), and of the coil, $U_B$ (dashed), over the total. They take turns, and their sum stays the same.
:::

You have met this motion before: it is the motion of a [mass on a spring]{.idx sub="and the LC circuit"} (M1, Chapter 6). In the table each line of the mechanics becomes a line of the circuit.

| Mass on a spring | LC circuit |
|---|---|
| position $x$ | charge $q$ |
| velocity $v = \dot{x}$ | current $I = \dot{q}$ |
| mass $m$ | inductance $L$ |
| spring constant $k$ | $1/C$ |
| kinetic energy $\tfrac12 mv^2$ | energy of the coil $\tfrac12 LI^2$ |
| energy of the spring $\tfrac12 kx^2$ | energy of the capacitor $q^2/(2C)$ |
| $\omega_0 = \sqrt{k/m}$ | $\omega_0 = 1/\sqrt{LC}$ |

A large mass makes a slow oscillation, and so does a large inductance. A stiff spring makes a fast one, and a small capacitance, which needs a large voltage for a small charge, acts as a stiff spring.

::: example ex:lac-radio (Tuning a radio)
A coil of $L = \qty{1.0}{mH}$ is joined to a capacitor of $C = \qty{100}{pF}$. Find the frequency of the oscillation and its period.

Estimate first: $LC = \qty{1e-13}{s^2}$, so $\sqrt{LC}$ is about $\qty{3e-7}{s}$, and $\omega_0$ is about $\qty{3e6}{rad/s}$. Divide by $2\pi$ for the frequency: about half a megahertz.

@eq:lac-lc-omega gives
$$ \omega_0 = \frac{1}{\sqrt{LC}} = \qty{3.16e6}{rad/s} , $$
so the frequency and the period are
$$ f = \frac{\omega_0}{2\pi} = \qty{503}{kHz} , $$
$$ T = \frac{1}{f} = \qty{1.99}{\mu s} . $$
A [radio]{.idx sub="tuning of"} tunes with a capacitor that you can change, often from about $\qty{30}{pF}$ to $\qty{365}{pF}$. With this coil, the frequency then goes from $\qty{919}{kHz}$ down to $\qty{263}{kHz}$. The frequency changes as $1/\sqrt{C}$, so a capacitance range of 12 gives a frequency range of only 3.5.
:::

The [medium-wave band]{.idx} of broadcast radio goes from $\qty{531}{kHz}$ to $\qty{1602}{kHz}$ in Europe, Africa, Asia and Australia [@itu1975]. The coil of @ex:lac-radio misses most of it. A coil of $\qty{0.246}{mH}$ puts the largest capacitance, $\qty{365}{pF}$, at $\qty{531}{kHz}$, and it needs $\qty{40.1}{pF}$ for $\qty{1602}{kHz}$, @fig:lac-radio-tuning. The ratio of the two frequencies is 3.02, so the ratio of the capacitances must be its square, 9.10.

::: figure fig:lac-radio-tuning {fig=e1-11-radio-tuning width=0.8}
The frequency $f = 1/(2\pi\sqrt{LC})$ of an LC circuit against $C$, for a coil of $\qty{1.0}{mH}$ (dashed) and of $\qty{0.246}{mH}$ (solid). The shaded band is the medium-wave band, $\qty{531}{kHz}$ to $\qty{1602}{kHz}$. With $\qty{0.246}{mH}$, a capacitor from $\qty{40.1}{pF}$ to $\qty{365}{pF}$ covers the band.
:::

## A resistance damps the swing

Every real coil has the resistance of its wire, and the resistance turns some of the energy into heat in each cycle. Put a resistor $R$ in series with the coil and the capacitor. This is the series **RLC circuit**.

::: derivation der:lac-rlc-free (The free RLC circuit)
The resistor adds the voltage $RI = R\,\mathrm{d}q/\mathrm{d}t$ to the loop of @eq:lac-lc-ode:
$$ L\frac{\mathrm{d}^2q}{\mathrm{d}t^2} + R\frac{\mathrm{d}q}{\mathrm{d}t} + \frac{q}{C} = 0 . $$ {#eq:lac-rlc-ode}
Divide by $L$, and write the [damping rate]{.idx}
$$ \gamma = \frac{R}{2L} , $$ {#eq:lac-gamma}
<!-- phb:allow U003 the trial solution e^{st} has a constant factor of charge, which the text leaves out -->
and $\omega_0 = 1/\sqrt{LC}$. The equation becomes $\ddot{q} + 2\gamma\dot{q} + \omega_0^2q = 0$. It is linear with constant coefficients, so try $q = e^{st}$ (math3:N4, Chapter 2). Each derivative gives a factor $s$, so $s^2 + 2\gamma s + \omega_0^2 = 0$, and
$$ s = -\gamma \pm \sqrt{\gamma^2 - \omega_0^2} . $$ {#eq:lac-rlc-roots}
The sum of the two exponentials, each with a constant, is the general solution. There are three cases.

[Under damped]{.idx key="underdamped motion"}, $\gamma < \omega_0$. The square root is imaginary, and $s = -\gamma \pm i\omega_\mathrm{d}$ with $\omega_\mathrm{d} = \sqrt{\omega_0^2 - \gamma^2}$. With $e^{i\theta} = \cos\theta + i\sin\theta$ (math3:N1, Chapter 16), the real solutions are
$$ q = q_0e^{-\gamma t}\cos(\omega_\mathrm{d}t + \varphi) , $$
an oscillation whose amplitude falls as $e^{-\gamma t}$. The constants $q_0$ and $\varphi$ come from the charge and the current at $t = 0$.

[Critically damped]{.idx key="critical damping"}, $\gamma = \omega_0$. The two values of $s$ are equal, and the solutions are $e^{-\omega_0t}$ and $te^{-\omega_0t}$. The charge returns to zero with no swing.

[Over damped]{.idx key="overdamped motion"}, $\gamma > \omega_0$. Both values of $s$ are real and negative. The charge creeps back to zero with no swing, at the slower rate $\gamma - \sqrt{\gamma^2 - \omega_0^2}$.
:::

@fig:lac-rlc-regimes shows the three cases. The critical case returns fastest with no overshoot. It needs $\gamma = \omega_0$, so $R = 2\sqrt{L/C}$. You might expect a still larger resistance to stop the charge sooner, but it gives a slower creep. At large $\gamma$ the slow rate is close to $\omega_0^2/(2\gamma)$, which falls as $R$ grows, because a large resistance lets little current flow. @fig:lac-roots shows the two values of $s$ in the complex plane as $R$ grows.

::: figure fig:lac-rlc-regimes {fig=e1-11-rlc-regimes width=0.8 interactive=rlc-regimes}
The charge of a series RLC circuit that starts with $q_0$ and no current, against $\omega_0t$. Under damped, $\gamma = 0.1\,\omega_0$ (colour): it swings with an amplitude that falls. Critically damped, $\gamma = \omega_0$ (solid): the fastest return with no overshoot. Over damped, $\gamma = 3\,\omega_0$ (dashed): a slow creep.
:::

::: figure fig:lac-roots {fig=e1-11-roots width=0.8}
The two values of $s$ in @eq:lac-rlc-roots in the complex plane, in units of $\omega_0$, as $R$ grows from zero. While $\gamma < \omega_0$ they lie on the circle $|s| = \omega_0$. They meet at $-\omega_0$ when $\gamma = \omega_0$. For larger $\gamma$ they move apart along the real axis, one toward zero and one away from it. The dots mark $\gamma/\omega_0 = 0.1$, 0.5, 1 and 2.
:::

## The quality factor

A good tuned circuit swings many times before the swing dies away, as a good bell rings for a long time. One number measures this. The [quality factor]{.idx sub="of an RLC circuit"} of a series RLC circuit is
$$ Q = \frac{\omega_0}{2\gamma} = \frac{\omega_0L}{R} . $$ {#eq:lac-q}
It is a pure number. @sec:dmp-energy-q defines the quality factor of every damped oscillator by @eq:dmp-q. Its $\gamma$ is the rate at which the energy falls, twice the $\gamma$ of the circuit, so the two forms agree.

For light damping, $Q \gg 1$, the energy is proportional to the square of the amplitude, so it falls as $e^{-2\gamma t}$. In one period $2\pi/\omega_0$ it loses the fraction $2\gamma\times2\pi/\omega_0 = 2\pi/Q$. So $Q$ is $2\pi$ times the energy stored over the energy lost in one cycle, the form @eq:dmp-q-energy that holds for every weakly damped oscillator. The amplitude falls by the factor $e$ in the time $1/\gamma$, which is $Q/\pi$ cycles. A circuit with $Q = 100$ rings for about 30 cycles, and a circuit with $Q = 0.5$ is critically damped. @sec:lac-ac shows that the same $Q$ sets how sharply a driven circuit picks one frequency.

::: example ex:lac-ringing (A ringing circuit)
A coil of $L = \qty{10}{mH}$ with a resistance of $R = \qty{2.0}{\Omega}$ is joined to a charged capacitor of $C = \qty{1.0}{\mu F}$. Find the frequency, the damping rate, the quality factor, and the resistance that makes the circuit critically damped.

Estimate first: $LC = \qty{1e-8}{s^2}$, so $\omega_0$ is $\qty{1e4}{rad/s}$, and the frequency is near $\qty{1.6}{kHz}$.

@eq:lac-lc-omega, @eq:lac-gamma and @eq:lac-q give
$$ \omega_0 = \frac{1}{\sqrt{LC}} = \qty{1.00e4}{rad/s} , $$
$$ f_0 = \frac{\omega_0}{2\pi} = \qty{1.59}{kHz} , $$
$$ \gamma = \frac{R}{2L} = \qty{100}{s^-1} , $$
$$ Q = \frac{\omega_0}{2\gamma} = \qty{50}{} . $$
The damping is light, and $\omega_\mathrm{d}$ differs from $\omega_0$ by less than 1 part in $10^4$. The amplitude falls to $1/e$ of its first value after $1/\gamma = \qty{10}{ms}$, that is after $Q/\pi$, or about 16 cycles, @fig:lac-rlc-decay (a). The critical resistance is
$$ R_\mathrm{c} = 2\sqrt{\frac{L}{C}} = \qty{200}{\Omega} . $$
Check the unit: $\mathrm{H/F} = (\mathrm{V\,s/A})/(\mathrm{A\,s/V}) = \mathrm{V^2/A^2} = \Omega^2$.
:::

::: figure fig:lac-rlc-decay {fig=e1-11-rlc-decay width=1}
The charge of the circuit of @ex:lac-ringing, over its first value, against the time. (a) With $R = \qty{2.0}{\Omega}$, $Q = 50$: the amplitude falls inside the dashed curves $\pm e^{-\gamma t}$, to 0.37 of its first value after $\qty{10}{ms}$. (b) With $R = \qty{20}{\Omega}$, $Q = 5$: the swing dies away after a few cycles.
:::

::: check chk:lac-lc
1. In an LC circuit the energy is shared equally between the capacitor and the coil. What is the charge then, as a fraction of $q_0$?
2. At the moment when the capacitor of an LC circuit is empty, where is the energy?
3. A coil of $\qty{50}{mH}$ is joined to a capacitor of $\qty{2.0}{\mu F}$. What series resistance makes the circuit critically damped?
:::
