---
title: What the delta is
---

Is the delta a function? So far it has been the limit of narrow pulses, and every rule has come with pulses that obey it. Yet no function does what the delta does. This section shows why, and gives the delta a meaning that needs no limit: a rule that takes a smooth function and returns a number. The same view gives the derivative of the delta, which is the density of a dipole.

## Why no function will do

Suppose $\delta$ were an ordinary function, zero at every $x \neq 0$. Its integral against any $f$ would then be zero, whatever its value at the single point $0$, since one point has no width. The sifting rule asks for $f(0)$, so no function obeys it. The pulses $\delta_\varepsilon$ escape this because each is a function, and only their integrals have a limit. At each $x \neq 0$ the pulses tend to $0$, at $x = 0$ they grow without bound, and $\int\delta_\varepsilon f\,\mathrm{d}x$ tends to $f(0)$.

So the numbers that keep a meaning are the integrals, not the values. The way out, found by Laurent Schwartz, is to make those integrals the definition. The delta is not a curve. It is what it does to the functions it meets.

## Test functions

The functions that the delta meets must be gentle enough for every step to work. A test function is smooth, with derivatives of every order, and zero outside some bounded interval. A standard one is the bump
$$ \varphi(x) = \begin{cases} e^{-1/(1 - x^2)} , & \lvert x\rvert < 1 , \\ 0 , & \lvert x\rvert \ge 1 , \end{cases} $$ {#eq:dlt-bump}
with $\varphi(0) = e^{-1} = 0.367879$. Near $x = \pm 1$ the exponent tends to $-\infty$. The bump and all its derivatives go to zero there, so they join the zero outside without a kink. A shift, a stretch and a product with any smooth function give new test functions.

A distribution is a rule $T$ that gives each test function $\varphi$ a number $\langle T, \varphi\rangle$, linear in $\varphi$. The rule is also continuous: test functions that tend to $\varphi$ with all their derivatives give numbers that tend to $\langle T, \varphi\rangle$. An ordinary function $f$ that can be integrated is the distribution $\langle f, \varphi\rangle = \int f\varphi\,\mathrm{d}x$. The delta is the rule
$$ \langle \delta, \varphi\rangle = \varphi(0) , $$ {#eq:dlt-distribution}
and the sifting rule is now its definition. Two distributions are equal when they give the same number on every test function. That is the meaning of each rule of @sec:dlt-rules. For example, $\langle\delta(ax), \varphi\rangle = \varphi(0)/\lvert a\rvert$, so $\delta(ax) = \delta(x)/\lvert a\rvert$ as distributions.

The narrow pulses tend to the delta in this sense. Take the bump moved to the right, $\varphi(x) = e^{-1/(1 - (x - 1/2)^2)}$ for $\lvert x - 1/2\rvert < 1$, with $\varphi(0) = 0.263597$. Gaussian pulses of the widths $0.3$, $0.1$ and $0.03$ give $\langle\delta_\varepsilon, \varphi\rangle = 0.227558$, $0.256938$ and $0.262988$, closing on $\varphi(0)$ (@fig:dlt-bump).

A smooth function $g$ times a distribution is a distribution, with $\langle gT, \varphi\rangle = \langle T, g\varphi\rangle$. For the delta this gives $g(x)\,\delta(x) = g(0)\,\delta(x)$, and in particular $x\,\delta(x) = 0$. The product of two deltas has no such meaning, and $\delta(x)^2$ is not a distribution.

## The derivative of a distribution

How can a rule on functions have a derivative? For a smooth $f$, integration by parts gives
$$ \int_{-\infty}^{\infty} f'\varphi\,\mathrm{d}x = -\int_{-\infty}^{\infty} f\varphi'\,\mathrm{d}x , $$
with no boundary terms, since $\varphi$ is zero far out. The right side makes sense for any distribution, so it becomes the definition:
$$ \langle T', \varphi\rangle = -\langle T, \varphi'\rangle . $$ {#eq:dlt-distribution-derivative}
Every distribution has derivatives of every order, even the step. For $\Theta$,
$$ \langle\Theta', \varphi\rangle = -\int_0^\infty \varphi'(x)\,\mathrm{d}x = \varphi(0) = \langle\delta, \varphi\rangle , $$
so $\Theta' = \delta$ holds exactly, with no limit of smooth steps. The derivative of the delta is the rule
$$ \langle\delta', \varphi\rangle = -\varphi'(0) . $$ {#eq:dlt-delta-prime}
The slopes of the Gaussian pulses tend to it. For the moved bump $\varphi'(0) = 0.468617$, and the widths $0.3$, $0.1$ and $0.03$ give $\langle\delta_\varepsilon', \varphi\rangle = -0.377255$, $-0.477030$ and $-0.469641$.

::: figure fig:dlt-bump {fig=f4-04-bump width=1}
A test function and the delta as a rule. (a) The bump $\varphi(x) = e^{-1/(1 - (x - 1/2)^2)}$ (ink) and its slope $\varphi'$ (dashed), both zero outside $(-1/2, 3/2)$, with $\varphi(0) = 0.2636$ and $\varphi'(0) = 0.4686$. (b) The numbers $\langle\delta_\varepsilon, \varphi\rangle$ (series 1) and $\langle\delta_\varepsilon', \varphi\rangle$ (series 2) for Gaussian pulses of the width $\varepsilon$. As $\varepsilon$ falls from $1$ to $0.01$, they close on $\varphi(0)$ and $-\varphi'(0)$ (dashed).
:::

## The dipole

What density does a dipole have? Put the charge $q$ at $x = d/2$ and $-q$ at $x = -d/2$ on a line, so that the density is $q\,\delta(x - d/2) - q\,\delta(x + d/2)$. Let $d$ shrink while the dipole moment $p = qd$ stays fixed. On a test function,
$$ q\left[\varphi\!\left(\tfrac{d}{2}\right) - \varphi\!\left(-\tfrac{d}{2}\right)\right] \to p\,\varphi'(0) = \langle -p\,\delta', \varphi\rangle , $$
so the point dipole has the density
$$ \rho(x) = -p\,\delta'(x) . $$ {#eq:dlt-dipole}
Its energy in the potential $V$ is $U = \int\rho V\,\mathrm{d}x = pV'(0) = -pE$, the energy of a dipole in the field $E = -V'$ along the line. The two signs of $\delta'$, a spike up and a spike down, are the two charges seen from far off (@fig:dlt-dipole).

::: example ex:dlt-dipole (A dipole in a field that bends)
Charges of $\pm\qty{1.0}{nC}$ sit \qty{2.0}{mm} apart on the $x$ axis, the positive one at $x = d/2$. The potential along the axis is $V = V_0\sin(x/a)$, with $V_0 = \qty{100}{V}$ and $a = \qty{1.0}{cm}$. Find the energy of the pair, and compare it with the point dipole of @eq:dlt-dipole.

*Estimate.* The field near the origin is $V_0/a = \qty{1.0e4}{V/m}$, and the moment is $p = \qty{2.0e-12}{C.m}$, so the energy is near $pV_0/a = \qty{2e-8}{J}$. The charges are a tenth of $a$ from the origin, where the sine bends only a little.

*Solution.* The exact energy is
$$ U = q\left[V\!\left(\tfrac{d}{2}\right) - V\!\left(-\tfrac{d}{2}\right)\right] = 2qV_0\sin\frac{d}{2a} = 2\times\qty{1.0e-9}{C}\times\qty{100}{V}\times\sin 0.1 = \qty{1.99667e-8}{J} . $$
The point dipole gives $U = pV'(0) = pV_0/a = \qty{2.0e-8}{J}$. The two differ by $1 - \sin(0.1)/0.1 = 0.17\,\%$.

*Check.* The series $\sin u = u - u^3/6$ with $u = d/2a$ gives the relative difference $u^2/6 = d^2/24a^2 = 0.17\,\%$. It comes from the curvature of the field across the pair, and it vanishes as $d \to 0$ with $p$ fixed.
:::

::: figure fig:dlt-dipole {fig=f4-04-dipole width=1 interactive=dipole}
The dipole as the derivative of a delta. (a) Pairs of charges $\pm q$ with the fixed moment $p = qd = 1$ and the separations $d = 0.4$, $0.2$ and $0.1$. Each charge is a Gaussian pulse of the width $0.05$, and the ink curve is $-p\,\delta_\varepsilon'$. (b) The energy of the pair of @ex:dlt-dipole in the field of a sine, as a fraction of $pV_0/a$, against $d/a$ (series 1). The point dipole is at $1$ (dashed), and the pair of the example at $d/a = 0.2$ (dot). In the moving figure, the slider sets $d$, and the pair closes on the shape of $-p\,\delta'$.
:::

Math 3.0 builds the rest of the theory, with the proofs, in math3:N7 and math3:N8. A physicist needs three rules from this section. A distribution acts on test functions, and two distributions are equal when they act alike. A derivative moves onto the test function with a minus sign.

::: check chk:dlt-distributions
1. Why can no function that is zero away from $0$ obey the sifting rule?
2. What number does $\delta'$ give on the test function $\varphi(x) = x\,e^{-1/(1 - x^2)}$, which is $x$ times the bump?
3. Why is $x\,\delta'(x) = -\delta(x)$? Test it on any $\varphi$.
:::
