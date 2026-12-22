---
title: The transform
---

Why a new transform, when Chapter 3 already turns a signal into its spectrum? The Fourier integral runs over all of time, past and future, and it fails for a signal that grows or never dies away. A circuit, though, is switched on at one moment and watched from then on. Its voltage may grow, and its start matters as much as its rule of motion. The Laplace transform looks only forward from $t = 0$, and it tames growth with a decaying weight.

## The definition

For a function $f(t)$, the Laplace transform is
$$ F(s) = \mathcal{L}\{f\}(s) = \int_{0^-}^{\infty} f(t)\,e^{-st}\,\mathrm{d}t , $$ {#eq:lpl-definition}
where $s = \sigma + i\omega$ is a complex number. The values of $f$ before $t = 0$ never enter. So the transform treats every signal as switched on at $t = 0$, which is what a circuit with a switch does. The lower limit $0^-$ means the instant before zero, so that a delta at $t = 0$ counts in full. A capital letter marks a transform: $v(t)$ goes to $V(s)$, and $x(t)$ goes to $X(s)$.

For a real $s > 0$ the transform is an area. Multiply the signal by the weight $e^{-st}$, which starts at $1$ and dies away, and take the area under the product. @fig:lpl-weight does this for $f = \sin t$ at $s = 0.5$. The weighted sine has a large first hump and smaller and smaller dips, and the area under it is $0.8$. A larger $s$ kills the signal sooner, so $F(s)$ falls as $s$ grows.

::: figure fig:lpl-weight {fig=f4-05-weight width=1}
The transform as an area. (a) The signal $f = \sin t$ (dashed), the weight $e^{-st}$ for $s = 0.5$ (dotted) and their product (accent). The shaded area under the product is $F(0.5) = 0.8$. (b) The transform $F(s) = 1/(1 + s^2)$ of $\sin t$ for $s$ from $0$ to $4$, with the dot at $s = 0.5$ and the height $0.8$.
:::

Units follow from the integral. The product $st$ is a pure number, so $s$ is measured in $\unit{s^{-1}}$, like a rate. The integral adds a factor of time, so a voltage in volts has a transform in $\unit{V.s}$.

## The first transforms

What is the transform of a constant? For $f = 1$,
$$ \int_0^\infty e^{-st}\,\mathrm{d}t = \frac{1}{s} , \qquad \operatorname{Re}s > 0 . $$
The condition on $s$ makes $e^{-st}$ die away at large $t$. A decay $e^{-at}$ gives one exponential under the integral, and the same step gives
$$ \mathcal{L}\{e^{-at}\} = \int_0^\infty e^{-(s + a)t}\,\mathrm{d}t = \frac{1}{s + a} , \qquad \operatorname{Re}s > -\operatorname{Re}a . $$ {#eq:lpl-exp}
The constant $a$ may be complex. A decay at the rate $a$ becomes a pole at $s = -a$, the one point where $1/(s + a)$ is infinite.

The integral is linear, so the transform of a sum is the sum of the transforms. With $a = -i\omega$, @eq:lpl-exp gives
$$ \mathcal{L}\{e^{i\omega t}\} = \frac{1}{s - i\omega} = \frac{s + i\omega}{s^2 + \omega^2} . $$
Since $\cos\omega t$ is the average of $e^{i\omega t}$ and $e^{-i\omega t}$, its transform is the average of the two fractions. The same holds for $\sin\omega t$, with the difference over $2i$. So
$$ \mathcal{L}\{\cos\omega t\} = \frac{s}{s^2 + \omega^2} , \qquad \mathcal{L}\{\sin\omega t\} = \frac{\omega}{s^2 + \omega^2} . $$ {#eq:lpl-trig}
An oscillation at $\omega$ gives a pair of poles at $s = \pm i\omega$, on the imaginary axis.

Two rules make the rest of the table. The first is a shift in $s$. A factor $e^{-at}$ under the integral joins the weight and turns $s$ into $s + a$:
$$ \mathcal{L}\{e^{-at}f(t)\} = F(s + a) . $$ {#eq:lpl-s-shift}
So a damped cosine $e^{-at}\cos\omega t$ goes to $(s + a)/\bigl((s + a)^2 + \omega^2\bigr)$. Its poles sit at $-a \pm i\omega$, moved to the left by the rate of decay.

The second rule is a product by $t$. Differentiate @eq:lpl-definition with respect to $s$ under the integral. The weight gives a factor $-t$, so
$$ \mathcal{L}\{t\,f(t)\} = -F'(s) . $$ {#eq:lpl-times-t}
From $1/s$ this gives $1/s^2$ for $t$, then $2/s^3$ for $t^2$, and each step brings one more factor. For a whole number $n$,
$$ \mathcal{L}\{t^n\} = \frac{n!}{s^{n + 1}} , \qquad \operatorname{Re}s > 0 . $$ {#eq:lpl-power}
Last comes the delta of Chapter 4. The sifting rule picks the weight at $t = 0$, which is $1$, so $\mathcal{L}\{\delta(t)\} = 1$ for every $s$. A kick at the start contains all rates at once.

::: example ex:lpl-t-exp (The transform of $t\,e^{-at}$)
Find the transform of $f(t) = t\,e^{-at}$ for $a > 0$. Compute it at $a = \qty{2}{s^{-1}}$ and $s = \qty{1}{s^{-1}}$, with $t$ in seconds.

*Estimate.* The product $t\,e^{-(s + a)t}$ is a hump. It peaks at $t = 1/(s + a)$, with the height $1/\bigl(e\,(s + a)\bigr)$, and its width is a few times $1/(s + a)$. So the area should be of the order of $1/(s + a)^2$, near $\qty{0.1}{s^2}$ for $s + a = \qty{3}{s^{-1}}$.

*Solution.* There are three ways, and they agree. The product rule @eq:lpl-times-t applied to @eq:lpl-exp gives $-\frac{\mathrm{d}}{\mathrm{d}s}(s + a)^{-1} = (s + a)^{-2}$. The shift rule @eq:lpl-s-shift applied to $\mathcal{L}\{t\} = 1/s^2$ gives the same. By parts, as in F3, Chapter 3, $\int_0^\infty t\,e^{-(s + a)t}\,\mathrm{d}t = 1/(s + a)^2$ directly. So
$$ \mathcal{L}\{t\,e^{-at}\} = \frac{1}{(s + a)^2} , \qquad \operatorname{Re}s > -a . $$
At $a = \qty{2}{s^{-1}}$ and $s = \qty{1}{s^{-1}}$ this is $1/9 = \qty{0.111111}{s^2}$, as estimated. The transform has a double pole at $s = -a$.

*Check.* At $s = 0$ the weight is $1$, and the transform is the plain area $\int_0^\infty t\,e^{-at}\,\mathrm{d}t = 1/a^2$. For $a = 2$ this is $1/4$, the answer to question 3 of the readiness check. The units also match: $t$ in seconds times $\mathrm{d}t$ in seconds gives $\unit{s^2}$, and so does $1/(s + a)^2$.
:::

## Where it exists

For which $s$ does the integral converge? Take $f = e^{at}$ with $a$ real and $a > 0$, a signal that grows. The weighted signal is $e^{(a - s)t}$. @fig:lpl-converge draws it for $a = 1$. For $s < 1$ it grows without end and the area is infinite. For $s = 1$ it stays at $1$, and the area is still infinite. For $s > 1$ it decays, and the area is $1/(s - 1)$. So the transform of $e^{at}$ exists for $\operatorname{Re}s > a$, a half plane to the right of its pole.

::: figure fig:lpl-converge {fig=f4-05-converge width=1}
Where the transform of $e^{t}$ exists. (a) The weighted signal $e^{(1 - s)t}$ for $s = 0.5$ (dashed), which grows, for $s = 1$ (dotted), which stays at $1$, and for $s = 2$ (accent), which decays. The shaded area under the last is $1/(s - 1) = 1$. (b) The $s$ plane with the pole at $s = 1$ (cross) and the half plane $\operatorname{Re}s > 1$, where the integral converges (shaded).
:::

The same holds for every signal of physics. If $|f(t)| \le M e^{ct}$ for some constants $M$ and $c$, the weight $e^{-st}$ wins for $\operatorname{Re}s > c$, and $F(s)$ exists in that half plane. On its left edge sits the pole of $F$ farthest to the right. The formula, such as $1/(s - a)$, makes sense everywhere but at the poles. It is the analytic continuation of Chapter 1, and the later sections use it on the whole plane. Only a signal that grows faster than every exponential, such as $e^{t^2}$, has no transform at all.

## The table

The rules so far fill the table below, which the rest of the chapter reads in both directions. @fig:lpl-table draws four of its rows as pairs of graphs. A signal that lasts gives a transform that is large at small $s$, and a signal that dies fast gives one that stays small.

| $f(t)$ for $t > 0$ | $F(s)$ | Exists for |
| --- | --- | --- |
| $\delta(t)$ | $1$ | all $s$ |
| $1$ | $1/s$ | $\operatorname{Re}s > 0$ |
| $t^n$ | $n!/s^{n + 1}$ | $\operatorname{Re}s > 0$ |
| $e^{-at}$ | $1/(s + a)$ | $\operatorname{Re}s > -a$ |
| $t\,e^{-at}$ | $1/(s + a)^2$ | $\operatorname{Re}s > -a$ |
| $\cos\omega t$ | $s/(s^2 + \omega^2)$ | $\operatorname{Re}s > 0$ |
| $\sin\omega t$ | $\omega/(s^2 + \omega^2)$ | $\operatorname{Re}s > 0$ |
| $e^{-at}\cos\omega t$ | $(s + a)/\bigl((s + a)^2 + \omega^2\bigr)$ | $\operatorname{Re}s > -a$ |
| $e^{-at}\sin\omega t$ | $\omega/\bigl((s + a)^2 + \omega^2\bigr)$ | $\operatorname{Re}s > -a$ |

::: figure fig:lpl-table {fig=f4-05-table width=1}
Four rows of the table. Each panel has the signal $f(t)$ for $t$ from $0$ to $6$ on the left (ink). Its transform $F(s)$ for $s$ from $0$ to $4$ is on the right (accent). (a) $1$ and $1/s$. (b) $e^{-t}$ and $1/(s + 1)$. (c) $\sin t$ and $1/(s^2 + 1)$. (d) $t$ and $1/s^2$.
:::

Can the table be read backwards? Two continuous signals with the same transform are equal for $t > 0$, a theorem of Lerch. So a transform names its signal, and finding $f$ from $F$ means finding $F$ in the table. There is also an integral for the inverse, along a vertical line in the $s$ plane, which @sec:lpl-partial-fractions meets through residues.

## Laplace and Fourier

How does the new transform relate to the old one? Put $s = i\omega$ in @eq:lpl-definition. For a signal that is zero before $t = 0$, the integral becomes the Fourier transform @eq:ftr-transform:
$$ F(i\omega) = \tilde{f}(\omega) . $$
This works when the imaginary axis lies inside the half plane where $F$ exists. The decay $e^{-\gamma t}$ gives $1/(\gamma + i\omega)$, which is @eq:ftr-decay with $\omega_0 = 0$. For $\sin t$ the poles lie on the axis itself, and the Fourier transform needs the deltas of Chapter 4. With $s = \sigma + i\omega$, the Laplace transform is the Fourier transform of $f(t)\,e^{-\sigma t}$. The real part of $s$ is a damping that we add by hand, and it makes the integral converge.

::: check chk:lpl-transform
1. Find the transform of $f(t) = 3 - 2e^{-4t}$ and say where it exists.
2. For which $s$ does the transform of $e^{5t}\cos t$ exist? Where are its poles?
3. Which signal has the transform $6/s^4$?
:::
