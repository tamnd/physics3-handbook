---
title: A barrier of any shape
---

No barrier in nature is a box with a flat top. The hill around a nucleus has one steep side and one long slope. The space between two metals has rounded corners. Only a few such shapes have an exact solution. But a thick barrier does not need one. Its exponent does nearly all the work, and you can get the exponent for any shape.

## Cut the hill into slices

@fig:tnl-slices shows a smooth hill $U(x)$ and a particle with the energy $E$. A ball with this energy would climb to the place $x_1$, where $U = E$, and roll back. This is a turning point. There is a second one at $x_2$, on the far side. Between the two $U$ is larger than $E$, and the wave has no crests there. It is a tail.

::: figure fig:tnl-slices {fig=q2-03-slices width=1}
(a) A smooth hill cut into slices between the turning points $x_1$ and $x_2$. (b) The constant of the tail at each place, for an electron. The area under this curve is half of the exponent $G$.
:::

Now cut the forbidden part into thin slices of the width $\Delta x$. In one slice $U$ is nearly constant. So the tail has its own constant in each slice:
$$ \kappa(x) = \frac{\sqrt{2m[U(x) - E]}}{\hbar} . $$ {#eq:tnl-kappa-x}
On the way through a slice the amplitude falls by the factor $e^{-\kappa(x)\,\Delta x}$. The next slice starts with what the last one left over. So the factors multiply, and their exponents add. With thinner and thinner slices the sum of the exponents becomes an integral. The transmission goes with the square of the amplitude, and this gives a factor of 2:
$$ T \approx e^{-G} , \qquad G = 2\int_{x_1}^{x_2}\kappa(x)\,\mathrm{d}x . $$ {#eq:tnl-gamow}

The exponent $G$ is a pure number. In @fig:tnl-slices it is twice the area under the lower curve. You can find it by counting squares on graph paper.

Take care what it is that multiplies. It is the decay inside each slice. It is not the $T$ of each slice, taken as a barrier of its own. Try it with the barrier of @ex:tnl-barrier, cut into ten equal slices. A single slice between two empty spaces would let 93.7 % of the electrons pass. Ten factors of 0.937 give 0.52, but the true value is 0.0235. A slice of its own has two sharp edges, and its wave is built by these edges. Inside the hill there are no edges. We made them with our cuts.

## What the slices leave out

The rule is an estimate, and you should know its limits.

- *The factor in front.* For a square barrier @eq:tnl-thick has the factor $16(E/U_0)(1 - E/U_0)$, which lies between 0 and 4. It comes from the two sharp edges, and our rule has 1 in its place. A smooth hill has no sharp edges, and 1 is then a good value. Chapter 12 shows why.
- *The growing part.* We have followed only the part of the wave that falls. This is right when $G$ is much larger than 1. For a thin barrier the rule fails, as the short form does.
- *The turning points.* Close to $x_1$ and $x_2$ the constant $\kappa$ goes to zero, and the tail is not yet a tail. But a small $\kappa$ adds little to the integral, so the mistake is small.

## A round hill

A hill of the form of a parabola shows how good the rule is. Let $U = U_0(1 - x^2/b^2)$ between $-b$ and $b$, and zero outside.

::: derivation der:tnl-round (The exponent of a round hill)
Above the energy $E$ the rest of the hill is
$$ U - E = (U_0 - E) - U_0\frac{x^2}{b^2} = (U_0 - E)\left(1 - \frac{x^2}{c^2}\right) , \qquad c = b\sqrt{1 - \frac{E}{U_0}} . $$
So $c$ is half of the width at the height $E$. With $\kappa_\mathrm{m}$ for the largest value of $\kappa$, at the top, @eq:tnl-kappa-x becomes $\kappa(x) = \kappa_\mathrm{m}\sqrt{1 - x^2/c^2}$. This curve is half of an ellipse with the half-axes $\kappa_\mathrm{m}$ and $c$. Its area is $\frac12\pi\kappa_\mathrm{m}c$, and $G$ is twice the area.
:::

The exponent of a round hill is
$$ G = \pi\kappa_\mathrm{m}c . $$ {#eq:tnl-round}
A box with the same height and the same width $2c$ would have $4\kappa_\mathrm{m}c$. Rounding the corners takes a fifth off the exponent.

::: example ex:tnl-round (Through a round hill)
Electrons of $\qty{1.0}{eV}$ meet a round hill with $U_0 = \qty{2.0}{eV}$ and $b = \qty{1.0}{nm}$. Which part of them gets through?

At the height of the energy the hill has the half width $c = \qty{1.0}{nm} \times \sqrt{1/2} = \qty{0.707}{nm}$. The top is $\qty{1.0}{eV}$ above the energy, so $\kappa_\mathrm{m} = \qty{5.123}{nm^{-1}}$. Then $G = \pi \times 5.123 \times 0.707 = 11.4$, and
$$ T \approx e^{-11.4} = 1.1 \times 10^{-5} . $$
A box of the same height and width has the exponent 14.5. It lets about 20 times fewer electrons pass.
:::

A computer can solve the Schrödinger equation for this hill in thousands of small steps. @tbl:tnl-round compares the two.

| $b$ in nm | $G$ | $e^{-G}$ | $T$, computed |
| --- | --- | --- | --- |
| 0.25 | 2.85 | 0.058 | 0.128 |
| 0.50 | 5.69 | 0.0034 | 0.0052 |
| 1.0 | 11.4 | $1.14 \times 10^{-5}$ | $1.08 \times 10^{-5}$ |

: Electrons of $\qty{1.0}{eV}$ at round hills of $\qty{2.0}{eV}$. {#tbl:tnl-round}

The rule misses by a factor of 2 for the thin hill and by 5 % for the thick one. Over the same three rows $T$ itself falls by a factor of 12 000. In the next section it falls by a factor of $10^{25}$. Nobody minds a factor of 2 there.

::: check chk:tnl-any-barrier
1. A box and a round hill have the same height above $E$ and the same width at $E$. For the box $G = 20$. Which of them lets more pass, and by which factor?
2. For electrons a hill has $T = 10^{-4}$. Which $T$ does the rule give for a particle that is four times as heavy and has the same energy?
3. You raise the energy a little. Name the two reasons why $G$ gets smaller.
:::
