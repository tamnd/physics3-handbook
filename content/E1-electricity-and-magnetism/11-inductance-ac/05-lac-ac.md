---
title: AC circuits and impedance
---

The socket in the wall gives a voltage that swings to and fro fifty times a second, and a radio station sends a voltage that swings a million times a second. A voltage of the form $V(t) = V_0\cos(\omega t)$ is an [alternating voltage]{.idx}, and a circuit driven by it is an AC circuit. $V_0$ is the amplitude, the largest value of the voltage. In this section we find the current that such a voltage drives through a resistor, a coil and a capacitor, one at a time and in series. Then we find the resonance of the series RLC circuit, which tunes the radio.

A circuit with a coil or a capacitor does not follow the source at once. When the source is switched on, the current has a part that oscillates at the frequency of the source, and the free swing of @sec:lac-lc, which dies away as $e^{-\gamma t}$. After a few times $1/\gamma$ only the first part is left. This is the [steady state]{.idx sub="of an AC circuit"}, and in this section every current is the steady current.

## One part at a time

@fig:lac-ac-elements shows the voltage and the current of each part on its own.

::: figure fig:lac-ac-elements {fig=e1-11-ac-elements width=1}
The voltage $V$ (solid) and the current $I$ (colour) of one part driven by an alternating source, against $t/T$, each over its amplitude. (a) A resistor: the two are in step. (b) A coil: the voltage is a quarter of a period ahead of the current. (c) A capacitor: the current is a quarter of a period ahead of the voltage.
:::

A resistor. Ohm's law holds at each moment, so the current $V_0\cos(\omega t)/R$ rises and falls in step with the voltage. Its amplitude is $I_0 = V_0/R$.

A coil. Let the current be $I = I_0\cos(\omega t)$. By @eq:lac-inductor-voltage the voltage of the coil is
$$ V = L\frac{\mathrm{d}I}{\mathrm{d}t} = -\omega LI_0\sin(\omega t) = \omega LI_0\cos\left(\omega t + \frac{\pi}{2}\right) . $$
The voltage is largest where the current changes fastest, so it peaks a quarter of a period before the current does. Its amplitude is $V_0 = \omega LI_0$.

A capacitor. Let the voltage be $V = V_0\cos(\omega t)$. The charge is $CV$, so the current is
$$ I = C\frac{\mathrm{d}V}{\mathrm{d}t} = -\omega CV_0\sin(\omega t) = \omega CV_0\cos\left(\omega t + \frac{\pi}{2}\right) . $$
Now the current peaks a quarter of a period before the voltage: the capacitor must take charge before its voltage can rise.

For the coil and the capacitor the ratio of the amplitudes, $V_0/I_0$, plays the part of a resistance. It is called the **reactance**:
$$ X_L = \omega L , \qquad X_C = \frac{1}{\omega C} . $$ {#eq:lac-reactance}
Its unit is the ohm: $\omega L$ is in $\mathrm{s^{-1}\,V\,s/A} = \Omega$. The reactance of a coil grows with the frequency, since a fast change needs a large voltage. The reactance of a capacitor falls with the frequency, since a fast swing moves charge on and off the plates before much of it piles up. A coil of $\qty{10}{mH}$ has $X_L = \qty{3.1}{\Omega}$ at $\qty{50}{Hz}$ and $\qty{100}{\Omega}$ at $\qty{1.59}{kHz}$. A capacitor of $\qty{1.0}{\mu F}$ has $X_C = \qty{3.2}{k\Omega}$ at $\qty{50}{Hz}$ and $\qty{100}{\Omega}$ at $\qty{1.59}{kHz}$, @fig:lac-reactance. At a steady current, $\omega = 0$, the ideal coil is a plain wire and the capacitor is a gap.

::: figure fig:lac-reactance {fig=e1-11-reactance width=0.8}
The reactance $X_L = \omega L$ of a coil of $\qty{10}{mH}$ and $X_C = 1/(\omega C)$ of a capacitor of $\qty{1.0}{\mu F}$ against the frequency $f = \omega/2\pi$, with a resistance of $\qty{10}{\Omega}$ for comparison (dotted). The two reactances are equal, $\qty{100}{\Omega}$, at $f_0 = \qty{1.59}{kHz}$. The dashed curve is $|Z|$ of the three parts in series, from @eq:lac-z-series.
:::

## Phasors

In a series circuit you must add three voltages that peak at different moments, and a sum of shifted cosines is slow work. There is a shorter way. All the signals of the circuit share the frequency of the source, so a signal $A\cos(\omega t + \varphi)$ needs only two numbers, the amplitude $A$ and the phase $\varphi$. A complex number holds two numbers too. With $e^{i\theta} = \cos\theta + i\sin\theta$ (math3:N1, Chapter 16),
$$ A\cos(\omega t + \varphi) = \mathrm{Re}\left[A e^{i\varphi}\,e^{i\omega t}\right] . $$ {#eq:lac-phasor}
The complex number $Ae^{i\varphi}$ is the **phasor** of the signal. Draw it as an arrow of length $A$ at the angle $\varphi$, and let the arrow turn at the rate $\omega$: its shadow on the real axis is the signal, @fig:lac-phasors (a). We write the phasor of a current as $\hat{I}$ and of a voltage as $\hat{V}$.

::: figure fig:lac-phasors {fig=e1-11-phasors width=1 interactive=phasors}
(a) A phasor of length $A$ turns at the rate $\omega$. Its shadow on the real axis, $A\cos(\omega t + \varphi)$, is the signal, drawn against $\omega t$ to the right. (b) The phasors of a series RLC circuit at $\qty{2.00}{kHz}$, from @ex:lac-driven. The current phasor $\hat{I}$ lies on the real axis. $\hat{V}_R$ is along it, $\hat{V}_L$ is a quarter turn ahead and $\hat{V}_C$ a quarter turn behind. Their sum, tip to tail, is the phasor $\hat{V}$ of the source, at the angle $\varphi$.
:::

Two rules make phasors useful. First, signals of one frequency add as their phasors add, as arrows, tip to tail. Second, a derivative becomes a product: the derivative of $e^{i\omega t}$ is $i\omega e^{i\omega t}$, so $\mathrm{d}/\mathrm{d}t$ multiplies the phasor by $i\omega$. A product with $i = e^{i\pi/2}$ turns an arrow a quarter turn ahead.

Apply the second rule to the three parts. For a resistor $\hat{V} = R\hat{I}$. For a coil $\hat{V} = L\,i\omega\hat{I}$. For a capacitor $\hat{I} = C\,i\omega\hat{V}$. In each case the voltage phasor is a complex number times the current phasor. That number is the **impedance** $Z = \hat{V}/\hat{I}$:
$$ Z_R = R , \qquad Z_L = i\omega L , \qquad Z_C = \frac{1}{i\omega C} = -\frac{i}{\omega C} . $$ {#eq:lac-impedances}
The size of $Z$ is the ratio of the amplitudes, $V_0/I_0$, and its angle is the angle by which the voltage is ahead of the current. The factor $i$ of the coil says that its voltage is a quarter period ahead. The factor $-i$ of the capacitor says that its voltage is a quarter period behind.

[Kirchhoff's rules]{.idx sub="for phasors"} hold for the phasors, because they hold at each moment and the phasors add as the signals do. So the rules of Chapter 6 for resistors hold for impedances. Impedances in series add. For impedances in parallel, the reciprocals add.

## The driven series RLC circuit

Put a resistor, a coil and a capacitor in series with an alternating source, @fig:lac-driven (a).

::: figure fig:lac-driven {fig=e1-11-driven width=1}
(a) A series RLC circuit driven by the alternating source $V_0\cos(\omega t)$, drawn as a circle with a wave in it. The current $I$ is the same in all three parts. (b) The amplitudes of the voltages of the circuit of @ex:lac-driven at resonance, $\qty{1.59}{kHz}$. The source gives $\qty{1.0}{V}$, and so does the resistor. The coil and the capacitor each have $\qty{10}{V}$, ten times as much, but their voltages are opposite at each moment and cancel.
:::

::: derivation der:lac-driven (The current of a driven RLC circuit)
The loop rule of @eq:lac-rlc-ode gets the voltage of the source on the right:
$$ L\frac{\mathrm{d}^2q}{\mathrm{d}t^2} + R\frac{\mathrm{d}q}{\mathrm{d}t} + \frac{q}{C} = V_0\cos(\omega t) . $$ {#eq:lac-driven-ode}
Look for a steady solution at the frequency of the source, $q = \mathrm{Re}[\hat{q}\,e^{i\omega t}]$. Each derivative multiplies the phasor by $i\omega$, and the source has the phasor $V_0$, so $(-\omega^2L + i\omega R + 1/C)\hat{q} = V_0$. The current is $\hat{I} = i\omega\hat{q}$. Divide by $i\omega$:
$$ \hat{I} = \frac{V_0}{Z} , \qquad Z = R + i\omega L + \frac{1}{i\omega C} = R + i\left(\omega L - \frac{1}{\omega C}\right) . $$ {#eq:lac-z-series}
This is the sum of the three impedances of @eq:lac-impedances, as the rule for parts in series says. Write $X = \omega L - 1/(\omega C)$. The size and the angle of $Z$ are
$$ |Z| = \sqrt{R^2 + X^2} , \qquad \tan\varphi = \frac{X}{R} . $$ {#eq:lac-z-size}
So the current is $I = I_0\cos(\omega t - \varphi)$, with
$$ I_0 = \frac{V_0}{\sqrt{R^2 + \left(\omega L - 1/(\omega C)\right)^2}} . $$ {#eq:lac-i0}
:::

::: lean der:lac-driven
Lean checks this derivation for $R > 0$ and $\omega \ne 0$. It assumes that the complex number $\hat{q}$ obeys $(-\omega^2L + i\omega R + 1/C)\hat{q} = V_0$. From this it shows that $q = \mathrm{Re}[\hat{q}\,e^{i\omega t}]$ solves @eq:lac-driven-ode at each time, that $i\omega\hat{q} = V_0/Z$ with $Z$ of @eq:lac-z-series, that $|Z| = \sqrt{R^2 + X^2}$, and that $|\hat{I}| = |V_0|/\sqrt{R^2 + X^2}$, as in @eq:lac-i0. Lean does not check the angle $\varphi$. Lean also checks @der:lac-z-minimum for $R > 0$, $L > 0$ and $C > 0$. At each $\omega$ it shows $|Z| \ge R$, with equality exactly when $X = 0$, and $|V_0|/|Z| \le |V_0|/R$. For $\omega > 0$, it shows that $X = 0$ exactly when $\omega = 1/\sqrt{LC}$.
:::

The current falls behind the source by the angle $\varphi$. Above the frequency where $X = 0$ the coil wins, $\varphi$ is positive, and the current lags. Below it the capacitor wins, $\varphi$ is negative, and the current leads. @fig:lac-z-plane shows $Z$ as an arrow in the complex plane. As $\omega$ grows, its tip moves up the line $\mathrm{Re}\,Z = R$.

::: figure fig:lac-z-plane {fig=e1-11-z-plane width=0.6}
The impedance $Z$ of the circuit of @ex:lac-driven in the complex plane, at $\qty{1.00}{kHz}$, at $f_0 = \qty{1.59}{kHz}$ and at $\qty{2.00}{kHz}$, drawn to scale. All the tips lie on the vertical line $\mathrm{Re}\,Z = R$. The angle $\varphi$ of each arrow is the lag of the current. At $f_0$ the arrow is $R$ itself.
:::

## Resonance

The amplitude of the current, @eq:lac-i0, is largest when $X = 0$, that is when $\omega L = 1/(\omega C)$. This happens at
$$ \omega_0 = \frac{1}{\sqrt{LC}} , $$
the frequency of the free LC circuit of @eq:lac-lc-omega.

::: derivation der:lac-z-minimum (The smallest impedance)
Keep $R > 0$, $L > 0$ and $C > 0$ fixed, and let $\omega > 0$ change. Only $X = \omega L - 1/(\omega C)$ depends on $\omega$, and $X^2 \ge 0$, so
$$ |Z| = \sqrt{R^2 + X^2} \ge \sqrt{R^2} = R , $$
with equality exactly when $X = 0$. So @eq:lac-i0 gives $I_0 = V_0/|Z| \le V_0/R$, again with equality exactly when $X = 0$. Multiply $\omega L = 1/(\omega C)$ by $\omega/L$. Then $\omega^2 = 1/(LC)$, and its only positive root is $\omega_0 = 1/\sqrt{LC}$.
:::

Push a child on a swing in time with the swing, and small pushes build up a large motion. The large response of a system driven at its own frequency is called resonance, and in a circuit it is **electrical resonance**. At resonance the voltages of the coil and the capacitor cancel, $Z = R$, the current is $V_0/R$, and it is in step with the source. The voltage of the capacitor then has the amplitude
$$ V_{C} = \frac{I_0}{\omega_0C} = \frac{V_0}{R}\,\omega_0L = QV_0 , $$ {#eq:lac-vc-res}
with $Q = \omega_0L/R$ from @eq:lac-q. A circuit with $Q = 100$ has a hundred times the voltage of the source across its capacitor.

::: derivation der:lac-width (The width of the resonance)
Write $x = \omega/\omega_0$. With $L = 1/(\omega_0^2C)$, $\omega L - 1/(\omega C) = \omega_0L(x - 1/x)$, and $\omega_0L = QR$. So @eq:lac-i0 becomes
$$ \frac{I_0}{V_0/R} = \frac{1}{\sqrt{1 + Q^2\left(x - 1/x\right)^2}} . $$ {#eq:lac-resonance}
The power that the resistor takes is proportional to $I_0^2$ (@sec:lac-power). It falls to half of its peak where $Q(x - 1/x) = \pm1$, that is where $X = \pm R$. Then $\omega^2 \mp (R/L)\omega - \omega_0^2 = 0$, and with $\gamma = R/(2L)$ the two positive roots are
$$ \omega_\pm = \sqrt{\omega_0^2 + \gamma^2} \pm \gamma . $$ {#eq:lac-half-power}
These are the [half-power points]{.idx key="half-power point"}. The distance between them is the [bandwidth]{.idx},
$$ \Delta\omega = \omega_+ - \omega_- = \frac{R}{L} = \frac{\omega_0}{Q} . $$ {#eq:lac-bandwidth}
At each half-power point $X = \pm R$, so $\tan\varphi = \pm1$ and the current is $45^\circ$ off the source.
:::

@fig:lac-resonance shows the [resonance curve]{.idx} and the phase for three values of $Q$. A large $Q$ gives a narrow, tall peak, and a phase that jumps from $-90^\circ$ to $+90^\circ$ over a small range of frequency. A small $Q$ gives a broad hump. The quality factor of @sec:lac-lc has two faces: the number of free swings before the ringing dies away, and the sharpness of the driven peak.

::: figure fig:lac-resonance {fig=e1-11-resonance width=1 interactive=resonance}
A series RLC circuit with $L = \qty{10}{mH}$ and $C = \qty{1.0}{\mu F}$, driven at $\omega$, for $R = \qty{50}{\Omega}$ ($Q = 2$, dashed), $\qty{10}{\Omega}$ ($Q = 10$, colour) and $\qty{2.0}{\Omega}$ ($Q = 50$, solid), on a log scale of $\omega/\omega_0$. (a) The amplitude of the current over its peak value $V_0/R$, @eq:lac-resonance. The bar marks the bandwidth $R/L$ of the circuit with $Q = 10$, where the curve crosses $1/\sqrt{2}$. (b) The lag $\varphi$ of the current. The dots come from @sim:lac-rlc, which solves @eq:lac-driven-ode from rest and reads the current after the swing has settled.
:::

::: example ex:lac-driven (A driven circuit at and off resonance)
A source of amplitude $V_0 = \qty{1.0}{V}$ drives a resistor of $R = \qty{10}{\Omega}$, a coil of $L = \qty{10}{mH}$ and a capacitor of $C = \qty{1.0}{\mu F}$ in series. Find the resonance frequency, the current and the voltage of each part at resonance, and the bandwidth. Then find the current and the voltages at $\qty{2.00}{kHz}$.

Estimate first: these are the parts of @ex:lac-ringing with five times the resistance, so $\omega_0 = \qty{1.00e4}{rad/s}$ and $Q = 50/5 = 10$.

At resonance, @eq:lac-lc-omega, @eq:lac-vc-res and @eq:lac-bandwidth give
$$ f_0 = \frac{1}{2\pi\sqrt{LC}} = \qty{1.59}{kHz} , $$
$$ I_0 = \frac{V_0}{R} = \qty{0.10}{A} , $$
$$ V_L = V_C = \omega_0LI_0 = \qty{10}{V} , $$
$$ \Delta\omega = \frac{R}{L} = \qty{1000}{rad/s} . $$
The bandwidth is $\Delta f = \Delta\omega/2\pi = \qty{159}{Hz}$, and by @eq:lac-half-power the half-power points are at $\qty{1514}{Hz}$ and $\qty{1673}{Hz}$. The resistor has the whole voltage of the source, $\qty{1.0}{V}$, @fig:lac-driven (b).

At $f = \qty{2.00}{kHz}$, $\omega = \qty{1.257e4}{rad/s}$, and @eq:lac-reactance gives
$$ X_L = \omega L = \qty{125.7}{\Omega} , $$
$$ X_C = \frac{1}{\omega C} = \qty{79.6}{\Omega} . $$
So $X = \qty{46.1}{\Omega}$, and @eq:lac-z-size gives
$$ |Z| = \sqrt{R^2 + X^2} = \qty{47.2}{\Omega} , $$
$$ \varphi = \arctan\frac{X}{R} = 77.8^\circ , $$
$$ I_0 = \frac{V_0}{|Z|} = \frac{\qty{1.0}{V}}{\qty{47.2}{\Omega}} = \qty{21.2}{mA} . $$
The amplitudes of the voltages are $V_R = I_0R = \qty{0.212}{V}$, $V_L = I_0X_L = \qty{2.66}{V}$ and $V_C = I_0X_C = \qty{1.69}{V}$. They add to $\qty{4.56}{V}$, much more than the $\qty{1.0}{V}$ of the source. The voltages are not in step, and only their phasors add, @fig:lac-phasors (b): $\sqrt{0.212^2 + (2.66 - 1.69)^2} = 0.99$, which is $\qty{1.0}{V}$ to the precision of the data. A step of $\qty{0.41}{kHz}$ above $f_0$ has cut the current to a fifth.
:::

A radio uses the same curve. The [tuned circuit]{.idx} of @fig:lac-opening (b) has $Q = 100$ at $\qty{999}{kHz}$, so its bandwidth is $\Delta f = f_0/Q = \qty{9.99}{kHz}$. By @eq:lac-resonance the stations $\qty{9}{kHz}$ away, at $\qty{990}{kHz}$ and $\qty{1008}{kHz}$, get 0.484 and 0.487 of the current of the station it is tuned to. A larger $Q$ would cut them further, but it would also cut the edges of the band that carries the sound of the wanted station.

::: simulation sim:lac-rlc (The driven RLC circuit, step by step) {sim=rlc}
The program `sims/E1/rlc` solves @eq:lac-driven-ode by the fourth-order Runge-Kutta method, with at least 200 steps in each period. For each frequency the circuit starts at rest and runs for 25 decay times $2L/R$, so the transient falls by a factor $e^{25}$. Then the program reads the amplitude and the lag of the current over two more periods. These give the dots of @fig:lac-resonance, which agree with $V_0/|Z|$ to $3\times10^{-7}$ and with the formula for the lag to $8\times10^{-7}$ rad. The program finds the half-power points of the circuit of @ex:lac-driven by bisection, at $\qty{9512.49}{rad/s}$ and $\qty{10512.49}{rad/s}$. They are $\qty{1000.00}{rad/s}$ apart, which is $R/L$. With $R = 0$ the circuit should keep its energy, and in 1000 periods the steps lose $2.7\times10^{-6}$ of it. Change $R$, $L$ and $C$ with the flags `-r`, `-l` and `-c`, and the steps in each period with `-steps`.
:::

::: check chk:lac-ac
1. A coil has the reactance $\qty{40}{\Omega}$ at $\qty{500}{Hz}$. What is its reactance at $\qty{2.0}{kHz}$? What is the reactance of a capacitor at $\qty{2.0}{kHz}$ if it has $\qty{40}{\Omega}$ at $\qty{500}{Hz}$?
2. In a series RLC circuit driven below its resonance frequency, does the current lead or lag the source?
3. Doubling the resistance of a series RLC circuit changes its resonance frequency, its bandwidth and its peak current. Which of the three stays the same, and what happens to the other two?
:::
