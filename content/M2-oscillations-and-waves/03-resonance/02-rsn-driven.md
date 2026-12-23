---
title: The driven oscillator
---

Hang a heavy nut on a rubber band, hold the top, and move your hand up and down in any rhythm you choose. After a confused start, the nut keeps the rhythm of your hand, not its own. How far it moves is another matter, for that depends on the rhythm you chose. To see how, we push the damped oscillator of Chapter 2 with a force that swings back and forth at a frequency of our choice. The complex exponential of Chapter 2 turns the problem into the division of two complex numbers.

## The equation of motion

@fig:rsn-driven-model shows the model. The block, the spring and the dashpot are those of @fig:dmp-dashpot-fbd. A motor turns a wheel at the angular frequency $\omega$, and a rod from a pin on the wheel pushes and pulls the block with the force $F_0\cos\omega t$. The frequency $\omega$ of the motor is ours to choose, and it need not be the natural frequency $\omega_0$ of the oscillator.

::: figure fig:rsn-driven-model {fig=m2-03-driven-model width=1}
(a) The damped oscillator of @fig:dmp-dashpot-fbd, pushed and pulled by a motor with the force $F_0\cos\omega t$. (b) The free-body diagram along the table at a moment when $x > 0$, $v > 0$ and the drive pushes to the right.
:::

::: definition def:rsn-driven-oscillator (Driven oscillator)
A **driven oscillator** is a damped oscillator acted on by a force that is a given function of time. For the force $F_0\cos\omega t$, Newton's second law gives
$$ m\ddot{x} + b\dot{x} + kx = F_0\cos\omega t , $$ {#eq:rsn-equation}
or, divided by $m$, with $\gamma = b/m$ and $\omega_0 = \sqrt{k/m}$ as in Chapter 2,
$$ \ddot{x} + \gamma\dot{x} + \omega_0^2x = \frac{F_0}{m}\cos\omega t . $$ {#eq:rsn-standard}
The force is called the drive, $\omega$ the [drive frequency]{.idx} and $F_0$ the [drive amplitude]{.idx}.
:::

The equation is still linear, but it is no longer homogeneous: $x = 0$ is not a solution, because the force moves the block even if it starts at rest. Two facts about linear equations do the work (math3:N4). If $x_\mathrm{p}$ is one solution of @eq:rsn-equation and $x_\mathrm{h}$ is any solution of the free equation of Chapter 2, @eq:dmp-equation, then $x_\mathrm{p} + x_\mathrm{h}$ is again a solution of @eq:rsn-equation. And every solution has this form, because the difference of two solutions of @eq:rsn-equation solves the free equation. So we need one solution of the driven equation; the free motions of Chapter 2 supply the rest.

## The complex amplitude

The drive is the real part of $F_0e^{i\omega t}$. Solve the equation with the complex force, and take the real part at the end. The real part of a solution is a solution of the real equation, because the coefficients $m$, $b$ and $k$ are real.

::: derivation der:rsn-complex-amplitude (The complex amplitude)
Try $z = \tilde{x}e^{i\omega t}$, with $\tilde{x}$ a complex constant, in
$$ \ddot{z} + \gamma\dot{z} + \omega_0^2z = \frac{F_0}{m}e^{i\omega t} . $$
Each derivative multiplies $z$ by $i\omega$, so $\dot{z} = i\omega z$ and $\ddot{z} = -\omega^2z$, and
$$ \left(\omega_0^2 - \omega^2 + i\gamma\omega\right)\tilde{x}\,e^{i\omega t} = \frac{F_0}{m}e^{i\omega t} . $$
The exponential cancels, and the equation holds at every time exactly when
$$ \tilde{x} = \frac{F_0/m}{\omega_0^2 - \omega^2 + i\gamma\omega} . $$ {#eq:rsn-complex-amplitude}
Then $x_\mathrm{p} = \operatorname{Re}\left(\tilde{x}e^{i\omega t}\right)$ solves @eq:rsn-standard.
:::

::: lean der:rsn-complex-amplitude
Lean checks this derivation for $\gamma \ne 0$ and $\omega \ne 0$, and for any real $F_0$, $\omega_0$ and $m$. It shows that $\omega_0^2 - \omega^2 + i\gamma\omega \ne 0$, and that a complex $\tilde{x}$ obeys the equation without the exponential exactly when it is @eq:rsn-complex-amplitude. It also shows that $x_\mathrm{p} = \operatorname{Re}(\tilde{x}e^{i\omega t})$ solves @eq:rsn-standard at each time, and that $|\tilde{x}| = |F_0/m|/\sqrt{(\omega_0^2 - \omega^2)^2 + \gamma^2\omega^2}$.
:::

The constant $\tilde{x}$ is the [complex amplitude]{.idx} of the motion. It holds two real numbers. Write it in polar form as $\tilde{x} = Ae^{-i\delta}$, with $A \ge 0$. Then
$$ x_\mathrm{p} = \operatorname{Re}\left(Ae^{-i\delta}e^{i\omega t}\right) = A\cos(\omega t - \delta) . $$
The block moves at the frequency of the drive, not at its own. Its amplitude $A$ is the size of $\tilde{x}$, and $\delta$ is the angle by which the motion lags behind the force. E1, Chapter 11, solved the driven RLC circuit in the same way, with the [impedance]{.idx} $Z$ of the circuit in the denominator.

The size of a quotient is the quotient of the sizes, and the angle of a quotient is the difference of the angles. The numerator $F_0/m$ is real and positive. The denominator has the real part $\omega_0^2 - \omega^2$ and the imaginary part $\gamma\omega > 0$, so its angle $\delta$ lies between 0 and $\pi$. This gives
$$ A = \frac{F_0/m}{\sqrt{(\omega_0^2 - \omega^2)^2 + \gamma^2\omega^2}} $$ {#eq:rsn-amplitude}
and
$$ \tan\delta = \frac{\gamma\omega}{\omega_0^2 - \omega^2} , \qquad 0 \le \delta \le \pi . $$ {#eq:rsn-lag}
The angle $\delta$ is the **phase lag** of the motion: the motion reaches each maximum a time $\delta/\omega$ after the force does. When $\omega > \omega_0$ the tangent is negative and $\delta$ lies between $\pi/2$ and $\pi$.

## Steady state and transient

The full solution is $x_\mathrm{p}$ plus a free motion of Chapter 2, with its two constants fixed by the start:
$$ x(t) = A\cos(\omega t - \delta) + Ce^{-\gamma t/2}\cos(\omega_\mathrm{d}t - \varphi) , $$ {#eq:rsn-general}
for weak damping. The second term dies away as $e^{-\gamma t/2}$, whatever the start. The first term stays as long as the drive does. The motion that remains after the start has died away is the **steady state**, and the part that dies away is the **transient**. The steady state does not remember how the motion began: the same drive gives the same $A$ and $\delta$ from every start. @sec:rsn-transients follows the transient; until then we study the steady state.

## The equation as a closed triangle

The three terms of @eq:rsn-standard become, for $z = \tilde{x}e^{i\omega t}$, three complex numbers times $\tilde{x}$: the spring term $\omega_0^2\tilde{x}$, the drag term $i\gamma\omega\tilde{x}$ and the inertia term $-\omega^2\tilde{x}$. Their sum is the force $F_0/m$. Draw them as arrows tip to tail, as in @fig:rsn-phasor. The spring arrow points along $\tilde{x}$, the inertia arrow points back against it, and the drag arrow is a quarter turn ahead. The arrow from the start to the last tip is the force, and its angle from $\tilde{x}$ is the lag $\delta$.

::: figure fig:rsn-phasor {fig=m2-03-phasor width=1}
The equation of motion in the complex plane, per unit of the amplitude, with $\tilde{x}$ along the real axis and $Q = 2$. The spring term $\omega_0^2\tilde{x}$, the inertia term $-\omega^2\tilde{x}$ and the drag term $i\gamma\omega\tilde{x}$, tip to tail, add up to the force $F_0/m$, which leads $\tilde{x}$ by $\delta$. (a) Below resonance the spring term wins over the inertia term, and $\delta = 48^\circ$. (b) Above resonance the inertia term wins, and $\delta = 132^\circ$.
:::

You can read the solution off the picture. The arrows of the spring and the inertia lie on one line and partly cancel. What is left of them, $(\omega_0^2 - \omega^2)\tilde{x}$, and the drag arrow $\gamma\omega\tilde{x}$ form the two sides of a right triangle whose long side is the force. Pythagoras gives @eq:rsn-amplitude. At $\omega = \omega_0$ the spring and the inertia cancel exactly. Then the drag arrow by itself must equal the force, and $\delta = \pi/2$.

## Units of the static stretch

A force $F_0$ held still stretches the spring by $F_0/k$. Measure the amplitude in units of this [static stretch]{.idx}, and the frequency in units of $\omega_0$, with $u = \omega/\omega_0$. Since $F_0/m = \omega_0^2F_0/k$ and $\gamma = \omega_0/Q$, @eq:rsn-amplitude and @eq:rsn-lag become
$$ \frac{A}{F_0/k} = \frac{1}{\sqrt{(1 - u^2)^2 + u^2/Q^2}} , \qquad \tan\delta = \frac{u/Q}{1 - u^2} . $$ {#eq:rsn-scaled}
Only $u$ and $Q$ appear. Every driven oscillator with the same $Q$, a bridge, a quartz crystal or a car on its springs, has the same curves in these units.

::: example ex:rsn-near-resonance (A mass driven near resonance)
A block of $\qty{0.50}{kg}$ on a spring of $k = \qty{20}{N/m}$ has $Q = 10$. A motor drives it with $F_0 = \qty{0.10}{N}$ at $\omega = 1.1\,\omega_0$. Find the amplitude and the lag of the steady state.

With $k = \qty{20}{N/m}$ and $m = \qty{0.50}{kg}$, the natural frequency is $\omega_0 = \sqrt{k/m} = \qty{6.32}{rad/s}$, so $\omega = \qty{6.96}{rad/s}$. The static stretch is $F_0/k = \qty{5.0}{mm}$. With $u = 1.1$, $1 - u^2 = -0.21$ and $u/Q = 0.11$, so by @eq:rsn-scaled
$$ \frac{A}{F_0/k} = \frac{1}{\sqrt{0.0441 + 0.0121}} = 4.22 , \qquad A = 4.22 \times \qty{5.0}{mm} = \qty{21}{mm} . $$
The tangent of the lag is $0.11/(-0.21) = -0.524$, and $\delta$ lies between $90^\circ$ and $180^\circ$, so $\delta = 180^\circ - 27.6^\circ = 152^\circ$. The block moves four times as far as the static stretch, and it is almost opposite to the force: it is to the left when the push to the right is largest.
:::

::: check chk:rsn-driven
1. Show that $z = \tilde{x}e^{i\omega t}$ has $\dot{z} = i\omega z$, and that $\tilde{x}$ of @eq:rsn-complex-amplitude has the unit of a length.
2. For $Q = 4$, find $A/(F_0/k)$ and $\delta$ at $\omega = 0.5\,\omega_0$, $\omega_0$ and $2\omega_0$.
3. A drive is switched on with the block at rest. After the start has died away, does the motion depend on whether the block had started at rest or moving?
:::
