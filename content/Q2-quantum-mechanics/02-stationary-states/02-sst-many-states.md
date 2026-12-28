---
title: Any state from the states of a box
---

The states of a box have one energy each, and they stand still. A real electron rarely starts in such a state. It may start in a corner of the box, or in a shape left over from another box. This section shows that we need nothing new for it. Every start is a sum of the states that we already have.

## A sum solves the equation too

The Schrödinger equation is linear. Take two solutions, multiply each by a complex number, and add: the result is again a solution (@sec:wfn-two-slits used this for the waves of two slits). Each state $\psi_n$ of the box, with its own clock, is a solution. So the sum
$$ \Psi(x,t) = \sum_{n=1}^{\infty} c_n\,\psi_n(x)\,e^{-iE_nt/\hbar} $$ {#eq:sst-sum}
is a solution for any complex numbers $c_n$. Physicists call it a **superposition of states**. Each term keeps its own energy and its own clock.

One warning belongs here. The sum solves the equation with the time in it, but it does not solve the equation for one energy, @eq:sst-tise. Apply the bracket of @eq:sst-mean-energy to $c_1\psi_1 + c_2\psi_2$, and you get $c_1E_1\psi_1 + c_2E_2\psi_2$. This is not one number times the sum, because $E_1$ and $E_2$ differ. A superposition of two energies has no energy of its own.

How many starting shapes can the sum make? At $t = 0$ all the clocks point the same way, and @eq:sst-sum is a sum of sines:
$$ \Psi(x,0) = \sum_{n=1}^{\infty} c_n\,\sqrt{\frac{2}{a}}\,\sin\frac{n\pi x}{a} . $$ {#eq:sst-start}
This is the Fourier series of a string (@sec:stw-fourier-series). It can make any shape that the string can take. A plucked string sounds with many modes at once, and each mode has its amplitude. In the same way an electron in a box is in many states at once.

## Two states share no area

Now the practical question. The starting shape is given. How do you find the numbers $c_n$?

The tool is one property of the sines. Multiply two different states and add up the product over the box. The result is zero:
$$ \int_0^a \psi_m(x)\,\psi_n(x)\,\mathrm{d}x = \begin{cases} 1 & m = n , \\ 0 & m \ne n . \end{cases} $$ {#eq:sst-orthonormal}
M2 computed this integral for the modes of a string, @eq:stw-orthogonality. The factor $2/a$ of the normalized states turns its $a/2$ into 1. @fig:sst-products shows why the area of $\psi_1\psi_2$ vanishes. In the left half both waves have the same sign, in the right half opposite signs. Each positive piece of area has a negative twin.

::: figure fig:sst-products {fig=q2-02-products width=1}
Products of two box states, with the area under them. (a) $\psi_1\psi_1$ is positive everywhere, and its area is 1. (b) $\psi_1\psi_2$ and (c) $\psi_1\psi_3$ are positive in some places and negative in others. Their areas add up to zero.
:::

States with this property are called orthogonal. The word means "at right angles", and the picture behind it is a good one. An arrow on a plane has a part along $x$ and a part along $y$. To find the part along $x$, you project the arrow on that axis. The states $\psi_n$ are the axes, the starting state is the arrow, and $c_n$ is its part along the axis $n$. The integral does the projection.

::: derivation der:sst-coefficients (How to find one amplitude)
Write the start as $\Psi(x,0) = \sum_n c_n\psi_n(x)$. Multiply both sides by the state $\psi_m$ that you ask about, and integrate over the box:
$$ \int_0^a \psi_m\,\Psi(x,0)\,\mathrm{d}x = \sum_n c_n \int_0^a \psi_m\,\psi_n\,\mathrm{d}x . $$
By @eq:sst-orthonormal each integral on the right is zero, except the one with $n = m$, which is 1. Only $c_m$ is left.
:::

So each amplitude is one integral, the overlap of the start with that state:
$$ c_n = \int_0^a \psi_n^*(x)\,\Psi(x,0)\,\mathrm{d}x . $$ {#eq:sst-overlap}
The star does nothing for the real sines of a box. We write it because some states of other problems are complex.

Do the amplitudes obey a rule together? The start is normalized. Put the sum into $\int|\Psi|^2\,\mathrm{d}x = 1$ and multiply out. All the products of two different states integrate to zero, and what is left is
$$ \sum_{n=1}^{\infty} |c_n|^2 = 1 . $$ {#eq:sst-total}
On the string this was Parseval's identity, @eq:stw-parseval. Here it has a deeper meaning. The numbers $|c_n|^2$ are positive and add up to 1, as probabilities do. @sec:sst-motion says what they are the probabilities of. For the calculation, @eq:sst-total is a free check. If your squares add up to more than 1, there is a mistake.

## A tent in the box

The best way to trust the method is to use it on a shape that looks nothing like a sine.

::: example ex:sst-tent (A tent)
An electron starts with the wave function of a tent: it rises in a straight line from the left wall to the middle, and falls in a straight line to the right wall. Find its amplitudes.

First the height $A$ of the tent. The square of a straight line that rises from 0 to $A$ has the mean $A^2/3$. So the normalization is $A^2a/3 = 1$, and $A = \sqrt{3/a}$.

The tent is the shape of a string plucked in the middle. M2 has its coefficients, @eq:stw-pluck-coefficients. With the pluck at $a/2$ and the height $A$ they are $b_n = (8A/n^2\pi^2)\sin(n\pi/2)$. A state $\psi_n$ is $\sqrt{2/a}$ times a sine, so $c_n = b_n\sqrt{a/2}$:
$$ c_n = \frac{4\sqrt{6}}{\pi^2n^2}\,\sin\frac{n\pi}{2} . $$
All the even $n$ give zero. They must: the tent is the same seen in a mirror at the middle, and the even states change sign in that mirror. For the odd ones the squares are
$$ |c_1|^2 = \frac{96}{\pi^4} = 0.9855 , \qquad |c_3|^2 = \frac{96}{81\pi^4} = 0.0122 , \qquad |c_5|^2 = \frac{96}{625\pi^4} = 0.0016 . $$
These three add up to 0.9993. The rest of the infinite sum shares the last 0.0007.
:::

@fig:sst-tent shows how the sum builds the tent. The lowest state is already near it. The next one sharpens the top. After three terms only the corner is still round.

::: figure fig:sst-tent {fig=q2-02-tent width=1}
The tent (dashed) and the sum of its first terms (thick). (a) One term. (b) Two terms, $n = 1$ and 3. (c) The probabilities $|c_n|^2$ on a scale where each step is a factor of ten.
:::

## A box that jumps

Now a start that nature can make. An electron sits in the lowest state of a box of the width $a$. At $t = 0$ the right wall jumps back, and the box is twice as wide.

What does the electron do at that moment? If the wall jumps fast enough, nothing. "Fast enough" means in a time much shorter than one turn of the clock, $h/E_1$. The Schrödinger equation gives $\Psi$ a finite rate of change, so in no time it cannot change at all. Right after the jump the wave function is still the old half wave in the left half of the box, and zero in the right half.

This shape was a stationary state of the old box. It is not a stationary state of the new one. In the new box it is a superposition.

::: example ex:sst-doubled (The box doubles its width)
The new box has the width $2a$. Its states are $\sqrt{1/a}\,\sin(n\pi x/2a)$, and by @eq:sst-box its energies are $E'_n = n^2E_1/4$. Find the probabilities $|c_n|^2$.

The overlap needs the integral only from 0 to $a$, because the old state is zero beyond:
$$ c_n = \frac{\sqrt{2}}{a}\int_0^a \sin\frac{\pi x}{a}\,\sin\frac{n\pi x}{2a}\,\mathrm{d}x . $$
For $n = 2$ the two sines are the same, and the integral is $a/2$. So $c_2 = 1/\sqrt{2}$, and
$$ |c_2|^2 = \frac{1}{2} = 0.500 . $$
For the other $n$, use $\sin\alpha\sin\beta = \tfrac12[\cos(\alpha - \beta) - \cos(\alpha + \beta)]$. The result is
$$ c_n = \frac{4\sqrt{2}}{\pi(4 - n^2)}\,\sin\frac{n\pi}{2} . $$
The other even $n$ give zero. The odd ones give
$$ |c_1|^2 = \frac{32}{9\pi^2} = 0.360 , \qquad |c_3|^2 = \frac{32}{25\pi^2} = 0.130 , \qquad |c_5|^2 = \frac{32}{441\pi^2} = 0.007 . $$
The first five add up to 0.997, @fig:sst-doubled.
:::

::: figure fig:sst-doubled {fig=q2-02-doubled width=1}
(a) The old state in the new box, with the new lowest state (dashed). (b) The levels of the old box and of the new one. Each old level is a level of the new box too. (c) The probabilities $|c_n|^2$ of the new levels.
:::

@fig:sst-doubled answers the first two questions at the start of the chapter. The levels of the wide box are $n^2E_1/4$. For $n = 2, 4, 6$ this is $E_1$, $4E_1$, $9E_1$: every old level stays, and new ones appear between them. You can see it without a formula. Two half waves of the old length fit side by side into the double box.

Did the electron lose energy when the wall jumped? The lowest level went down to $E_1/4$, so you might expect it. But the mean energy depends on the wave function (@eq:sst-mean-energy), and the wave function did not change. The mean energy is still $E_1$. A ball in a box shows the same. If the wall is gone before the ball arrives, the ball does not touch it, and it keeps its energy. Only a wall that moves back slowly, while the ball bounces on it, takes energy away.

## Is every shape allowed?

Two conditions remain. The start must be normalized, and it must fit the box, with $\Psi = 0$ outside. Then the sum of @eq:sst-start gives it back. The proof for all such shapes belongs to mathematics (math3:N8).

A shape with a jump inside the box also has a series, but it pays a price. Its amplitudes fall only as $1/n$, and the mean energy $\sum_n|c_n|^2E_n$ grows without end. An infinitely steep edge would cost infinite energy. Real states have edges that take some length to fall.

Nothing here is special to a box with hard walls, except the sines. Other wells have other states $\psi_n$. States of different energy are orthogonal there too, and you prove it in @exr:sst-orthogonal. So @eq:sst-overlap works in every well once you know its states.

::: check chk:sst-many-states
1. A state of a box is $\Psi = 0.8\,\psi_1 + c_2\,\psi_2$. What can you say about $c_2$?
2. The start is $\Psi(x,0) = \sqrt{2/a}\,\sin(3\pi x/a)$ in a box of the width $a$. Which $c_n$ are not zero? No integral is needed.
3. In @ex:sst-doubled the box becomes three times as wide instead. Which new level has the energy $E_1$?
:::
