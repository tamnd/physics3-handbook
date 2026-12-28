---
title: Position and momentum
---

What is the commutator of position and momentum? A clever idea is not needed. An operator is known by what it does to functions, so we take a function and try. Two lines are enough. They hold the reason for the size of atoms, for the levels in a box, and for the beam that refuses to get thinner.

## Try it on a function

The operator $\hat{x}$ says "multiply by $x$", and $\hat{p}$ says "take the derivative and multiply it by $-i\hbar$" (@eq:wfn-p-operator). Let both products act on a function $\psi(x)$ that nobody has chosen in a special way.

::: derivation der:cmt-xp (The two orders)
First $\hat{p}$ and then $\hat{x}$ gives
$$ \hat{x}\hat{p}\,\psi = x \cdot \Bigl(-i\hbar\,\frac{\mathrm{d}\psi}{\mathrm{d}x}\Bigr) = -i\hbar\,x\psi' . $$
First $\hat{x}$ and then $\hat{p}$ takes the derivative of a product:
$$ \hat{p}\hat{x}\,\psi = -i\hbar\,\frac{\mathrm{d}}{\mathrm{d}x}\bigl(x\psi\bigr) = -i\hbar\,\psi - i\hbar\,x\psi' . $$
Subtract the second line from the first. The parts with $\psi'$ cancel, and $i\hbar\,\psi$ is left.
:::

This holds for every $\psi$, so we can leave it out:
$$ [\hat{x}, \hat{p}] = i\hbar . $$ {#eq:cmt-xp}
On the right stands a plain number, times the operator "do nothing". @fig:cmt-test-function shows the two results for one function. Everywhere on the axis their distance is the value of the function itself. The derivative finds the $x$ in front of $\psi$, and one term more appears. This term is all.

::: figure fig:cmt-test-function {fig=q2-06-test-function width=1}
Two orders for one function. (a) A function $\psi$ without any symmetry. (b) First the derivative, then the factor $x$ (dashed). First the factor $x$, then the derivative (solid). The marks show the distance of the two curves at five places. (c) The distance at every place. It is the curve of (a) again.
:::

While you calculate with operators, always keep a function at the right end. Without it, it is easy to write that the derivative of $x$ is 1, and to lose the other term.

## What the line means

There is a way to see the result without a derivative. Think of an operator $\hat{D}$ that moves a state to the right by a distance $d$. The new function has at $x$ the value that the old one had at $x - d$. Now play with it, @fig:cmt-shift. A particle sits at the place 3, and $d = 2$. Read the place and then move the particle: the reading is 3. Move the particle and then read the place: the reading is 5. The two readings differ by $d$, wherever the particle was.

::: figure fig:cmt-shift {fig=q2-06-shift width=1}
Read and move. (a) First read, then move by $d = 2$. The reading is 3. (b) First move, then read. The reading is 5. The two readings differ by $d$ for every place of the particle.
:::

For an arbitrary function the same calculation is
$$ \hat{x}\hat{D}\,\psi - \hat{D}\hat{x}\,\psi = x\,\psi(x - d) - (x - d)\,\psi(x - d) = d\;\psi(x - d) . $$ {#eq:cmt-shift}
So $[\hat{x}, \hat{D}] = d\,\hat{D}$. What has this to do with the momentum? Make $d$ as small as you like. Then $\psi(x - d)$ is $\psi - d\,\psi'$, and with $\psi' = i\hat{p}\psi/\hbar$ the operator of the move is
$$ \hat{D} \approx 1 - \frac{i\,d}{\hbar}\,\hat{p} . $$ {#eq:cmt-small-move}
The momentum operator is the instruction "move a little", apart from the factor $-id/\hbar$. Put this into $[\hat{x}, \hat{D}] \approx d$. The 1 commutes with everything, and $-\frac{id}{\hbar}\,[\hat{x}, \hat{p}] = d$ is left. This is @eq:cmt-xp again. The place and the momentum do not commute, because a move changes the place. It could not be otherwise.

The size of the step is $\hbar$, and for things of daily life it is tiny. A person of $\qty{60}{kg}$ who walks one metre at $\qty{1}{m/s}$ has $xp = \qty{60}{J.s}$. The two orders differ by $\qty{1.05e-34}{J.s}$. No one will ever notice it. For an electron in an atom $x$ is about $\qty{5e-11}{m}$ and $p$ about $\qty{2e-24}{kg.m/s}$. The product is $\qty{1e-34}{J.s}$, as large as the difference. There the order is everything.

## More from one line

With @eq:cmt-xp and the product rule @eq:cmt-product you never need the test function again.

::: example ex:cmt-x-squared (The square of the position)
Find $[\hat{x}^2, \hat{p}]$. Take $\hat{x}^2$ as the product $\hat{x}\hat{x}$ and let $\hat{p}$ walk through it:
$$ [\hat{x}\hat{x}, \hat{p}] = \hat{x}\,[\hat{x}, \hat{p}] + [\hat{x}, \hat{p}]\,\hat{x} = 2i\hbar\,\hat{x} . $$
The factor $i\hbar$ is a number, so it may stand in front. Now check it with a function. $x^2(-i\hbar\psi')$ less $-i\hbar(x^2\psi)'$ leaves $i\hbar \cdot 2x\,\psi$. It agrees.

Each factor $\hat{x}$ costs one $i\hbar$. So $\hat{x}^n$ gives $i\hbar\,n\,\hat{x}^{n-1}$. This is $i\hbar$ times the derivative of $x^n$.
:::

The example shows a pattern. With the momentum, any function of the place gives its derivative:
$$ [f(\hat{x}), \hat{p}] = i\hbar\,f'(\hat{x}) . $$ {#eq:cmt-function}
You prove it in @exr:cmt-any-function. And the energy $\hat{H} = \hat{p}^2/2m + U(\hat{x})$ gives with the place and with the momentum
$$ [\hat{H}, \hat{x}] = -\frac{i\hbar}{m}\,\hat{p} , \qquad [\hat{H}, \hat{p}] = i\hbar\,U'(\hat{x}) . $$ {#eq:cmt-energy}
For the first one only $\hat{p}^2$ counts, because $U(\hat{x})$ commutes with $\hat{x}$. It gives $[\hat{p}^2, \hat{x}] = -2i\hbar\,\hat{p}$, by the same steps as in the example. For the second one only $U$ counts. Look at the right sides. One has the velocity $p/m$ in it, and the other one the force $-U'$. Newton's mechanics is hidden in these two commutators. Later we find out how it gets out.

The ladder of Chapter 4 fits in here as well. @eq:qho-order says $[\hat{a}, \hat{a}^\dagger] = 1$. This is @eq:cmt-xp in other units, and all levels of the oscillator came from it.

## No finite table can do it

In the last chapter every operator was a table. Then there should be a table for $\hat{x}$ and one for $\hat{p}$. Which tables satisfy @eq:cmt-xp? Try tables with two rows, with a hundred rows, with a million. You will not find any, and one number tells you why. Add up the entries on the diagonal of a table. The sum is called the *trace*.

::: derivation der:cmt-trace (The trace of a commutator is zero)
The first diagonal entry of $\hat{A}\hat{B}$ is the sum of all $A_{1k}B_{k1}$. The trace of the product adds this up for all rows, so it is the sum of all $A_{jk}B_{kj}$, over all $j$ and all $k$.

For $\hat{B}\hat{A}$ it is the sum of all $B_{jk}A_{kj}$. These are the same products with the names $j$ and $k$ exchanged. So both products have the same trace, and the trace of the difference is zero.

The table $i\hbar$ has $i\hbar$ at each place of the diagonal. With $N$ rows its trace is $N i\hbar$, and this is not zero.
:::

So the place and the momentum need tables without an end. For an endless table the sums in the derivation need not be finite, and the argument fails. This is why quantum mechanics of a particle needs functions, while a photon and its films get by with two numbers.

What goes wrong if you cut an endless table? Take the ladder operators in the basis of the levels, and keep only the lowest four. By @eq:qho-roots $\hat{a}$ has the numbers $\sqrt1$, $\sqrt2$ and $\sqrt3$ next to the diagonal. @fig:cmt-cut-ladder shows the commutator. Three entries of the diagonal are 1, as they should be. The last one is $-3$, so that the trace is zero. With a thousand levels, 999 entries are right, and the last one is $-999$. The fault moves far away, but it never goes. A computer that works with a cut table is wrong near the edge. It is right as long as the state does not come there.

::: figure fig:cmt-cut-ladder {fig=q2-06-cut-ladder width=1}
The ladder operators, cut after four levels. (a) The table of $\hat{a}$. Empty fields are zero. (b) The table of $[\hat{a}, \hat{a}^\dagger]$. It should have 1 at each place of the diagonal. The last entry pays for the others.
:::

Max Born found @eq:cmt-xp in the summer of 1925, in the tables of Heisenberg, before anyone had a wave equation. He had calculated the diagonal, and he guessed that all other entries are zero. He was as excited, he said later, as a sailor who after a long voyage sees the longed-for land from afar [@born1955].

::: check chk:cmt-xp
1. Find $[\hat{p}, \hat{x}]$, $[\hat{x}, \hat{x}^3]$ and $[\hat{x}, \hat{p}^2]$ without a test function.
2. A friend writes $\hat{p}\hat{x} = -i\hbar$, "because the derivative of $x$ is 1". What has she forgotten?
3. The ladder operators are cut after six levels. What does the diagonal of $[\hat{a}, \hat{a}^\dagger]$ look like?
:::
