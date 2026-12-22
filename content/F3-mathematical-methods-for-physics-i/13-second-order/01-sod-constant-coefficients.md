---
title: Constant coefficients
---

A mass on a spring, a pendulum at small angles and a circuit with a coil and a capacitor obey equations that tie a quantity to its first and its second derivative. When the coefficients are constants, one guess solves them all. This section makes the guess, finds the three kinds of answer it gives, and fixes the two constants that a second-order equation leaves open.

## The equation and the guess

A *linear second-order equation with constant coefficients* has the form
$$ a\,\ddot x + b\,\dot x + c\,x = 0 , $$ {#eq:sod-homogeneous}
with real constants $a \ne 0$, $b$ and $c$, and dots for derivatives with respect to the time $t$. It is *homogeneous*: the right side is zero. Two facts follow from the linearity. If $x_1$ and $x_2$ are solutions, so is each combination $C_1 x_1 + C_2 x_2$, because the derivatives of a sum are the sums of the derivatives. And the equation fixes the second derivative from the first two, so a solution is fixed once $x(0)$ and $\dot x(0)$ are given: two initial values, as Newton's law needs a position and a velocity. The theorems of math3:N4, Chapters 2 and 3, say so, and here they hold on the whole time axis, since the coefficients are constants.

Try $x = e^{st}$ with a constant $s$, the function that the first-order equations of Chapter 12 gave. Each derivative brings down a factor $s$, so @eq:sod-homogeneous becomes $(a s^2 + b s + c)\,e^{st} = 0$. The exponential is never zero, so $e^{st}$ is a solution exactly when
$$ a s^2 + b s + c = 0 , $$ {#eq:sod-characteristic}
the *characteristic equation*. A differential equation has turned into a quadratic. Its roots are
$$ s_{1,2} = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a} , $$
and the sign of $b^2 - 4ac$ sorts the solutions into three kinds.

## Two real roots

If $b^2 - 4ac > 0$, the roots are real and different, and
$$ x(t) = C_1\,e^{s_1 t} + C_2\,e^{s_2 t} . $$ {#eq:sod-real-roots}
For $\ddot x + 5\dot x + 4x = 0$ the characteristic equation $s^2 + 5s + 4 = (s + 1)(s + 4) = 0$ gives $s = -1$ and $s = -4$. With $x(0) = 1$ and $\dot x(0) = 0$, the two conditions $C_1 + C_2 = 1$ and $-C_1 - 4C_2 = 0$ give $C_1 = 4/3$ and $C_2 = -1/3$, so $x = (4e^{-t} - e^{-4t})/3$. The term with the faster root dies first, and the slow one sets how long the motion lasts. With both roots negative the solution creeps back to zero without crossing it more than once.

## A double root

If $b^2 - 4ac = 0$, the one root $s = -b/(2a)$ gives only one exponential, and a second-order equation needs two independent solutions. The second is $t\,e^{st}$. To check it for $\ddot x + 2\gamma\dot x + \gamma^2 x = 0$, which has the double root $s = -\gamma$: with $x = t\,e^{-\gamma t}$, $\dot x = (1 - \gamma t)\,e^{-\gamma t}$ and $\ddot x = (\gamma^2 t - 2\gamma)\,e^{-\gamma t}$, and the sum $\ddot x + 2\gamma \dot x + \gamma^2 x$ is $(\gamma^2 t - 2\gamma + 2\gamma - 2\gamma^2 t + \gamma^2 t)\,e^{-\gamma t} = 0$. So
$$ x(t) = (C_1 + C_2\,t)\,e^{st} . $$ {#eq:sod-double-root}

## Complex roots

If $b^2 - 4ac < 0$, the roots are a complex pair $s = -\gamma \pm i\omega$ with $\gamma = b/(2a)$ and $\omega = \sqrt{4ac - b^2}/(2a)$. The exponential of a complex number, by Euler's formula @eq:vec-euler, is $e^{(-\gamma + i\omega)t} = e^{-\gamma t}(\cos\omega t + i\sin\omega t)$. Since the coefficients are real, the real and the imaginary part of a complex solution are solutions too, and they give
$$ x(t) = e^{-\gamma t}\,(A\cos\omega t + B\sin\omega t) . $$ {#eq:sod-complex-roots}
The solution swings with the angular frequency $\omega$, the imaginary part of the root, inside an envelope $e^{-\gamma t}$ set by the real part. With $b = 0$ there is no decay, and the swing goes on for ever: $\ddot x + \omega^2 x = 0$ has $x = A\cos\omega t + B\sin\omega t$.

A root in the complex plane tells how the solution behaves (@fig:sod-roots). Its distance to the left of the imaginary axis is the rate of decay; its height above the real axis is the angular frequency. A root on the right of the axis would give a solution that grows, which no passive spring or circuit does.

::: figure fig:sod-roots {fig=f3-13-roots width=1 interactive=root-locus}
(a) The roots of $s^2 + 2\gamma s + \omega_0^2 = 0$ with $\omega_0 = \qty{1}{s^{-1}}$ in the complex plane, for $\gamma$ from 0 to \qty{2}{s^{-1}}. As $\gamma$ grows from zero, the pair moves from $\pm i$ along the unit circle (solid) to $-1$, where the roots meet, and then splits along the real axis (dashed). The dots are the roots for $\gamma = 0.25$, $1$ and \qty{1.5}{s^{-1}}. (b) The solutions with $x(0) = 1$ and $\dot x(0) = 0$ for the same three values of $\gamma$: 0.25 (solid), 1 (dashed) and 1.5 (dotted).
:::

::: example ex:sod-complex (Two initial values)
Solve $\ddot x + 4\dot x + 13x = 0$ with $x(0) = 1$ and $\dot x(0) = 0$. Find $x$ at $t = 0.5$ and the first time at which $x = 0$, and check the solution by putting it back.

*Estimate.* The swing has $\omega^2 \approx 13$, so $\omega$ is between 3 and 4 and a quarter of a swing takes about $\pi/7 \approx 0.45$; the drag term will delay the first zero a little beyond that.

*Roots.* The characteristic equation is $s^2 + 4s + 13 = 0$, with $b^2 - 4ac = 16 - 52 = -36$, so $s = -2 \pm 3i$: $\gamma = 2$ and $\omega = 3$.

*Constants.* By @eq:sod-complex-roots, $x = e^{-2t}(A\cos 3t + B\sin 3t)$. At $t = 0$, $x = A = 1$. The derivative is $\dot x = e^{-2t}\big((3B - 2A)\cos 3t - (3A + 2B)\sin 3t\big)$, so $\dot x(0) = 3B - 2A = 0$ and $B = 2/3$:
$$ x(t) = e^{-2t}\left(\cos 3t + \tfrac{2}{3}\sin 3t\right) . $$

*Values.* At $t = 0.5$: $e^{-1} = 0.367879$, $\cos 1.5 = 0.070737$ and $\sin 1.5 = 0.997495$, so $x = 0.367879 \times 0.735734 = 0.270661$. The first zero is where $\tan 3t = -3/2$ with $3t$ in the second quadrant: $3t = \pi - \arctan 1.5 = 2.158799$, so $t = 0.719600$.

*Check.* With $A = 1$ and $B = 2/3$ the derivative is $\dot x = -\tfrac{13}{3}\,e^{-2t}\sin 3t$, and once more $\ddot x = e^{-2t}\big(\tfrac{26}{3}\sin 3t - 13\cos 3t\big)$. Then $\ddot x + 4\dot x + 13x = e^{-2t}\big(\tfrac{26}{3} - \tfrac{52}{3} + \tfrac{26}{3}\big)\sin 3t + e^{-2t}(-13 + 13)\cos 3t = 0$. The first zero at 0.72 lies beyond the quarter swing $\pi/6 = 0.52$ of $\cos 3t$, as the estimate said.
:::

::: check chk:sod-constant-coefficients
1. Find the roots of the characteristic equation of $\ddot x + 6\dot x + 9x = 0$ and write the general solution.
2. Which of the three kinds of root does $2\ddot x + \dot x + 3x = 0$ have?
3. Show that $x = \cos 2t$ solves $\ddot x + 4x = 0$, and find the solution with $x(0) = 0$ and $\dot x(0) = 1$.
4. Why does a second-order equation need two initial values?
:::
