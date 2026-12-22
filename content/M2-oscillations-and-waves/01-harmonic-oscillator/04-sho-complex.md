---
title: The complex amplitude
---

Cosines are awkward to calculate with. A derivative turns a cosine into a sine, and the sum of two cosines with different phases takes several lines of trigonometry. The circle of reference shows an easier way, because it turns an oscillation into a point that goes round a circle. Complex numbers turn this picture into algebra. So in this volume we write each oscillation, and later each wave, as the real part of a complex number that turns. A derivative of such a number is a product, and a differential equation becomes an equation of algebra. Chapter 3 shows how much work this saves. This section sets up the method on the simple oscillator, where you can check each step against the results of @sec:sho-solution.

## Arrows that turn

A [complex number]{.idx} $z = a + ib$, with $i^2 = -1$, is a point of the plane, or an arrow from the origin to that point (math3:S23). Its size is $|z| = \sqrt{a^2 + b^2}$. [Euler's formula]{.idx}
$$ e^{i\theta} = \cos\theta + i\sin\theta $$
gives the arrow of size 1 at the angle $\theta$ from the real axis. Each complex number can be written as $z = |z|e^{i\theta}$. Products are easy in this form: to multiply by $e^{i\alpha}$ is to turn the arrow by the angle $\alpha$. In particular, $i = e^{i\pi/2}$, so to multiply by $i$ is to turn by a quarter of a turn, counterclockwise.

Now let the angle grow with time: $e^{i\omega_0 t}$ is an arrow of size 1 that turns counterclockwise at the angular velocity $\omega_0$. Its real part is $\cos\omega_0 t$. This is the circle of reference again, with the real axis as the axis of $x$.

## The complex amplitude

For the motion $x = A\cos(\omega_0 t - \varphi)$ of @eq:sho-solution, define the **complex amplitude**
$$ \tilde{x} = A e^{-i\varphi} . $$
Then $\tilde{x}e^{i\omega_0 t} = Ae^{i(\omega_0 t - \varphi)}$, whose real part is $A\cos(\omega_0 t - \varphi)$. So
$$ x(t) = \operatorname{Re}\left(\tilde{x}\,e^{i\omega_0 t}\right) . $$ {#eq:sho-complex}
One complex number holds two real numbers: its size is the amplitude, $|\tilde{x}| = A$, and its angle is minus the phase constant. The real and imaginary parts of $\tilde{x}$ are the numbers $C$ and $S$ of @eq:sho-cs: $\tilde{x} = A\cos\varphi - iA\sin\varphi = C - iS$. @fig:sho-complex-arrow shows the arrow $\tilde{x}e^{i\omega_0 t}$ at one time, and its shadow on the real axis. This volume uses the same convention as the circuits of E1 Chapter 11: the physical quantity is the real part, and the time enters as $e^{i\omega t}$.

::: figure fig:sho-complex-arrow {fig=m2-01-complex-arrow width=0.75}
The arrow $\tilde{x}e^{i\omega_0 t}$ in the complex plane. At $t = 0$ it is $\tilde{x}$, at the angle $-\varphi$ below the real axis (dashed). As time goes on it turns counterclockwise at $\omega_0$. Its real part, the shadow on the real axis, is the position $x(t)$.
:::

## Derivatives become products

The derivative of a complex function of a real time is found part by part: if $z(t) = a(t) + ib(t)$, then $\dot{z} = \dot{a} + i\dot{b}$. So the [real part]{.idx key="complex number!real part"} of the derivative is the derivative of the real part.

::: derivation der:sho-complex-derivative (The derivative of a turning arrow)
Let $z(t) = \tilde{x}e^{i\omega_0 t}$, with $\tilde{x} = Ae^{-i\varphi}$, so that $z = A\cos(\omega_0 t - \varphi) + iA\sin(\omega_0 t - \varphi)$. Differentiate each part:
$$ \dot{z} = -A\omega_0\sin(\omega_0 t - \varphi) + iA\omega_0\cos(\omega_0 t - \varphi) = i\omega_0\left[A\cos(\omega_0 t - \varphi) + iA\sin(\omega_0 t - \varphi)\right] = i\omega_0 z . $$
The middle step uses $i \cdot i = -1$. The real part of $\dot{z}$ is $-A\omega_0\sin(\omega_0 t - \varphi)$, which is $\dot{x}$ from @eq:sho-velocity. So
$$ \dot{x} = \operatorname{Re}\left(i\omega_0\tilde{x}\,e^{i\omega_0 t}\right) , \qquad \ddot{x} = \operatorname{Re}\left(-\omega_0^2\tilde{x}\,e^{i\omega_0 t}\right) . $$
:::

Each time derivative multiplies the complex amplitude by $i\omega_0$. In the plane, multiplying by $i\omega_0$ stretches the arrow by $\omega_0$ and turns it by a quarter turn. So the velocity arrow is a quarter turn ahead of the position arrow, and the acceleration arrow is half a turn ahead, pointing the other way (@fig:sho-complex-derivs). This is the phase quadrature of @fig:sho-xva, in one picture.

::: figure fig:sho-complex-derivs {fig=m2-01-complex-derivs width=0.75}
The complex amplitudes of the position, the velocity and the acceleration, drawn for $\omega_0 = 1.5$ per unit of time. Each derivative stretches the arrow by $\omega_0$ and turns it by a quarter turn counterclockwise. All three arrows turn together at $\omega_0$, and the shadows on the real axis are $x$, $\dot{x}$ and $\ddot{x}$.
:::

Now put the trial $x = \operatorname{Re}(\tilde{x}e^{i\omega t})$ with an unknown $\omega$ into $\ddot{x} = -\omega_0^2 x$. The two sides are the real parts of $-\omega^2\tilde{x}e^{i\omega t}$ and of $-\omega_0^2\tilde{x}e^{i\omega t}$. They agree at all times when $\omega^2 = \omega_0^2$, for every $\tilde{x}$. The differential equation has become one line of algebra. With damping (Chapter 2) and a drive (Chapter 3), the same step gives the answer in a few lines, where the real form takes a page.

One rule needs care. The real part of a sum is the sum of the real parts, and the real part of a product with a real number is the product. But the real part of a product of two complex numbers is not the product of the real parts. The energy contains $x^2$, and $x^2$ is not $\operatorname{Re}\left((\tilde{x}e^{i\omega_0 t})^2\right)$. For products, first take the real parts, then multiply. For the mean of a square, @der:sho-means gives a short rule: $\langle x^2 \rangle = \tfrac12 A^2 = \tfrac12|\tilde{x}|^2$.

## Adding oscillations of the same frequency

Two oscillations with the same angular frequency add to one oscillation with that frequency. The complex amplitudes show it at once:
$$ x_1 + x_2 = \operatorname{Re}\left(\tilde{x}_1 e^{i\omega t}\right) + \operatorname{Re}\left(\tilde{x}_2 e^{i\omega t}\right) = \operatorname{Re}\left((\tilde{x}_1 + \tilde{x}_2)\,e^{i\omega t}\right) . $$ {#eq:sho-sum}
The complex amplitude of the sum is the sum of the complex amplitudes, an addition of arrows, as for vectors. The two arrows turn together, so the sum arrow keeps its size and turns with them.

::: example ex:sho-sum (One cosine from two)
<!-- phb:allow U003 the numbers of the example are in centimetres, as its first sentence says -->
Write $x(t) = 3\cos\omega t + 4\sin\omega t$, in centimetres, as one cosine $A\cos(\omega t - \varphi)$.

<!-- phb:allow U003 the numbers of the example are in centimetres, as its first sentence says -->
*Solution.* The first term has $\tilde{x}_1 = 3$. The second is $4\cos(\omega t - \pi/2)$, so $\tilde{x}_2 = 4e^{-i\pi/2} = -4i$. By @eq:sho-sum, $\tilde{x} = 3 - 4i$. Its size is $A = \sqrt{3^2 + 4^2} = 5$, and its angle is $-\varphi$ with $\cos\varphi = 3/5$ and $\sin\varphi = 4/5$, so $\varphi = \qty{0.927}{rad}$, or $53.1^\circ$. So $x(t) = (\qty{5}{cm})\cos(\omega t - 0.927)$. @fig:sho-complex-sum draws the arrows.

<!-- phb:allow U003 the numbers of the example are in centimetres, as its first sentence says -->
*Check.* At $t = 0$ the sum is $3$, and $5\cos(0.927) = 5 \times 0.600 = 3.00$. The same numbers come from @eq:sho-cs with $C = 3$ and $S = 4$.
:::

::: figure fig:sho-complex-sum {fig=m2-01-complex-sum width=1 interactive=sho-complex-sum}
(a) The complex amplitudes $\tilde{x}_1 = 3$ and $\tilde{x}_2 = -4i$, and their sum, drawn tip to tail. (b) The two oscillations and their sum against the phase $\omega t$. The sum crosses zero where neither part does. On the site, the reader sets the size and the angle of each arrow and the phase $\omega t$ with sliders; the arrows turn together, and the sum arrow and its shadow follow.
:::

Oscillations with different frequencies do not add to one oscillation. Their arrows turn at different rates, so the sum arrow changes its size as the angle between them changes. Chapter 4 hears this as beats.

::: check chk:sho-complex
1. Find the complex amplitude of $x = 2\cos(\omega t + \pi/4)$. What is its phase constant?
2. An oscillator has $\tilde{x} = \qty{0.030}{m}$ and $\omega_0 = \qty{10}{rad/s}$. Find the complex amplitudes of its velocity and of its acceleration.
3. Add $2\cos\omega t$ and $2\cos(\omega t - 2\pi/3)$ by drawing their arrows.
:::
