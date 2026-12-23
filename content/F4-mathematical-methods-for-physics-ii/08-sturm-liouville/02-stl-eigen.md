---
title: Real and orthogonal modes
---

The sine series of Chapter 7 rested on one fact: two different sines have a zero overlap on the rod. The modes of the chain are not sines, and each mode of the string of two densities is pieced together from two different sines. This section shows that the form @eq:stl-form gives them the same property, once the weight is put inside the integral. It gives two more facts for free: the eigenvalues are real, and mode $n$ has $n - 1$ zeros.

## A symmetric operator

Write the left part of @eq:stl-form as an operation on $X$:
$$ \mathcal{L}X = -\bigl(p\,X'\bigr)' + q\,X , \qquad \text{so that} \qquad \mathcal{L}X = \lambda\,w\,X . $$
Take any two smooth functions $u$ and $v$ on the interval. The product rule gives $\bigl[p(u'v - uv')\bigr]' = (pu')'v - (pv')'u$, because the two terms $pu'v'$ cancel. Integrate from $a$ to $b$:
$$ \int_a^b \bigl(v\,\mathcal{L}u - u\,\mathcal{L}v\bigr)\,\mathrm{d}x = -\Bigl[p\,\bigl(u'v - uv'\bigr)\Bigr]_a^b . $$ {#eq:stl-green}
The right side holds only end values. Let $u$ and $v$ both obey the end conditions of the problem. At a held end $u = v = 0$, at a free end $u' = v' = 0$, and at the foot of the chain $p = 0$. In each case the bracket vanishes, so
$$ \int_a^b v\,\mathcal{L}u\,\mathrm{d}x = \int_a^b u\,\mathcal{L}v\,\mathrm{d}x . $$
The operator is called self-adjoint, or symmetric. The name comes from F3, Chapter 11. There a symmetric matrix $\mathsf{A}$ has $\mathbf{v}\cdot\mathsf{A}\mathbf{u} = \mathbf{u}\cdot\mathsf{A}\mathbf{v}$, and the integral plays the part of the dot product. The two results below follow as they did for the matrix.

## Real eigenvalues

Let $X$ be a mode with the eigenvalue $\lambda$, and allow both to be complex. The functions $p$, $q$ and $w$ are real, so the complex conjugate $\bar X$ solves the problem with $\bar\lambda$. Put $u = X$ and $v = \bar X$ into the symmetry:
$$ \int_a^b \bar X\,\lambda w X\,\mathrm{d}x - \int_a^b X\,\bar\lambda w \bar X\,\mathrm{d}x = \bigl(\lambda - \bar\lambda\bigr)\int_a^b w\,|X|^2\,\mathrm{d}x = 0 . $$
The weight is positive, so the integral is positive, and $\lambda = \bar\lambda$. Every eigenvalue is real. For the string and the chain $\lambda$ is $\omega^2$ times a positive number, so $\omega^2$ is real. @sec:stl-rayleigh shows that it is also positive, so every mode swings at a real frequency and neither grows nor dies. For a rod $\lambda$ is a rate, so each mode fades without swinging.

## Orthogonality with the weight

Now take two modes $X_m$ and $X_n$ with different eigenvalues $\lambda_m \ne \lambda_n$. Put $u = X_m$ and $v = X_n$:
$$ \bigl(\lambda_m - \lambda_n\bigr)\int_a^b w\,X_m X_n\,\mathrm{d}x = 0 , \qquad \text{so} \qquad \int_a^b w(x)\,X_m(x)\,X_n(x)\,\mathrm{d}x = 0 . $$ {#eq:stl-orthogonality}
This is **weighted orthogonality**. The overlap of two modes is zero once each point is counted with its weight $w$. For a string the weight is the mass per length, so the heavy parts count more. Without the weight the overlap is in general not zero.

The weight has a physical reading. A string that swings in two modes at once has the kinetic energy $\tfrac{1}{2}\int \mu\,(\dot u_m + \dot u_n)^2\,\mathrm{d}x$. The cross term holds $\int \mu\,X_m X_n\,\mathrm{d}x$, which is zero. So the energy of a sum of modes is the sum of their energies, and the modes do not trade energy.

::: example ex:stl-orthogonal-knot (Two modes of the string of two densities)
Check @eq:stl-orthogonality for the first two modes of the string of @ex:stl-two-densities, and find the overlap without the weight.

*Estimate.* The second mode has a node inside the string and the first has none. Their product changes sign at that node, so the overlap can cancel.

*Solution.* Mode $n$ is $\sin(\theta_n x/a)$ on the light half and $C_n\sin\bigl(2\theta_n(L - x)/a\bigr)$ on the heavy half, with $C_n = \sin\theta_n/\sin 2\theta_n = 1/(2\cos\theta_n)$. With $\cos\theta_1 = 1/\sqrt{3}$ and $\theta_2 = \pi - \theta_1$, this gives $C_1 = \sqrt{3}/2$ and $C_2 = -\sqrt{3}/2$. On the light half,
$$ \mu_1\int_0^a \sin\frac{\theta_1 x}{a}\,\sin\frac{\theta_2 x}{a}\,\mathrm{d}x = \mu_1\,\frac{a}{2}\,\frac{\sin 2\theta_1}{\pi - 2\theta_1} = \qty{1.0}{g/m}\times\qty{0.191478}{m} = \qty{0.19148}{g} , $$
with $\sin 2\theta_1 = 2\sqrt{2}/3$. On the heavy half, with $s = L - x$ and $C_1 C_2 = -3/4$,
$$ \mu_2\,C_1 C_2\int_0^a \sin\frac{2\theta_1 s}{a}\,\sin\frac{2\theta_2 s}{a}\,\mathrm{d}s = \qty{4.0}{g/m}\times\bigl(-\tfrac{3}{4}\bigr)\times\qty{0.063826}{m} = \qty{-0.19148}{g} . $$
The two halves cancel, and the weighted overlap is zero (@fig:stl-weight). Without the weight the same integrals give $\qty{0.191478}{m} - \tfrac{3}{4}\times\qty{0.063826}{m} = \qty{0.14361}{m}$, which is not zero.

*Check.* The heavy half holds four times the mass per length, and that factor is what makes the two parts equal and opposite. A uniform string of either cord would give zero without any weight, as the sines of Chapter 7 did.
:::

::: figure fig:stl-weight {fig=f4-08-weight width=1}
The orthogonality of @ex:stl-orthogonal-knot. (a) The first two modes of the string of two densities, mode 1 in accent and mode 2 dashed; the heavy half is shaded. (b) The product $\mu X_1 X_2$ in grams per metre (accent), whose areas on the two halves are \qty{0.19148}{g} and \qty{-0.19148}{g}, and the product $X_1 X_2$ scaled by \qty{1}{g/m} (dashed), whose total is \qty{0.14361}{g}. Only the weighted product has a zero total.
:::

## The zeros of the modes

The modes of the chain cross zero more often as their frequency rises, as the sines of Chapter 7 did. Mode 2 of the chain \qty{80}{cm} long has one still point, \qty{15.18}{cm} above its lower end. Mode 3 has two, at \qty{6.18}{cm} and \qty{32.55}{cm}, and mode 4 has three (@fig:stl-zeros). The still points crowd toward the lower end. There the tension is small, the waves run at the slow local speed $\sqrt{gx}$, and so they are short.

::: figure fig:stl-zeros {fig=f4-08-zeros width=1}
The first four modes of a hanging chain \qty{80}{cm} long, with the height above the lower end drawn up the page. Mode 1 (accent) has no zero inside the chain, and modes 2, 3 and 4 have one, two and three, at the dots. The still points crowd toward the lower end, where the tension is small. Between two zeros of one mode lies a zero of the next.
:::

The count holds for every Sturm-Liouville problem on a finite interval: the mode with the $n$th eigenvalue has exactly $n - 1$ zeros inside. The chain shows why. Take a value of $\lambda$ that is not yet an eigenvalue. Start at the lower end with $X(0) = 1$ and follow the solution $S(\lambda x)$ up the chain. Its zeros sit at $x = z_k/\lambda$. As $\lambda$ grows they all move down, and a new one enters through the top each time $\lambda L$ passes a zero $z_k$ of $S$ (@fig:stl-sweep). At that moment the solution vanishes at the hook, so it is a mode. So the eigenvalues come in order of the number of zeros, and a larger eigenvalue always means more zeros. Sturm proved the same in general by comparing two equations, one with the larger $\lambda$. A larger $\lambda$ makes the solution bend back toward the axis more strongly, so it reaches each zero sooner.

::: figure fig:stl-sweep {fig=f4-08-sweep width=1}
The solution $S(\lambda x)$ that starts at the lower end of the chain with $X(0) = 1$, for rising $\lambda$. (a) The solution up the chain for $\lambda L = 1.0$, $1.4458$ (accent), $4.0$ and $7.6178$ (dashed). At $1.4458$ and $7.6178$ it ends at zero at the top, so it is a mode. (b) The number of zeros inside the chain against $\lambda L$ from $0$ to $40$, a staircase that steps up at each eigenvalue.
:::

::: check chk:stl-eigen
1. How far below the hook are the two still points of mode 3 on a chain \qty{80}{cm} long?
2. Mode 5 of a Sturm-Liouville problem has how many zeros inside the interval?
3. In @ex:stl-orthogonal-knot, what overlap would you find for modes 1 and 2 if both cords had \qty{1.0}{g/m}?
:::
