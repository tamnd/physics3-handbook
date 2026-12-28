---
title: Sums and tilted axes
---

Open a book of chemistry, and you find three dumbbells along $x$, $y$ and $z$. They are called p orbitals. In @tbl:agm-harmonics only one dumbbell stands under $l = 1$, and beside it two belts. Which book is right? Both are. Each set is made of sums of the other one. This section shows how to go from one to the other, and what you gain from it.

## Three dumbbells

The three functions with $l = 1$ have the same energy in every field that points to a centre. So each sum of them has this energy too. Choose these two sums:
$$ p_x = \frac{Y_1^{-1} - Y_1^{1}}{\sqrt2} = \sqrt{\frac{3}{4\pi}}\;\frac{x}{r} , \qquad p_y = \frac{i\,\bigl(Y_1^{-1} + Y_1^{1}\bigr)}{\sqrt2} = \sqrt{\frac{3}{4\pi}}\;\frac{y}{r} . $$ {#eq:agm-real}
With $p_z = Y_1^0 = \sqrt{3/4\pi}\,z/r$ they make a set of three equals, @fig:agm-real. Each one is real, and the axes have the same rights. The letter p stands for $l = 1$ here, as in @fig:agm-round-well. It is not a momentum.

::: figure fig:agm-real {fig=q2-07-real width=1}
The three real functions with $l = 1$. The length of the line in each direction is $|Y|$, and this gives two balls that touch at the centre. The function is positive in the red ball and negative in the white one.
:::

You know this step from waves on a line. From $e^{ikx}$ and $e^{-ikx}$ you can make a cosine and a sine. The first two run, and the other two stand. Here too $Y_1^1$ runs around the axis, and $p_x$ stands. The price is that $L_z$ is not sharp in $p_x$. A measurement gives $+\hbar$ in one half of the cases and $-\hbar$ in the other half, and never zero. But $L_x$ is sharp, and it is zero.

So which set should you take? Take the one that fits the question. In a magnetic field along $z$ the states with a sharp $L_z$ keep their energies apart. In a crystal the neighbours sit along $x$, $y$ and $z$. There the dumbbells are the states with a sharp energy.

A dumbbell can point in any direction. Let $\mathbf{n}$ be an arrow of length 1 with the components $n_x$, $n_y$ and $n_z$. Then
$$ p_{\mathbf{n}} = n_x\,p_x + n_y\,p_y + n_z\,p_z = \sqrt{\frac{3}{4\pi}}\;\frac{\mathbf{n}\cdot\mathbf{r}}{r} $$ {#eq:agm-any-axis}
is a dumbbell along $\mathbf{n}$. For it the component of the angular momentum along $\mathbf{n}$ is zero. No new function was needed. If you turn a state with $l = 1$, you get a sum of the three states with $l = 1$.

## A full column is round

Find the particle in one of the three states, each with the same chance. In which direction do you find it most often? Add up the squares of the three dumbbells:
$$ p_x^2 + p_y^2 + p_z^2 = \frac{3}{4\pi}\;\frac{x^2 + y^2 + z^2}{r^2} = \frac{3}{4\pi} . $$
In no direction at all. The lobes fill each other's gaps exactly. This holds for each column, @fig:agm-full-shell.

::: derivation der:agm-full (The sum over a column)
Turn the axes. Each state of the new axes is a sum of the $2l + 1$ old ones, and the other way round. Both sets are bases of the same space with $2l + 1$ dimensions.

Now fix a direction. The numbers $Y_l^{m_l}$ in this direction, for all $m_l$, are the components of one vector in this space. The sum of the squares is the square of its length. And a length does not depend on the basis (@sec:brk-basis). So the sum has the same value for the new axes.

But by turning the axes you can bring any direction to the place of any other. So the sum is the same in all directions. Its integral over all directions is $2l + 1$, because each square gives 1. The whole ball has the solid angle $4\pi$, so
$$ \sum_{m_l = -l}^{l} \bigl|Y_l^{m_l}(\theta, \phi)\bigr|^2 = \frac{2l + 1}{4\pi} . $$ {#eq:agm-full}
:::

::: figure fig:agm-full-shell {fig=q2-07-full-shell width=1}
The densities of the five states with $l = 2$ against the angle from the axis, one on top of the other. Each of them has hills and valleys. The sum is flat.
:::

Atoms use this rule. If each state of a column holds its electrons, the atom has no lobes and no preferred direction. It is a ball. Neon and argon are such atoms, and they hardly bind to anything. An atom with one state empty has a gap in one direction, and there a neighbour can hold on. Chapter 10 comes back to this.

## A second magnet

An electron that runs around a nucleus is a small magnet, and its strength along $z$ goes with $L_z$ (@eq:stg-orbital-moment). In a field that gets stronger along $z$ the atom feels a force in proportion to $L_z$. So a magnet of this kind sorts atoms by $m_l$. A beam with $l = 1$ splits into three, and in general into $2l + 1$. This number is odd for each whole $l$. Yet the beam of silver atoms split into two (@sec:stg-experiment). By now you see how strange this is. No motion in space can do it. Chapter 9 takes this up.

Take the beam with $m_l = 1$ and send it into a second magnet, tilted by the angle $\beta$. What comes out?

::: derivation der:agm-tilted (Three chances)
Let the second axis be $\mathbf{n} = (\sin\beta,\; 0,\; \cos\beta)$.

*The middle beam.* The state with the value zero along $\mathbf{n}$ is the dumbbell $p_{\mathbf{n}} = \sin\beta\,p_x + \cos\beta\,p_z$. The incoming state is $Y_1^1 = -(p_x + i\,p_y)/\sqrt2$. The bracket of the two is $-\sin\beta/\sqrt2$. So $P_0 = \frac12\sin^2\beta$.

*The outer beams.* The three chances add up to 1, so $P_+ + P_- = 1 - \frac12\sin^2\beta = \frac12(1 + \cos^2\beta)$. The mean of the component along $\mathbf{n}$ is $\langle L_x\rangle\sin\beta + \langle L_z\rangle\cos\beta = \hbar\cos\beta$. So $P_+ - P_- = \cos\beta$. Half of the sum and half of the difference give
$$ P_+ = \tfrac14(1 + \cos\beta)^2 , \qquad P_0 = \tfrac12\sin^2\beta , \qquad P_- = \tfrac14(1 - \cos\beta)^2 . $$ {#eq:agm-tilted}
:::

@fig:agm-beam shows the three chances. At $\beta = 0$ everything stays in the upper beam, as it should. At $90°$ you find $\frac14$, $\frac12$ and $\frac14$. These are the numbers that you found with matrices in @ex:agm-l-one. At $180°$ the magnet stands on its head, and all atoms go into the lower beam.

::: figure fig:agm-beam {fig=q2-07-beam width=1}
(a) A beam with $l = 1$ splits into three. The upper part goes into a second magnet, tilted by $\beta$, and splits again. (b) The chances of @eq:agm-tilted.
:::

::: example ex:agm-two-tilts (A state that nobody expects)
A beam comes from a first magnet with $m_l = 0$ along $z$. A second magnet is tilted by $90°$, along $x$. What comes out?

*The middle beam.* It needs the state $p_x$. The incoming state is $p_z$. These two are orthogonal, so $P_0 = 0$.

*The outer beams.* Nothing prefers $+x$ over $-x$. So each gets one half.

*Read it.* The component along $z$ was zero for sure. Along $x$ it is never zero. If you thought of an arrow with three components that you do not know, you would not expect this. With a tilt of $45°$ the middle beam gets $\cos^2 45° = \frac12$.
:::

::: check chk:agm-sum
1. Which values can a measurement of $L_x$ give in the state $p_y$, and how often?
2. Two of the three p states of an atom are full, and $p_z$ is empty. Which shape has the density?
3. In @eq:agm-tilted put $\beta = 60°$, and check that the three chances add up to 1.
:::
