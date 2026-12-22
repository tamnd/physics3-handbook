---
title: The damped oscillator
---

Let a mass on a spring move in oil, and its swings shrink. To find how they shrink, we add the linear drag of @eq:dmp-linear-drag to the forces on the mass and solve the new equation of motion. The method, a [trial exponential]{.idx key="exponential trial solution"} with a complex exponent, works for every linear equation of this volume.

## The equation of motion

@fig:dmp-dashpot-fbd shows the model. A block of mass $m$ slides on a table with no friction. A spring of constant $k$ pulls it toward the position of equilibrium, and a [dashpot]{.idx}, a piston in a cylinder of oil, gives the drag force $-b\dot{x}$. When the block is to the right of equilibrium and moves to the right, both forces point to the left.

::: figure fig:dmp-dashpot-fbd {fig=m2-02-dashpot-fbd width=1}
(a) A block of mass $m$ joined to a wall by a spring $k$ and a dashpot $b$ side by side; $x$ is its displacement from equilibrium. (b) Its free-body diagram along the table, when $x > 0$ and $v > 0$: the spring force $-kx$ and the drag force $-bv$. The weight and the normal force cancel.
:::

::: definition def:dmp-damped-oscillator (Damped oscillator)
A **damped oscillator** is a mass $m$ on a spring of constant $k$ with a drag force $-b\dot{x}$ proportional to its velocity. By Newton's second law,
$$ m\ddot{x} + b\dot{x} + kx = 0 . $$ {#eq:dmp-equation}
Divide by $m$ and write $\omega_0 = \sqrt{k/m}$, the angular frequency that the oscillator has with no damping, and
$$ \gamma = \frac{b}{m} . $$ {#eq:dmp-gamma}
Then
$$ \ddot{x} + \gamma\dot{x} + \omega_0^2 x = 0 . $$ {#eq:dmp-standard}
The constant $\gamma$ is the **damping rate**. Its unit is $\unit{1/s}$.
:::

The equation is linear: if $x_1(t)$ and $x_2(t)$ are solutions, so is $C_1x_1 + C_2x_2$ for any constants. It is of second order, so a solution is fixed by the position and the velocity at one time, as in Chapter 1. We need two independent solutions, and every motion is a sum of them.

## A trial exponential

The derivative of $e^{st}$ is $se^{st}$, the same function times a constant. So an exponential may solve an equation that adds a function and its derivatives with constant coefficients.

::: derivation der:dmp-roots (The roots of the damped oscillator)
Try $x = Ce^{st}$ in @eq:dmp-standard, with $C$ a constant length and $s$ a constant that may be complex. Then $\dot{x} = sCe^{st}$ and $\ddot{x} = s^2Ce^{st}$, and
$$ (s^2 + \gamma s + \omega_0^2)\,Ce^{st} = 0 . $$
The exponential is never zero, so for $C \ne 0$ the function $Ce^{st}$ is a solution exactly when
$$ s^2 + \gamma s + \omega_0^2 = 0 . $$ {#eq:dmp-characteristic}
This is the [characteristic equation]{.idx} of the oscillator. Its roots are
$$ s_\pm = -\frac{\gamma}{2} \pm \sqrt{\frac{\gamma^2}{4} - \omega_0^2} . $$ {#eq:dmp-roots}
When the two roots differ, every solution is $x = C_+e^{s_+t} + C_-e^{s_-t}$, with $C_\pm$ fixed by $x(0)$ and $\dot{x}(0)$.
:::

::: lean der:dmp-roots
Lean checks this derivation with complex numbers. For real $\gamma$ and $\omega_0$, a complex $C \ne 0$ and a complex $s$, it shows that $x(t) = Ce^{st}$ solves @eq:dmp-standard at each real time exactly when $s^2 + \gamma s + \omega_0^2 = 0$. Lean takes the derivatives of $x$ itself. It does not check the last sentence, that every solution is a sum of the two exponentials.
:::

The sign under the square root splits the motion into three cases. If $\gamma < 2\omega_0$, the damping is weak, and the roots are complex. If $\gamma > 2\omega_0$, it is strong, and both roots are real and negative. If $\gamma = 2\omega_0$, the two roots are equal. @sec:dmp-regimes treats all three. Here we take the weak case, the one of the swing and the guitar.

## Weak damping

For $\gamma < 2\omega_0$ write the roots as $s_\pm = -\gamma/2 \pm i\omega_\mathrm{d}$, with
$$ \omega_\mathrm{d} = \sqrt{\omega_0^2 - \frac{\gamma^2}{4}} . $$ {#eq:dmp-omega-d}
A complex solution $\tilde{C}e^{s_+t}$ has a real part that is a solution too, because the coefficients of @eq:dmp-standard are real. With $\tilde{C} = Ae^{-i\varphi}$, as in Chapter 1,
$$ \operatorname{Re}\left(Ae^{-i\varphi}e^{(-\gamma/2 + i\omega_\mathrm{d})t}\right) = Ae^{-\gamma t/2}\cos(\omega_\mathrm{d}t - \varphi) . $$
So the motion is
$$ x(t) = Ae^{-\gamma t/2}\cos(\omega_\mathrm{d}t - \varphi) . $$ {#eq:dmp-underdamped}
The two constants $A$ and $\varphi$ are fixed by the start, as in Chapter 1. The block oscillates with the angular frequency $\omega_\mathrm{d}$, a little lower than $\omega_0$, and its swings shrink inside the two curves $\pm Ae^{-\gamma t/2}$. A pair of curves that bounds an oscillation and touches it near each turning point is its **envelope**. @fig:dmp-underdamped shows the motion and its envelope for $\gamma = \omega_0/8$.

::: figure fig:dmp-underdamped {fig=m2-02-underdamped width=1}
The motion of @eq:dmp-underdamped for $\gamma = \omega_0/8$, released from rest at $x_0$, over six periods. The dashed curves $\pm Ae^{-\gamma t/2}$ are the envelope. The time between two maxima is the period $T_\mathrm{d} = 2\pi/\omega_\mathrm{d}$ of the damped motion.
:::

Two numbers describe the motion. The period is $T_\mathrm{d} = 2\pi/\omega_\mathrm{d}$, the time between two maxima. The amplitude falls by the factor $e$ in the time $2/\gamma$, so each period it is multiplied by $e^{-\gamma T_\mathrm{d}/2}$, the same factor every time. This is the fixed fraction of @fig:dmp-swing-peaks, and the straight line of $\ln A$ against $t$ has the slope $-\gamma/2$.

For a release from rest at $x_0$, set $t = 0$ in $x$ and in $\dot{x}$:
$$ A\cos\varphi = x_0 , \qquad A\left(-\tfrac{\gamma}{2}\cos\varphi + \omega_\mathrm{d}\sin\varphi\right) = 0 , $$
so $\tan\varphi = \gamma/(2\omega_\mathrm{d})$ and $A = x_0/\cos\varphi$. The envelope starts a little above $x_0$, and the velocity is $\dot{x} = -(\omega_0^2/\omega_\mathrm{d})\,x_0e^{-\gamma t/2}\sin\omega_\mathrm{d}t$. It is zero at $t = 0, T_\mathrm{d}/2, T_\mathrm{d}, \dots$, so the turning points come every half period, as with no damping.

## The roots in the complex plane

You can read the motion from the place of the two roots in the complex plane. Their real part, $-\gamma/2$, is the rate at which the envelope falls, and their imaginary part, $\pm\omega_\mathrm{d}$, is the angular frequency. For weak damping
$$ |s_\pm|^2 = \frac{\gamma^2}{4} + \omega_\mathrm{d}^2 = \omega_0^2 , $$
so as $\gamma$ grows from 0 the roots move from $\pm i\omega_0$ round a circle of radius $\omega_0$, @fig:dmp-root-locus. They meet on the real axis at $-\omega_0$ when $\gamma = 2\omega_0$. With more damping they split along the real axis, one toward 0 and the other far to the left.

::: figure fig:dmp-root-locus {fig=m2-02-root-locus width=0.85}
The roots $s_\pm$ of @eq:dmp-characteristic in the complex plane, in units of $\omega_0$, as $\gamma$ grows. The dots mark $\gamma = 0$, $\omega_0$, $2\omega_0$ and $3\omega_0$. Up to $\gamma = 2\omega_0$ the roots move round the circle $|s| = \omega_0$. Beyond it they are real: at $\gamma = 3\omega_0$ they are $-0.382\,\omega_0$ and $-2.618\,\omega_0$.
:::

## How much does damping change the period?

By @eq:dmp-omega-d, $\omega_\mathrm{d} = \omega_0\sqrt{1 - \gamma^2/4\omega_0^2}$. For weak damping the square root is close to 1, and with $\sqrt{1 - u} \approx 1 - u/2$,
$$ \frac{\omega_\mathrm{d}}{\omega_0} \approx 1 - \frac{\gamma^2}{8\omega_0^2} . $$ {#eq:dmp-shift}
The change is of second order in $\gamma$, while the decay of the amplitude is of first order. So you see a small damping in the amplitude long before you can measure it in the period.

::: example ex:dmp-frequency-shift (An oscillator that decays fast keeps its period)
An oscillator has $\gamma = \omega_0/5$. By how much is its period longer than with no damping, and how much of its amplitude does it keep in each period?

By @eq:dmp-omega-d, $\omega_\mathrm{d}/\omega_0 = \sqrt{1 - 1/100} = 0.99499$, so the period is longer by the factor $1/0.99499 = 1.00504$, or 0.504 %. @eq:dmp-shift gives $1/200 = 0.5\,\%$. In one period the amplitude is multiplied by
$$ e^{-\gamma T_\mathrm{d}/2} = \exp\left(-\frac{\pi}{5 \times 0.99499}\right) = 0.532 . $$
The oscillator loses almost half its amplitude in each period, and its period changes by half of one per cent. For a swing that halves its amplitude only in 10 swings, the period is longer by about six parts in $10^5$. You cannot hear the damping in the pitch of a guitar note, only in its loudness.
:::

::: check chk:dmp-equation
1. A mass of $\qty{0.20}{kg}$ on a spring of $\qty{80}{N/m}$ moves in oil with $b = \qty{0.40}{kg/s}$. Find $\omega_0$, $\gamma$ and $\omega_\mathrm{d}$.
2. Show that $\gamma = b/m$ has the unit $\unit{1/s}$.
3. The roots of an oscillator are $s = (-0.5 \pm 3i)\,\unit{1/s}$. Find $\gamma$, $\omega_\mathrm{d}$ and $\omega_0$.
:::
