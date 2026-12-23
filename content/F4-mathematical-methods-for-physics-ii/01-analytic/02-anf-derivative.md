---
title: The complex derivative
---

A real function has a derivative at $x_0$ if the quotient $(f(x_0 + h) - f(x_0))/h$ settles to one number as $h$ shrinks, from the left and from the right. A complex step $h$ can come from any direction of the plane, so a complex derivative asks for more. This section finds what it asks for, two equations between the partial derivatives of $u$ and $v$, and what it gives: a map that turns and stretches each small square without bending it.

## The difference quotient

The complex derivative of $f$ at $z_0$ is
$$ f'(z_0) = \lim_{h \to 0} \frac{f(z_0 + h) - f(z_0)}{h} , $$ {#eq:anf-derivative}
where $h$ is complex and the limit must be the same for every way in which $h$ goes to $0$. Try it on two functions at $z_0 = 1 + 0.5i$ with steps of length $0.2$ in three directions (@fig:anf-difference-quotient).

For $f = z^2$ the quotient is $\bigl((z_0 + h)^2 - z_0^2\bigr)/h = 2z_0 + h$. The three steps give $2.2 + i$, $2.141421 + 1.141421i$ and $2 + 1.2i$, all within $0.2$ of $2z_0 = 2 + i$, and as $h$ shrinks they close in on it from every side. So $f'(z_0) = 2z_0$, the rule of real calculus.

For the conjugate $f = \bar{z} = x - iy$ the quotient is $\bar{h}/h$. With $h = |h|e^{i\alpha}$ this is $e^{-2i\alpha}$, which does not depend on the length of $h$ at all. The step along the real axis gives $1$, the step at $45^\circ$ gives $-i$, the step up gives $-1$. However small $h$ gets, the quotient stays on the unit circle and depends on the direction. The conjugate has no complex derivative anywhere, although its two parts $x$ and $-y$ are as smooth as real functions can be.

::: figure fig:anf-difference-quotient {fig=f4-01-difference-quotient width=0.8}
The difference quotient from three directions. (a) Steps $h$ of length $0.2$ from $z_0 = 1 + 0.5i$ at the angles $0$, $45^\circ$ and $90^\circ$. (b) The quotients in the plane of their values. For $\bar{z}$ they are $1$, $-i$ and $-1$, on the unit circle, for every length of $h$. For $z^2$ (accent) they lie on the dashed circle of radius $0.2$ round $2 + i$, which shrinks to that point as $h \to 0$.
:::

## The Cauchy-Riemann equations

Write $f = u + iv$ and let $h$ come along the two axes. A real step $h$ gives the partial derivatives in $x$:
$$ f'(z_0) = \frac{\partial u}{\partial x} + i\,\frac{\partial v}{\partial x} . $$
An imaginary step $h = ik$, with $k$ real, divides by $i$:
$$ f'(z_0) = \frac{1}{i}\Bigl(\frac{\partial u}{\partial y} + i\,\frac{\partial v}{\partial y}\Bigr) = \frac{\partial v}{\partial y} - i\,\frac{\partial u}{\partial y} . $$
If the derivative exists, the two results are equal. Their real parts and their imaginary parts give the *Cauchy-Riemann equations* (math3:N5):
$$ \frac{\partial u}{\partial x} = \frac{\partial v}{\partial y} , \qquad \frac{\partial v}{\partial x} = -\frac{\partial u}{\partial y} . $$ {#eq:anf-cr}
The equations are needed for a derivative. With a condition they are also enough: if $u$ and $v$ have continuous first partial derivatives in a region round $z_0$ and satisfy @eq:anf-cr there, then the limit @eq:anf-derivative exists for every direction of approach, and $f'(z) = u_x + iv_x$ at each point of the region. The proof is in math3:N5.

A function with a complex derivative at every point of an open region is an *analytic function* in that region (math3:N5). Polynomials are analytic in the whole plane, $1/z$ everywhere but $0$, and $\ln z$ and $\sqrt{z}$ everywhere off their cut. The rules of real calculus carry over, with the same proofs: sums, products, quotients and the chain rule, $(z^n)' = nz^{n-1}$, $(e^z)' = e^z$ and $(\ln z)' = 1/z$ off the cut.

::: example ex:anf-cr-test (Three functions under the test)
Test $z^2$, $\bar{z}$ and $|z|^2$ with the Cauchy-Riemann equations. Where is each analytic, and what is the derivative?

*Estimate.* The quotients of @fig:anf-difference-quotient suggest that $z^2$ passes with $f' = 2z$ and $\bar{z}$ fails. The function $|z|^2 = z\bar{z}$ holds a $\bar{z}$, so it should fail too, at least away from $0$.

*Solution.* For $z^2$, from @eq:anf-square-parts, $u = x^2 - y^2$ and $v = 2xy$: $u_x = 2x = v_y$ and $v_x = 2y = -u_y$. Both equations hold everywhere, the partial derivatives are continuous, and $f' = u_x + iv_x = 2x + 2iy = 2z$. For $\bar{z}$, $u = x$ and $v = -y$: $u_x = 1$ but $v_y = -1$, so the first equation fails at every point. For $|z|^2$, $u = x^2 + y^2$ and $v = 0$: the first equation asks $2x = 0$ and the second $0 = -2y$. Both hold at $z = 0$ and nowhere else. The derivative exists at $0$, where it is $0$, but there is no region round $0$ in which it exists, so $|z|^2$ is analytic nowhere.

*Check.* At $0$ the quotient of $|z|^2$ is $|h|^2/h = \bar{h}$, which goes to $0$ from every direction: the derivative there is $0$, as found. At $z_0 = 1$ the quotient is $(|1 + h|^2 - 1)/h = (h + \bar{h} + |h|^2)/h$, which is $2 + h$ for a real step and $|h|^2/h = -ik$ for $h = ik$: the limits $2$ and $0$ differ.
:::

## Turn and stretch

Near a point where $f$ is analytic,
$$ f(z_0 + h) \approx f(z_0) + f'(z_0)\,h , $$ {#eq:anf-linear}
with an error that shrinks faster than $|h|$. Write the derivative in polar form, $f'(z_0) = |f'(z_0)|\,e^{i\beta}$. Multiplying the step $h$ by it stretches $h$ by $|f'(z_0)|$ and turns it by the angle $\beta$, the same stretch and the same turn for every direction of $h$. So a small square at $z_0$ goes to a square, stretched and turned (@fig:anf-turn-stretch), and an angle between two curves through $z_0$ goes to the same angle between their images. A map with this property, at each point where $f' \ne 0$, is a *conformal map* (math3:N5). This answers the second question of @fig:anf-predict: under $z^2$ the small square stays close to a square.

::: figure fig:anf-turn-stretch {fig=f4-01-turn-stretch width=1 interactive=turn-stretch}
A small square under $z^2$ and under $\bar{z}$. (a) The square of side $0.2$ centred on $z_0 = 1 + 0.5i$, with its bottom side $h_1$ and its left side $h_2$. (b) Its image under $z^2$ (shaded) and under the linear map @eq:anf-linear with $f'(z_0) = 2 + i$ (dashed): a square, stretched by $|2 + i| = 2.236$ and turned by $26.57^\circ$. (c) Its image under $\bar{z}$: a square of the same size, mirrored. In the moving figure, the sliders set $z_0$ and the side of the square.
:::

For $z^2$ at $z_0 = 1 + 0.5i$ the derivative is $2z_0 = 2 + i$, with $|2 + i| = \sqrt{5} = 2.236068$ and the angle $\arctan 0.5 = 26.565^\circ$ (@fig:anf-turn-stretch). The image of the square of side $0.2$ is a near-square of side close to $0.447$, turned by that angle; its edges bend a little, which is the error of @eq:anf-linear, and the bend shrinks faster than the square. The conjugate keeps lengths and the sizes of angles too, but it mirrors the square: $h_2$ was a quarter turn counterclockwise from $h_1$, and its image is a quarter turn clockwise from the image of $h_1$. A mirror is not a multiplication by a complex number, and this is the derivative that @fig:anf-difference-quotient could not find.

The same picture explains the parabolas of @fig:anf-square-map. The grid lines cross at right angles, $z^2$ keeps angles wherever $2z \ne 0$, so their images cross at right angles too. At $z = 0$ the derivative is $0$ and the angles double.

::: example ex:anf-exp-turn (The turn of the exponential)
Find the stretch and the turn of $w = e^z$ at $z_0 = 1 + i$. Test the answer with the quotient @eq:anf-derivative for the steps $h = 0.01$ and $h = 0.01i$.

*Estimate.* The derivative of $e^z$ is $e^z$, with the size $e^x$ and the angle $y$. At $z_0$ the stretch should be $e \approx 2.7$ and the turn $1$ radian, close to $57^\circ$.

*Solution.* $f'(z_0) = e^{1 + i} = e(\cos 1 + i \sin 1) = 1.468694 + 2.287355i$. Its size is $e = 2.718282$, and its angle is \qty{1}{rad}, or $57.2958^\circ$. A small square at $1 + i$ comes out $2.718282$ times larger and turned by $57.2958^\circ$. For the quotients, divide by $e^{z_0}$: the quotient over $e^{z_0}$ is $(e^h - 1)/h$. For $h = 0.01$ this is $1.005017$, and for $h = 0.01i$ it is $(\cos 0.01 - 1 + i \sin 0.01)/(0.01i) = 0.999983 + 0.005000i$, of size $0.999996$ and angle $0.2865^\circ$. Both are within $0.006$ of $1$, as the derivative requires.

*Check.* By the series of F3, $(e^h - 1)/h = 1 + h/2 + h^2/6 + \cdots$, so the two quotients differ from $1$ by close to $h/2$: $0.005$ along the real direction and $0.005i$ along the imaginary one. The values above show both.
:::

::: check chk:anf-derivative
1. Which of these are analytic in the whole plane: $z^3$, $\operatorname{Re} z$, $e^{-z}$, $z + \bar{z}$?
2. Compute the derivative of $z^3$ at $z = 1 + i$.
3. Find the stretch and the turn of $w = 1/z$ at $z = 2$.
4. Show that $u = e^x \cos y$ and $v = e^x \sin y$ satisfy the Cauchy-Riemann equations, and name the function $u + iv$.
:::
