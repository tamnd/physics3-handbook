---
title: Complex numbers
---

Turn a map on the table, and every arrow on it turns with it. With components this is awkward work. To turn the vector $(a_x, a_y)$ by the angle $\varphi$, you need four products and a rule to remember: $(a_x\cos\varphi - a_y\sin\varphi,\ a_x\sin\varphi + a_y\cos\varphi)$. Two turns in a row need the rule twice. Complex numbers make each turn one multiplication. They were invented for the roots of equations, and physicists now use them for every oscillation, every wave and every alternating current. This section gives the rules that the rest of the book uses. The proofs are in math3:S23, Chapters 6 to 9.

## A number whose square is $-1$

No real number has a negative square, so $x^2 = -1$ has no real root. Add a new number $i$ with
$$ i^2 = -1 , $$ {#eq:vec-i}
and keep all the rules of arithmetic. A complex number is $z = x + iy$, with two real numbers: the real part $x = \operatorname{Re} z$ and the imaginary part $y = \operatorname{Im} z$. Complex numbers add part by part, and they multiply by the usual rules, with $i^2 = -1$ wherever it turns up:
$$ (1 + 2i)(3 + i) = 3 + i + 6i + 2i^2 = 1 + 7i . $$
Engineers write $j$ for $i$, because $i$ is their symbol for a current. This book writes $i$.

Draw $z = x + iy$ as the point $(x, y)$ of a plane, or as the arrow from the origin to it. This is the complex plane: the real numbers are on the horizontal axis, and the numbers $iy$ on the vertical axis (@fig:vec-complex-plane). The addition of complex numbers is then the head-to-tail addition of their arrows, the same as for vectors in the plane. The length of the arrow is the modulus $\lvert z \rvert = \sqrt{x^2 + y^2}$, and its angle from the positive real axis is the argument $\arg z$. The complex conjugate $\bar{z} = x - iy$ is the mirror image of $z$ in the real axis. The product $z\bar{z} = x^2 + y^2 = \lvert z \rvert^2$ is real, and it gives the rule for a quotient: multiply the top and the bottom by the conjugate of the bottom.

::: figure fig:vec-complex-plane {fig=f3-01-complex-plane width=0.75}
The complex plane. The number $z = 3 + 2i$ is the point $(3, 2)$, or the arrow to it, with the modulus $\lvert z \rvert = \sqrt{13}$ and the argument $\arg z = 33.7^\circ$. Its conjugate $\bar{z} = 3 - 2i$ is its mirror image in the real axis.
:::

## Multiplication by $i$ is a quarter turn

Multiply $z = x + iy$ by $i$:
$$ iz = ix + i^2 y = -y + ix . $$
The point $(x, y)$ goes to $(-y, x)$. This is the point $(x, y)$ turned by $90^\circ$ counterclockwise about the origin (@fig:vec-times-i). Multiply by $i$ again and you turn by $180^\circ$, to $-z$, which agrees with $i^2 = -1$. So $i$ is not a strange number. It is a quarter turn, and two quarter turns make a half turn, which reverses an arrow. In this picture, the equation $x^2 = -1$ asks for a turn that, done twice, reverses an arrow, and $i$ is that turn.

::: figure fig:vec-times-i {fig=f3-01-times-i width=0.75}
Multiplication by $i$ turns each arrow by $90^\circ$ counterclockwise. The number $z = 2 + i$ goes to $iz = -1 + 2i$, then to $i^2 z = -2 - i$, then to $i^3 z = 1 - 2i$, and back to $z$ after four turns.
:::

## The polar form and Euler's formula

An arrow of length $r$ at the angle $\varphi$ has the parts $x = r\cos\varphi$ and $y = r\sin\varphi$, so
$$ z = r(\cos\varphi + i\sin\varphi) . $$
The bracket is the point at the angle $\varphi$ on the circle of radius 1, the unit circle. Euler found in 1748 that it is an exponential [@euler1748]:
$$ e^{i\varphi} = \cos\varphi + i\sin\varphi . $$ {#eq:vec-euler}
One way to see this compares the series of the three functions term by term. The series and the proof are in math3:N1, Chapter 16, and Chapter 2 of this book gives the series. Another way uses derivatives. The function $f(\varphi) = \cos\varphi + i\sin\varphi$ has $f(0) = 1$, and its derivative is $-\sin\varphi + i\cos\varphi = i f(\varphi)$. The function $e^{i\varphi}$ has the same value at 0 and the same derivative rule, $\mathrm{d}e^{i\varphi}/\mathrm{d}\varphi = ie^{i\varphi}$. A function is fixed by its value at one point and a rule of this kind, as Chapter 12 explains, so the two functions agree.

With @eq:vec-euler, every complex number has the polar form
$$ z = re^{i\varphi} , \qquad r = \lvert z \rvert , \quad \varphi = \arg z . $$ {#eq:vec-polar}
As $\varphi$ grows, $e^{i\varphi}$ goes round the unit circle counterclockwise (@fig:vec-euler-circle). Some values are worth knowing: $e^{i0} = 1$, $e^{i\pi/2} = i$, $e^{i\pi} = -1$ and $e^{2\pi i} = 1$. The argument is fixed only up to a whole number of turns, because $e^{i(\varphi + 2\pi)} = e^{i\varphi}$. The conjugate of $re^{i\varphi}$ is $re^{-i\varphi}$. Add and subtract the two forms of @eq:vec-euler for $\varphi$ and $-\varphi$, and you get the cosine and the sine back:
$$ \cos\varphi = \frac{e^{i\varphi} + e^{-i\varphi}}{2} , \qquad \sin\varphi = \frac{e^{i\varphi} - e^{-i\varphi}}{2i} . $$ {#eq:vec-cos-sin}

::: figure fig:vec-euler-circle {fig=f3-01-euler-circle width=0.75}
Euler's formula on the unit circle. The point $e^{i\varphi}$ is at the angle $\varphi$; its real part is $\cos\varphi$ and its imaginary part is $\sin\varphi$. The points $1$, $i$, $-1$ and $-i$ are at $\varphi = 0$, $\pi/2$, $\pi$ and $3\pi/2$.
:::

## Multiplication is a turn and a stretch

Multiply two numbers in the polar form. The rule of exponents, which holds for complex exponents too, gives
$$ z_1 z_2 = r_1 e^{i\varphi_1}\, r_2 e^{i\varphi_2} = r_1 r_2\, e^{i(\varphi_1 + \varphi_2)} . $$ {#eq:vec-product}
The moduli multiply and the arguments add. So the product $z_1 z_2$ is the arrow $z_1$ stretched by the factor $r_2$ and turned by the angle $\varphi_2$ (@fig:vec-product-turn). Multiplication by $e^{i\alpha}$, with the modulus 1, is a pure turn by $\alpha$. Multiplication by a positive real number is a pure stretch. Check @eq:vec-product on $(1 + 2i)(3 + i) = 1 + 7i$: the moduli are $\sqrt{5}$ and $\sqrt{10}$, and their product $\sqrt{50}$ is the modulus of $1 + 7i$. The arguments are $63.43^\circ$ and $18.43^\circ$, and their sum $81.87^\circ$ is the argument of $1 + 7i$, because $\arctan 7 = 81.87^\circ$.

::: figure fig:vec-product-turn {fig=f3-01-product-turn width=0.8}
The product of $z_1 = 1 + 2i$ and $z_2 = 3 + i$. The arrow $z_1$ turns by $\arg z_2 = 18.43^\circ$ and stretches by $\lvert z_2 \rvert = \sqrt{10}$, to $z_1 z_2 = 1 + 7i$ at $81.87^\circ$.
:::

Two turns in a row are one turn by the sum of the angles: $e^{i\alpha}e^{i\beta} = e^{i(\alpha + \beta)}$. Write out both sides with @eq:vec-euler, and compare the real parts and the imaginary parts. You get the two addition formulas of trigonometry:
$$ \cos(\alpha + \beta) = \cos\alpha\cos\beta - \sin\alpha\sin\beta , \qquad \sin(\alpha + \beta) = \sin\alpha\cos\beta + \cos\alpha\sin\beta . $$ {#eq:vec-addition-formulas}
You need not remember them: one line of complex numbers gives them back.

::: example ex:vec-turn-force (Turning a force with a complex number)
A force in the plane has the components $(3.0,\ 4.0)\ \mathrm{N}$. Find its components after a turn of $30^\circ$ counterclockwise.

*Estimate.* The force has the size \qty{5.0}{N} at $53.1^\circ$. After the turn it is at $83.1^\circ$, nearly along $y$, so its $x$ component is small and positive.

*Multiplication.* Write the force as $F = (3.0 + 4.0i)\ \mathrm{N}$, and multiply by $e^{i\pi/6} = \cos 30^\circ + i\sin 30^\circ = 0.8660 + 0.5000i$:
$$ (3.0 + 4.0i)(0.8660 + 0.5000i) = (2.598 - 2.000) + (1.500 + 3.464)i = 0.598 + 4.964i . $$
The turned force is $(0.60,\ 4.96)\ \mathrm{N}$.

*Check.* The size is $\sqrt{0.598^2 + 4.964^2}\ \mathrm{N} = \qty{5.00}{N}$, the same as before, because $\lvert e^{i\pi/6} \rvert = 1$. The angle is $\arctan(4.964/0.598) = 83.1^\circ$, as the estimate said. The products are the four products of the rule for a turn at the start of this section, in the right places.
:::

::: check chk:vec-complex
1. Compute $(2 - i)(1 + 3i)$ and $(2 - i)/(1 + 3i)$.
2. Write $-1 - i$ in the polar form $re^{i\varphi}$.
3. Which complex number turns every arrow by $120^\circ$ counterclockwise? What is its cube?
:::
