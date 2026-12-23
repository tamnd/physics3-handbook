---
title: Integrals along paths
---

F3, Chapter 7 added up the work of a force along a path: small steps, each multiplied by the force along it. An integral of a complex function along a path in the plane is the same kind of sum, with complex steps $\mathrm{d}z$ multiplied by complex values $f(z)$. This section computes such integrals, finds that round a circle about the origin $1/z$ gives $2\pi i$ and every other power gives zero, and derives Cauchy's theorem: round a closed path the integral of an analytic function is zero.

## The integral along a path

A path $C$ from $a$ to $b$ is a moving point $z(t)$, with $t$ from $t_0$ to $t_1$. Cut it into small steps $\Delta z_k = z_{k+1} - z_k$ and add up $f(z_k)\,\Delta z_k$. As the steps shrink, the sum goes to the integral along the path,
$$ \int_C f(z)\,\mathrm{d}z = \int_{t_0}^{t_1} f\bigl(z(t)\bigr)\,z'(t)\,\mathrm{d}t , $$ {#eq:ctr-path-integral}
an ordinary integral over $t$ of a complex function, which you compute as its real part plus $i$ times its imaginary part. With $f = u + iv$ and $\mathrm{d}z = \mathrm{d}x + i\,\mathrm{d}y$, the product splits into two real line integrals of the kind of F3, Chapter 7:
$$ \int_C f\,\mathrm{d}z = \int_C (u\,\mathrm{d}x - v\,\mathrm{d}y) + i\int_C (v\,\mathrm{d}x + u\,\mathrm{d}y) . $$ {#eq:ctr-two-line-integrals}

Take two paths from $0$ to $1 + i$ (@fig:ctr-paths): the straight path $z = (1 + i)t$, and the bent path along the real axis to $1$ and then up to $1 + i$. For $f = z$ the straight path gives $\int_0^1 (1 + i)t\,(1 + i)\,\mathrm{d}t = (1 + i)^2/2 = i$. The bent path gives $\int_0^1 x\,\mathrm{d}x = \tfrac{1}{2}$ on the first leg, where $z = x$, and $\int_0^1 (1 + iy)\,i\,\mathrm{d}y = i - \tfrac{1}{2}$ on the second, where $z = 1 + iy$: the sum is $i$ again. For the conjugate $f = \bar{z}$ the straight path gives $\int_0^1 (1 - i)t\,(1 + i)\,\mathrm{d}t = 1$, and the bent path gives $\tfrac{1}{2} + \int_0^1 (1 - iy)\,i\,\mathrm{d}y = \tfrac{1}{2} + i + \tfrac{1}{2} = 1 + i$. The two paths agree for $z$ and disagree for $\bar{z}$.

::: figure fig:ctr-paths {fig=f4-02-paths width=0.8}
Two paths and four integrals. (a) The straight path from $0$ to $1 + i$ (accent) and the bent path through $1$ (ink). (b) The integral from $0$ to the moving point, for each path in its colour, in the plane of its values: solid for $f = z$ and dashed for $f = \bar{z}$. For $f = z$ both paths end at $i$; the straight path climbs the imaginary axis, and the bent one first runs out to $\tfrac{1}{2}$. For $f = \bar{z}$ the straight path ends at $1$ and the bent path at $1 + i$.
:::

The difference is the one between the two kinds of force field in F3, Chapter 7. The function $z$ has an antiderivative, $F = z^2/2$ with $F' = z$, and by the chain rule $\mathrm{d}F\bigl(z(t)\bigr)/\mathrm{d}t = f\bigl(z(t)\bigr)\,z'(t)$. So whenever $F' = f$ in a region that holds the path,
$$ \int_C f(z)\,\mathrm{d}z = F(b) - F(a) , $$ {#eq:ctr-antiderivative}
whatever the path. This is the rule of a field with a potential. The conjugate is analytic nowhere (@sec:anf-derivative), it has no antiderivative, and its integral depends on the path.

## A circle round the origin

On the circle $z = re^{it}$ the step is $\mathrm{d}z = ire^{it}\,\mathrm{d}t$, and for a whole number $n$
$$ \oint z^n\,\mathrm{d}z = ir^{n + 1}\int_0^{2\pi} e^{i(n + 1)t}\,\mathrm{d}t . $$
The circle on the integral sign marks a closed path, run once counterclockwise. For $n \ne -1$ the integrand turns round the unit circle $n + 1$ times and the integral is zero. For $n = -1$ the integrand is $1$, and
$$ \oint_{|z| = r} \frac{\mathrm{d}z}{z} = 2\pi i $$ {#eq:ctr-one-over-z}
for every radius $r$. The reason is the logarithm of Chapter 1. The function $1/z$ is the derivative of $\ln z$, so the integral along a path is the change of $\ln z = \ln|z| + i\theta$ along it. Round a closed path $\ln|z|$ comes back to its start, but the angle $\theta$ grows by $2\pi$ for each turn round $0$. The logarithm has no single value on a path round $0$ (@sec:anf-maps), so @eq:ctr-antiderivative does not apply. For $n \ne -1$ the antiderivative $z^{n + 1}/(n + 1)$ has one value everywhere, and the closed integral is zero by @eq:ctr-antiderivative.

The integral has a meaning for the flows of @sec:anf-flows. With the complex potential $\Phi$ of a flow, $\Phi' = v_x - iv_y$, and
$$ \Phi'\,\mathrm{d}z = (v_x\,\mathrm{d}x + v_y\,\mathrm{d}y) + i\,(v_x\,\mathrm{d}y - v_y\,\mathrm{d}x) . $$
For a counterclockwise path the real part adds up the velocity along the path and the imaginary part adds up the velocity across it, outward. So $\oint\Phi'\,\mathrm{d}z = \Gamma + iQ$, with the circulation $\Gamma$ and the flux $Q$ out of the path. For the vortex $\Phi = -(i\Gamma/2\pi)\ln z$, @eq:ctr-one-over-z gives $\oint\Phi'\,\mathrm{d}z = -(i\Gamma/2\pi)\,2\pi i = \Gamma$; for the source $(m/2\pi)\ln z$ it gives $im$, the volume $m$ that flows out per unit time and depth.

::: example ex:ctr-square (The integral of 1/z round a square)
Compute $\oint\mathrm{d}z/z$ once counterclockwise round the square with the corners $\pm 1 \pm i$, the first question of @fig:ctr-predict.

*Estimate.* The integral is the change of $\ln|z| + i\theta$ round the path. Back at the start $\ln|z|$ is the same, and $\theta$ has grown by $2\pi$ as on the circle. The length of the path should not matter: expect $2\pi i$.

*Solution.* On the right side $z = 1 + iy$, $y$ from $-1$ to $1$, and $\mathrm{d}z = i\,\mathrm{d}y$:
$$ \int_{-1}^{1}\frac{i\,\mathrm{d}y}{1 + iy} = \int_{-1}^{1}\frac{i(1 - iy)}{1 + y^2}\,\mathrm{d}y = \int_{-1}^{1}\frac{y\,\mathrm{d}y}{1 + y^2} + i\int_{-1}^{1}\frac{\mathrm{d}y}{1 + y^2} = 0 + 2i\arctan 1 = \frac{i\pi}{2} . $$
Multiplying $z$ by $i$ turns the square by $90^\circ$ and moves the right side onto the top side, run from $1 + i$ to $-1 + i$, and it leaves $\mathrm{d}z/z$ as it is. So each of the four sides gives $i\pi/2 = 1.570796i$, and the sum is $2\pi i = 6.283185i$, the value of the circle.

*Check.* The real part of each side is zero because $y/(1 + y^2)$ is odd: $|z| = \sqrt{2}$ at both ends of the side. The imaginary part of a side is the angle that $z$ turns through along it, from $-45^\circ$ to $45^\circ$, a quarter turn. Panel (b) of @fig:ctr-circle-square shows the running angle along the circle and along the square: both reach $2\pi$.
:::

::: figure fig:ctr-circle-square {fig=f4-02-circle-square width=1 interactive=path-pole}
Round the point $0$ and past it. (a) The unit circle, the square with the corners $\pm 1 \pm i$ (accent) and the square with the corners $2 \pm i$, $4 \pm i$ (dashed), each run counterclockwise. (b) The imaginary part of $\int\mathrm{d}z/z$ from the start to the moving point, the angle turned, against the fraction $\ell/L$ of the length of the path run. The circle climbs at a steady rate to $2\pi$; the square round $0$ adds $\pi/2$ on each side, at nearly the same rate, and ends at $2\pi$ too; and the square past $0$ (dashed) swings up and down and ends at $0$. In the moving figure, the sliders set the centre of the square: the integral is $2\pi i$ while $0$ lies inside it and vanishes once $0$ lies outside.
:::

## Cauchy's theorem

The last two results are cases of one rule. Let $f = u + iv$ be analytic at every point on and inside a closed path $C$, with continuous partial derivatives. Green's theorem in the plane (F3, Chapter 8) turns each line integral of @eq:ctr-two-line-integrals into an integral over the region $D$ inside $C$: $\oint(P\,\mathrm{d}x + Q\,\mathrm{d}y) = \iint_D(\partial Q/\partial x - \partial P/\partial y)\,\mathrm{d}A$. For the real part, $P = u$ and $Q = -v$, and the integrand is $-v_x - u_y$. For the imaginary part, $P = v$ and $Q = u$, and the integrand is $u_x - v_y$. Both are zero by the Cauchy-Riemann equations @eq:anf-cr. So
$$ \oint_C f(z)\,\mathrm{d}z = 0 . $$ {#eq:ctr-cauchy-theorem}
This is *Cauchy's theorem*. Math 3.0 gives a proof that needs no condition on the partial derivatives, only that $f$ is analytic on and inside $C$ (math3:N5). For a flow it says that round any loop in a region with no source and no vortex, the circulation and the flux are both zero.

## Deforming a path

Two paths from $a$ to $b$ make a closed path when you run the first forward and the second backward. If $f$ is analytic in the region between them, Cauchy's theorem makes the closed integral zero, so the two paths give the same integral. A path can be pulled and bent in any way, with its ends held, and its integral stays the same as long as it crosses no point where $f$ fails. In the same way a closed path round one such point can shrink to a small circle round it. This is why the square of @ex:ctr-square gives the value of the circle: the region between them holds no point where $1/z$ fails (@fig:ctr-deform).

::: figure fig:ctr-deform {fig=f4-02-deform width=0.8}
Deforming a path. (a) A closed path round $0$ (ink) and a small circle round $0$ (accent). Two cuts (dashed) join them into one closed path that leaves $0$ outside: the outer path counterclockwise, the circle clockwise, and each cut run once in each direction. Its integral is zero, so the outer path and the circle give the same integral. (b) The upper half (accent) and the lower half (ink) of the unit circle, both from $-1$ to $1$. For $1/z$ they give $-i\pi$ and $i\pi$, which differ by $2\pi i$: the point $0$ lies between them.
:::

Panel (b) of @fig:ctr-deform shows what happens when a point where $f$ fails lies between the two paths. Along the upper half of the unit circle from $-1$ to $1$ the angle of $z$ falls from $\pi$ to $0$, and $\int\mathrm{d}z/z = -i\pi$. Along the lower half it rises from $-\pi$ to $0$, and the integral is $i\pi$. The lower path run forward and the upper one run backward make the whole circle counterclockwise, and $i\pi - (-i\pi) = 2\pi i$, as @eq:ctr-one-over-z requires.

::: check chk:ctr-paths
1. Compute $\int z^2\,\mathrm{d}z$ from $0$ to $1 + i$. Does the answer depend on the path?
2. Compute $\oint\mathrm{d}z/(z - 2)$ once round the circle $|z| = 1$ and once round the circle $|z| = 3$.
3. Compute $\oint\mathrm{d}z/z^2$ once round the unit circle.
4. A flow has $\Phi = Uz + (m/2\pi)\ln z$. Find $\oint\Phi'\,\mathrm{d}z$ once round the unit circle, and say what its real and its imaginary parts measure.
:::
