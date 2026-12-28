---
title: A series that must end
---

One state fell into our hands. Where are the others? We cannot guess them all, so we need a method that finds every solution for every energy. It is a power series. At first it seems to allow all energies. Then we follow it far out, and almost all of them destroy themselves.

## Take the tail out

We know how every state must end: with the tail $e^{-\xi^2/2}$. So write the wave function as this tail times something simpler,
$$ \psi(\xi) = g(\xi)\,e^{-\xi^2/2} , $$ {#eq:qho-factor}
and look for $g$. For the lowest state $g$ is 1.

::: derivation der:qho-factor (The equation for g)
By the product rule the first derivative is $\psi' = (g' - \xi g)\,e^{-\xi^2/2}$. Once more:
$$ \psi'' = \bigl(g'' - 2\xi g' + (\xi^2 - 1)\,g\bigr)\,e^{-\xi^2/2} . $$
By @eq:qho-unitless this must be $(\xi^2 - 2\varepsilon)\,g\,e^{-\xi^2/2}$. The terms with $\xi^2g$ are the same on both sides and cancel. So does the exponential function.
:::

What is left is
$$ g'' - 2\xi\,g' + (2\varepsilon - 1)\,g = 0 . $$ {#eq:qho-g}
The parabola has gone. It has done its work in the tail.

## Step by step

Let $g$ be a power series with coefficients that we do not know yet:
$$ g = a_0 + a_1\xi + a_2\xi^2 + a_3\xi^3 + \dots $$
Put it into @eq:qho-g and collect the terms with $\xi^j$. From $g''$ comes the term that started as $a_{j+2}\xi^{j+2}$ and lost two powers. It brings the factor $(j + 2)(j + 1)$. From $\xi g'$ comes $j\,a_j$, and from $g$ comes $a_j$ itself. A power series is zero for all $\xi$ only if each of its coefficients is zero. So for each $j$
$$ (j + 2)(j + 1)\,a_{j+2} - 2j\,a_j + (2\varepsilon - 1)\,a_j = 0 , $$
or
$$ a_{j+2} = \frac{2j + 1 - 2\varepsilon}{(j + 2)(j + 1)}\;a_j . $$ {#eq:qho-recursion}
This is a machine. Give it one coefficient, and it hands you the next but one. From $a_0$ follow $a_2$, $a_4$ and all even ones. From $a_1$ follow all odd ones. The two chains never meet, @fig:qho-chains.

The well has a mirror in the middle, so each state is even or odd (@der:sst-parity). An even state uses only the first chain, with $a_1 = 0$. An odd state uses only the second one, with $a_0 = 0$.

::: figure fig:qho-chains {fig=q2-04-chains width=0.9}
The two chains of coefficients for the energy $\varepsilon = \frac52$. At $j = 2$ the factor is zero, and the even chain ends. The odd chain goes on for ever.
:::

::: example ex:qho-five-halves (A chain that ends)
Take $\varepsilon = \frac52$ and the even chain with $a_0 = 1$. For $j = 0$ the factor is $(1 - 5)/2 = -2$, so $a_2 = -2$. For $j = 2$ it is $(5 - 5)/12 = 0$, so $a_4 = 0$. Each later coefficient is a number times the one before, so all of them are zero. The series is
$$ g = 1 - 2\xi^2 . $$
Check it in @eq:qho-g. The three terms are $-4$, $+8\xi^2$ and $4 - 8\xi^2$, and their sum is zero. So $\psi = (1 - 2\xi^2)\,e^{-\xi^2/2}$ is an exact solution. It falls to zero on both sides, and it has two nodes, at $\xi = \pm0.707$. It is the third state, with the energy $\frac52\hbar\omega$.
:::

## When the chain does not end

For most energies the numerator $2j + 1 - 2\varepsilon$ is never zero, and the chain goes on for ever. Is that bad? An endless series can be a decent function. We must see how it behaves far out, and there the high powers rule. For large $j$ the factor in @eq:qho-recursion is close to $2j/j^2 = 2/j$.

There is a well-known series with the same habit:
$$ e^{\xi^2} = 1 + \xi^2 + \frac{\xi^4}{2!} + \frac{\xi^6}{3!} + \dots $$
From the power $\xi^j$ to the next one its coefficients also shrink by nearly $2/j$. So an endless $g$ grows like $e^{\xi^2}$. The tail $e^{-\xi^2/2}$ is too weak to hold it down, and
$$ \psi \sim e^{\xi^2}\,e^{-\xi^2/2} = e^{+\xi^2/2} . $$
This is the forbidden solution of the last section. It is back.

@fig:qho-runaway shows how it happens. All curves start alike. If the energy is wrong by 0.05, the curve leaves the right one near $\xi = 1.5$. If it is wrong by only 0.001, it holds on until 3.4 and then runs away as well. You can make the error a million times smaller still. The curve lasts until 6.4, and then it runs away. No energy is close enough. It has to be exact.

::: figure fig:qho-runaway {fig=q2-04-runaway width=1 interactive=qho-shoot}
Solutions of @eq:qho-unitless that start with the height 1 and the slope 0. The numbers are the values of $\varepsilon$. For $\varepsilon = 0.5$ (solid) the curve ends in a tail. With a little less energy it runs up, with a little more it runs down. In the moving figure, choose any energy and look for the levels. The upright lines mark the turning points of a ball.
:::

It is easy to say this the wrong way round. We do not end the series because we want to. @eq:qho-unitless has a solution for every energy, as a curve on paper. But a curve that grows like $e^{\xi^2/2}$ says that the particle is infinitely far away. No particle on a spring is like that. A state of the world is a solution that comes back to zero on both sides, and only the chains that end give one.

## The levels

The chain ends at the power $n$ if $2n + 1 - 2\varepsilon = 0$. So $\varepsilon = n + \frac12$, and
$$ E_n = \bigl(n + \tfrac12\bigr)\,\hbar\omega , \qquad n = 0, 1, 2, \dots $$ {#eq:qho-levels}
These are all levels of a particle on a spring. They begin at $\frac12\hbar\omega$ and go up in equal steps of $\hbar\omega$. The number $n$ is the highest power in $g$. It is also the number of nodes. In Chapter 2 we counted states from 1. For the oscillator everybody counts from 0, so $n$ tells you how many steps the particle has taken.

For carbon monoxide the levels are 0.135, 0.404 and $\qty{0.673}{eV}$, and the step is $\qty{0.269}{eV}$. The band of @fig:qho-opening shows the step from $n = 0$ to $n = 1$. Its measured size is $\qty{0.266}{eV}$. The next steps, 2117 and $\qty{2090}{cm^{-1}}$, are smaller by a little more than 1 % each.

Why does the gas show the first step and not the others? To take the second step a molecule must already stand on the first. At $\qty{300}{K}$ only 3 molecules in 100 000 have $n = 1$. All the others are in the lowest state and wait there.

## Why the steps are equal

The formula says that the steps are equal. The series does not say why in a way you can see. Here is a way. Count half waves in the three wells of @fig:qho-why-equal.

In a state with $n$ nodes about $n$ half waves fit between the turning points. For the exact count one must know the tails, and we leave them aside. The number of half waves is the width of the space divided by the length of a half wave. A half wave is short when the momentum is large, so the number grows as width times momentum.

- In a box the width is always the same. For twice as many half waves you need twice the momentum, and that is four times the energy. The steps grow.
- On a spring a higher energy gives you more momentum, as $\sqrt E$. It also gives you more room, because the turning points move out, as $\sqrt E$ too. The product grows as $E$ itself. So each new half wave costs the same energy, and the steps are equal.
- In a valley with straight sides, $U \propto |x|$, the room grows still faster, as $E$. Here new half waves get cheaper and cheaper, and the steps shrink.

::: figure fig:qho-why-equal {fig=q2-04-why-equal width=1}
The four lowest levels in three wells, each drawn as wide as the space between its turning points. (a) The space stays the same, and the steps grow as 3, 5, 7. (b) The space grows at the right rate for equal steps. (c) It grows faster, and the steps shrink.
:::

So equal steps are no law of nature for everything small. They belong to the parabola. And the steps of carbon monoxide shrink a little because its well opens a little faster than a parabola.

## Names for the polynomials

The polynomials $g$ are named after Charles Hermite. One writes $H_n(\xi)$ and chooses the start of the chain so that the highest power has the factor $2^n$.

| $n$ | $H_n(\xi)$ | $E_n$ |
| --- | --- | --- |
| 0 | $1$ | $\frac12\hbar\omega$ |
| 1 | $2\xi$ | $\frac32\hbar\omega$ |
| 2 | $4\xi^2 - 2$ | $\frac52\hbar\omega$ |
| 3 | $8\xi^3 - 12\xi$ | $\frac72\hbar\omega$ |
| 4 | $16\xi^4 - 48\xi^2 + 12$ | $\frac92\hbar\omega$ |

: The first Hermite polynomials and their levels. {#tbl:qho-hermite}

In @tbl:qho-hermite you find the $1 - 2\xi^2$ of the example, times $-2$. A factor in front does not matter, because the norm fixes the height in the end. For higher $n$ there is a rule that needs only the two polynomials before (math3:N4):
$$ H_{n+1} = 2\xi\,H_n - 2n\,H_{n-1} . $$ {#eq:qho-hermite}

::: check chk:qho-series
1. A state has $\varepsilon = \frac92$. How many nodes does it have, is it even or odd, and what is the highest power in $g$?
2. For $\varepsilon = 7.3$ a program draws a curve that runs away. Is the curve a solution of @eq:qho-unitless? Is it a state? Which two levels lie next to it?
3. For $\varepsilon = \frac52$ you start with $a_0 = 1$, and by mistake you also put in $a_1 = 0.01$. What does the curve do far out?
:::
