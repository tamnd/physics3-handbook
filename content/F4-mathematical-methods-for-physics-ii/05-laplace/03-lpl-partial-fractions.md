---
title: Back to time
---

The algebra of @sec:lpl-derivatives ends with a fraction in $s$, but we want a voltage in time. The answer is rarely a row of the table as it stands, but a ratio of two polynomials, $F(s) = P(s)/Q(s)$, with $Q$ of higher degree than $P$. How do we bring it back? We split it into simple fractions, each of which is a row of the table, and read them back one by one.

## Simple poles

Suppose $Q$ has the distinct roots $p_1$, $p_2$, $\ldots$, $p_n$, the poles of $F$. Then $F$ is a sum of one simple fraction for each pole, and each fraction is an exponential in time:
$$ F(s) = \sum_{k = 1}^{n}\frac{A_k}{s - p_k} , \qquad f(t) = \sum_{k = 1}^{n} A_k\,e^{p_k t} . $$ {#eq:lpl-fractions}
How do we find the coefficient $A_k$? Multiply $F$ by $s - p_k$ and let $s$ go to $p_k$. Every other fraction vanishes there, and $A_k$ is left:
$$ A_k = \lim_{s \to p_k}(s - p_k)\,F(s) = \frac{P(p_k)}{Q'(p_k)} . $$ {#eq:lpl-cover-up}
In practice, cover the factor $s - p_k$ in the denominator with a finger and put $s = p_k$ in what is left. This is the cover-up rule. For example,
$$ \frac{1}{(s + 1)(s + 3)} = \frac{1/2}{s + 1} - \frac{1/2}{s + 3} , $$
since the cover-up at $s = -1$ gives $1/(-1 + 3) = 1/2$, and at $s = -3$ it gives $1/(-3 + 1) = -1/2$. The signal is $\tfrac{1}{2}\bigl(e^{-t} - e^{-3t}\bigr)$. It starts at $0$, as a check, since the two fractions cancel there.

Is the rule new? @eq:lpl-cover-up is the residue of $F$ at $p_k$, by the rule $g/h'$ of Chapter 2 that comes with @eq:ctr-residue. In fact the whole inversion is a sum of residues. The inverse integral runs up a vertical line to the right of every pole:
$$ f(t) = \frac{1}{2\pi i}\int_{c - i\infty}^{c + i\infty} F(s)\,e^{st}\,\mathrm{d}s . $$ {#eq:lpl-inverse}
For $t > 0$ we close the line by a large arc to the left, as in Chapter 2. By the residue theorem, $f(t)$ is the sum of the residues of $F(s)\,e^{st}$ at the poles. That sum is @eq:lpl-fractions. The proof of @eq:lpl-inverse is in math3:N4. Here the cover-up rule does the work.

## Repeated poles

What if a root of $Q$ repeats? A double root at $s = p$ needs two fractions, $A/(s - p)$ and $B/(s - p)^2$. The table gives $t\,e^{pt}$ for the second, by @ex:lpl-t-exp. Take
$$ \frac{1}{s\,(s + 1)^2} = \frac{A}{s} + \frac{B}{s + 1} + \frac{C}{(s + 1)^2} . $$
The cover-up gives $A = 1$ at $s = 0$. Cover the whole square $(s + 1)^2$ and put $s = -1$: this gives $C = 1/(-1) = -1$. The remaining coefficient is a derivative, as in the rule @eq:ctr-residue-order for a pole of order two. Differentiate what is left after covering, $1/s$, and put $s = -1$: this gives $B = -1/s^2 = -1$. So
$$ \frac{1}{s\,(s + 1)^2} = \frac{1}{s} - \frac{1}{s + 1} - \frac{1}{(s + 1)^2} , \qquad f(t) = 1 - e^{-t} - t\,e^{-t} . $$
It starts at $0$ with a zero slope, since its slope is $t\,e^{-t}$.

A pole of order $m$ gives the terms $e^{pt}$, $t\,e^{pt}$, up to $t^{m - 1}e^{pt}/(m - 1)!$, by @eq:lpl-power and @eq:lpl-s-shift. @fig:lpl-repeated draws them for $p = -1$. The power of $t$ delays the peak but cannot stop the decay, since $e^{-t}$ beats every power.

::: figure fig:lpl-repeated {fig=f4-05-repeated width=1}
The modes of a pole at $s = -1$ of order one, two and three: $e^{-t}$ (solid), $t\,e^{-t}$ (dashed) and $t^2 e^{-t}/2$ (dotted). Their peaks are at $t = 0$, $1$ and $2$, with the heights $1$, $1/e = 0.368$ and $2/e^2 = 0.271$. All three die away.
:::

## Complex poles

Since the equations of a circuit have real coefficients, the complex roots of $Q$ come in pairs $p$ and $\bar{p}$, and their coefficients are conjugate too, $A$ and $\bar{A}$. Their two exponentials add to a real ring:
$$ A\,e^{pt} + \bar{A}\,e^{\bar{p}t} = 2|A|\,e^{\sigma t}\cos(\omega t + \arg A) , \qquad p = \sigma + i\omega . $$ {#eq:lpl-pair}
There is a second way, often shorter. Complete the square, $(s - \sigma)^2 + \omega^2$, and read the damped rows of the table. The next example does both.

::: example ex:lpl-rlc-step (The step of the opening circuit)
The circuit of @fig:lpl-opening has $R = \qty{200}{\Omega}$, $L = \qty{100}{mH}$ and $C = \qty{1.0}{\mu F}$, at rest. At $t = 0$ a switch connects $V_0 = \qty{5.0}{V}$. Find the voltage $v_C(t)$ on the capacitor, its peak and the time of the peak.

*Estimate.* As in @sec:lpl-derivatives, $\alpha = \qty{1000}{s^{-1}}$ and $\omega_\mathrm{d} = \qty{3000}{s^{-1}}$. The voltage must end at \qty{5}{V}, so it starts \qty{5}{V} below its end and rings about that end. The first peak comes half a period after the start, at $\pi/\omega_\mathrm{d} \approx \qty{1}{ms}$. By then the ring has fallen by about $e^{-1}$, so the peak is near $5 + 5/e \approx \qty{6.8}{V}$.

*Solution.* With the source on, @eq:lpl-rlc gains $\omega_0^2 V_0$ on the right. The capacitor starts empty and still, so the starting values vanish, and
$$ V(s) = \frac{V_0\,\omega_0^2}{s\,\bigl(s^2 + 2\alpha s + \omega_0^2\bigr)} . $$
The poles are $0$ and $-\alpha \pm i\omega_\mathrm{d} = (-1000 \pm 3000i)\,\unit{s^{-1}}$. The cover-up at $s = 0$ gives $V_0\omega_0^2/\omega_0^2 = V_0$. Subtract $V_0/s$ and put the rest over the common denominator. The numerator becomes $V_0\bigl[\omega_0^2 - (s^2 + 2\alpha s + \omega_0^2)\bigr]$, and one factor $s$ cancels:
$$ V(s) = \frac{V_0}{s} - V_0\,\frac{(s + \alpha) + \alpha}{(s + \alpha)^2 + \omega_\mathrm{d}^2} . $$ {#eq:lpl-rlc-step}
The table gives back
$$ v_C(t) = V_0\Bigl[1 - e^{-\alpha t}\Bigl(\cos\omega_\mathrm{d}t + \frac{\alpha}{\omega_\mathrm{d}}\sin\omega_\mathrm{d}t\Bigr)\Bigr] , \qquad \frac{\alpha}{\omega_\mathrm{d}} = \frac{1}{3} . $$
Its slope is $V_0\,(\omega_0^2/\omega_\mathrm{d})\,e^{-\alpha t}\sin\omega_\mathrm{d}t$, which first vanishes after $t = 0$ at $\omega_\mathrm{d}t = \pi$. So the peak comes at $t = \pi/\omega_\mathrm{d} = \qty{1.0472}{ms}$, and there $v_C = V_0\bigl(1 + e^{-\pi/3}\bigr) = 5 \times 1.35092 = \qty{6.7546}{V}$.

By residues instead, the cover-up at $p = -1000 + 3000i$ gives $A = V_0\omega_0^2/\bigl(p\,(p - \bar{p})\bigr) = (-2.5 + 0.8333i)\,\unit{V}$. Then @eq:lpl-pair gives the ring $\qty{5.2705}{V}\,e^{-\alpha t}\cos(\omega_\mathrm{d}t + 2.8198)$, the same function.

*Check.* At $t = 0$, $v_C = V_0(1 - 1) = 0$, and the slope is $0$, as for a capacitor at rest behind a coil. The ring from the residues starts at $5.2705\cos 2.8198 = \qty{-5.0000}{V}$, which cancels the level. The peak, \qty{6.75}{V} at \qty{1.05}{ms}, matches the estimate and @fig:lpl-opening.
:::

@fig:lpl-fractions shows the answer as the sum of its fractions. The pole at $s = 0$ gives the level of \qty{5}{V}. The pair gives a ring that starts at \qty{-5}{V} and dies away. Their sum starts at zero, overshoots and settles.

::: figure fig:lpl-fractions {fig=f4-05-fractions width=1}
The step of @ex:lpl-rlc-step as the sum of its fractions. The pole at $s = 0$ gives the level of \qty{5}{V} (dashed). The pair at $-1000 \pm 3000i$ per second gives the ring $-5e^{-\alpha t}(\cos\omega_\mathrm{d}t + \tfrac{1}{3}\sin\omega_\mathrm{d}t)$ volts (solid), which starts at \qty{-5}{V}. Their sum (accent) starts at zero, peaks at \qty{6.75}{V} and settles at \qty{5}{V}.
:::

## Each pole is a mode

The fractions say something more general. Each simple pole $p = \sigma + i\omega$ gives the term $e^{pt}$ in time, and the place of the pole in the plane is the shape of the term. The real part $\sigma$ is the rate of growth, or of decay if it is negative. The height $\omega$ is the angular frequency. @fig:lpl-modes draws six cases. A pole on the negative real axis is a decay, and a pair to the left of the imaginary axis is a ring that fades. A pair on the axis rings for ever, and a pole on the right grows.

::: figure fig:lpl-modes {fig=f4-05-modes width=1}
Each pole is a mode. (a) Six poles or pairs in the $s$ plane. They are 1 at $-1$, 2 at $0$, 3 at $0.3$, 4 at $-0.3 \pm 2i$, 5 at $\pm 2i$ and 6 at $0.15 \pm 2i$. The real axis is drawn four times longer per unit than the imaginary axis. (b) The mode of each, for $t$ from $0$ to $10$, each scaled to fit its box: $e^{-t}$, $1$, $e^{0.3t}$, $e^{-0.3t}\cos 2t$, $\cos 2t$ and $e^{0.15t}\cos 2t$.
:::

The residues set the size of each mode, and they depend on the input and the starting values. The poles set the shapes, and they depend on the system. At late times the pole farthest to the right wins, since its exponential fades the slowest or grows the fastest. In @ex:lpl-rlc-step that is the pole at $s = 0$, the final level.

::: check chk:lpl-partial-fractions
1. Find the signal whose transform is $1/\bigl((s + 2)(s + 5)\bigr)$.
2. Find the signal whose transform is $3/(s + 4)^2$.
3. A response has poles at $-2$, $-1 \pm 5i$ and $-6$. Which poles decide its late motion, and what does that motion look like?
:::
