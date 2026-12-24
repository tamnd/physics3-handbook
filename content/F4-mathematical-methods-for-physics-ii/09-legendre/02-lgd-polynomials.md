---
title: The Legendre polynomials
---

Chapter 8 found the first Legendre polynomials by letting an operator act on powers of $x$. That works up to $P_4$, but a field model of degree 13 needs more, and a computer needs a rule it can repeat. This section gets all of them from one point charge. The same charge gives the rule that computers use, the norms that Chapter 8 stated without proof, and the way to expand a pattern on a sphere.

## The polynomials on the sphere

On a sphere the variable is $x = \cos\theta$, so each $P_\ell$ is a pattern over latitude (@fig:lgd-polys). $P_\ell(\cos\theta)$ has $\ell$ zeros between the poles. They cut the sphere into $\ell + 1$ bands round the axis, with the sign changing from each band to the next. $P_1 = \cos\theta$ is positive on the northern half and negative on the southern half. $P_2$ is positive near both poles and negative round the equator, with zeros at $\theta = \qty{54.7}{°}$ and $\qty{125.3}{°}$. Every $P_\ell$ equals $1$ at the north pole and $(-1)^\ell$ at the south pole.

::: figure fig:lgd-polys {fig=f4-09-polys width=1}
The Legendre polynomials as patterns on a sphere. (a) $P_1$ to $P_4$ of $\cos\theta$ against the angle $\theta$ from the north pole, with $P_2$ in accent and the zeros as dots. (b) The bands of $P_3$ on a sphere seen from the side: positive (accent) and negative (grey), split at $\theta = \qty{39.2}{°}$, $\qty{90}{°}$ and $\qty{140.8}{°}$.
:::

## One charge on the axis

Put a point charge $q$ on the axis at $z = d$ and look at its potential inside the sphere $r < d$. That ball holds no charge, and the problem has an axis of symmetry. So @eq:lgd-axial applies with every $B_\ell = 0$:
$$ \frac{q}{4\pi\varepsilon_0\,|\mathbf{r} - d\,\hat{\mathbf{z}}|} = \sum_{\ell=0}^{\infty} A_\ell\,r^\ell\,P_\ell(\cos\theta) . $$
To find the $A_\ell$, look only along the axis above the centre. There $\theta = 0$, every $P_\ell$ equals $1$, and the distance to the charge is $d - r$. The left side is a geometric series:
$$ \frac{q}{4\pi\varepsilon_0\,(d - r)} = \frac{q}{4\pi\varepsilon_0\,d}\sum_{\ell=0}^{\infty}\left(\frac{r}{d}\right)^\ell . $$
So $A_\ell = q/(4\pi\varepsilon_0\,d^{\ell+1})$. The values on the axis have fixed the potential everywhere in the ball. With $t = r/d$ the result reads
$$ \frac{1}{\sqrt{1 - 2xt + t^2}} = \sum_{\ell=0}^{\infty} P_\ell(x)\,t^\ell , \qquad |t| < 1 . $$ {#eq:lgd-generating}
The left side is the generating function of the Legendre polynomials: expand it in powers of $t$, and the coefficient of $t^\ell$ is $P_\ell(x)$. A check to second order: $(1 - u)^{-1/2} = 1 + \tfrac{1}{2}u + \tfrac{3}{8}u^2$ with $u = 2xt - t^2$ gives $1 + xt + \bigl(\tfrac{3}{2}x^2 - \tfrac{1}{2}\bigr)t^2$. The coefficients are $P_0$, $P_1$ and $P_2$.

Legendre met these polynomials in 1785, while expanding the pull of one mass on another in powers of a ratio of distances [@legendre1785]. @fig:lgd-generating shows how fast the series closes in. At $t = 0.5$ the terms up to $\ell = 4$ are within a few percent. At $t = 0.8$ they are far off at the poles, since the terms shrink only as $0.8^\ell$.

::: figure fig:lgd-generating {fig=f4-09-generating width=1}
The series of @eq:lgd-generating on a circle round the centre, against $x = \cos\theta$. The exact value (accent) and the sums up to $\ell = 1$, $2$ and $4$ (dashed, thinner for more terms). (a) At $t = r/d = 0.5$ the sum up to $\ell = 4$ is within \qty{3.1}{\%} everywhere. (b) At $t = 0.8$ it is still \qty{33}{\%} off at both poles.
:::

Nothing here needs the charge to sit on the $z$ axis. For two points $\mathbf{r}$ and $\mathbf{r}'$ with the angle $\gamma$ between them, turn the axis to point at the farther one. With $r_<$ the smaller of the two distances and $r_>$ the larger,
$$ \frac{1}{|\mathbf{r} - \mathbf{r}'|} = \sum_{\ell=0}^{\infty}\frac{r_<^\ell}{r_>^{\ell+1}}\,P_\ell(\cos\gamma) . $$ {#eq:lgd-inverse}
@sec:lgd-multipoles uses this to split the potential of any cloud of charge into parts.

## A rule to repeat

How does a computer find $P_{13}$? Differentiate the generating function $g$ of @eq:lgd-generating with respect to $t$. That gives $(1 - 2xt + t^2)\,\partial g/\partial t = (x - t)\,g$. Put the series into both sides and compare the coefficients of $t^\ell$:
$$ (\ell + 1)\,P_{\ell+1} = (2\ell + 1)\,x\,P_\ell - \ell\,P_{\ell-1} . $$ {#eq:lgd-recurrence}
Start from $P_0 = 1$ and $P_1 = x$. The step $\ell = 1$ gives $2P_2 = 3x^2 - 1$, and the step $\ell = 2$ gives $3P_3 = 5xP_2 - 2x$, so $P_3 = \tfrac{1}{2}(5x^3 - 3x)$. This recurrence uses only values at one $x$, never the coefficients of the powers, which grow large and cancel. The figures of this chapter compute every $P_\ell$ with it.

There is also a closed form, found by Rodrigues in 1816 [@rodrigues1816]:
$$ P_\ell(x) = \frac{1}{2^\ell\,\ell!}\,\frac{\mathrm{d}^\ell}{\mathrm{d}x^\ell}\left(x^2 - 1\right)^\ell . $$ {#eq:lgd-rodrigues}
For $\ell = 2$, the second derivative of $x^4 - 2x^2 + 1$ is $12x^2 - 4$, and dividing by $8$ gives $P_2$. Why does it work? The right side is a polynomial of degree $\ell$. Against any lower power $x^k$, integrate by parts $k + 1$ times. The boundary terms vanish, because $(x^2 - 1)^\ell$ has zeros of order $\ell$ at both ends, and what is left is zero. A polynomial of degree $\ell$ orthogonal to all lower powers is a multiple of $P_\ell$, as Chapter 8 showed. The factor $2^\ell\,\ell!$ makes the value at $x = 1$ equal to $1$.

## Norms from the same charge

Square the generating function and integrate over $-1 < x < 1$. On the right, the overlaps of different $P_\ell$ vanish, and only the squares are left:
$$ \int_{-1}^{1}\frac{\mathrm{d}x}{1 - 2xt + t^2} = \sum_{\ell=0}^{\infty} t^{2\ell}\int_{-1}^{1}P_\ell^2\,\mathrm{d}x . $$
The left side is $\tfrac{1}{t}\ln\tfrac{1+t}{1-t} = \sum 2t^{2\ell}/(2\ell + 1)$. Matching the powers of $t$,
$$ \int_{-1}^{1}P_\ell(x)\,P_m(x)\,\mathrm{d}x = \frac{2}{2\ell + 1}\,\delta_{\ell m} . $$ {#eq:lgd-norm}
These are the norms that Chapter 8 stated.

## A pattern as a sum of bands

A pattern $f(\theta)$ on a sphere with an axis of symmetry is a function of $x$ on $-1 < x < 1$. By Chapter 8 it is a sum of the modes, and @eq:lgd-norm gives each weight:
$$ f(x) = \sum_{\ell=0}^{\infty} c_\ell\,P_\ell(x) , \qquad c_\ell = \frac{2\ell + 1}{2}\int_{-1}^{1} f(x)\,P_\ell(x)\,\mathrm{d}x . $$ {#eq:lgd-coefficients}
The sum closes in on $f$ in the mean square, as the sine series of Chapter 7 did. The mean square of $f$ over the sphere splits into one part for each $\ell$:
$$ \frac{1}{2}\int_{-1}^{1} f^2\,\mathrm{d}x = \sum_{\ell=0}^{\infty}\frac{c_\ell^2}{2\ell + 1} . $$ {#eq:lgd-parseval}

::: example ex:lgd-step (A sphere with two halves)
A pattern is $+1$ on the northern half of a sphere and $-1$ on the southern half: $f = 1$ for $x > 0$ and $f = -1$ for $x < 0$. Find the first weights, and how much of the mean square the sum misses after each one.

*Estimate.* The pattern is odd in $x$, so only odd $\ell$ appear. Its biggest part should be $P_1 = \cos\theta$, with a weight a little above $1$, since $\cos\theta$ is below $1$ over most of the sphere.

*Solution.* For odd $\ell$, @eq:lgd-coefficients gives $c_\ell = (2\ell + 1)\int_0^1 P_\ell\,\mathrm{d}x$. With $\int_0^1 x\,\mathrm{d}x = \tfrac{1}{2}$ and $\int_0^1 \tfrac{1}{2}(5x^3 - 3x)\,\mathrm{d}x = -\tfrac{1}{8}$,
$$ c_1 = \frac{3}{2} , \quad c_3 = -\frac{7}{8} , \quad c_5 = \frac{11}{16} , \quad c_7 = -\frac{75}{128} , \quad c_9 = \frac{133}{256} . $$ {#eq:lgd-step}
The mean square of $f$ is $1$. By @eq:lgd-parseval the term $\ell = 1$ carries $(3/2)^2/3 = 0.75$ of it, so a fraction $0.25$ is missed. After $\ell = 3$, $5$ and $7$ the fractions missed are $0.141$, $0.098$ and $0.075$.

*Check.* At $x = 0$ every odd $P_\ell$ is zero, so every partial sum gives $0$, the middle of the jump. That is what a series of modes does at a jump.
:::

The weights of @eq:lgd-step fall slowly, about as $1/\sqrt{\ell}$, and the fraction missed falls about as $1/\ell$. Next to the equator the sums overshoot, as the sums of a sine series do at a jump (@fig:lgd-step). With many terms the overshoot stays near \qty{18}{\%} of the height, or \qty{9}{\%} of the jump. @sec:lgd-spheres puts this pattern on a ball made of two metal halves.

::: figure fig:lgd-step {fig=f4-09-step width=1}
The two halves of @ex:lgd-step. (a) The pattern (dashed) and its sums up to $\ell = 1$, $3$ and $9$ against $x = \cos\theta$, the last in accent. All of them pass through $0$ at the equator. They overshoot next to it, and they swing slowly toward $\pm 1$ at the poles. (b) The fraction of the mean square that the sum misses after each odd $\ell$, from $0.25$ after $\ell = 1$.
:::

::: check chk:lgd-polynomials
1. Use @eq:lgd-recurrence with $\ell = 3$ to find $P_4$ from $P_3$ and $P_2$.
2. What is the coefficient of $t^3$ in @eq:lgd-generating at $x = 1$? Why?
3. Find $c_0$ and $c_2$ in @eq:lgd-coefficients for the pattern $f = x^2$.
:::
