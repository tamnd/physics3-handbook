---
title: A box with three sides
---

A crystal of a semiconductor can be made so small that it is only a few nanometres long, wide and high. An electron in it has no line to run along, and no layer to spread in. It is locked up on all six sides. This is the simplest case with three dimensions, and it is made of parts that you know. But one thing is new. Different states can have the same energy, and this will be the rule from now on.

## The equation in space

In space the wave function depends on three numbers, $\psi(x, y, z)$. Its square is a probability per volume. The chance to find the particle in a small block with the sides $\mathrm{d}x$, $\mathrm{d}y$ and $\mathrm{d}z$ is
$$ \mathrm{d}P = |\psi(x, y, z)|^2\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z . $$ {#eq:agm-density}
All blocks together must give 1. So $|\psi|^2$ has the unit $1/\mathrm{m}^3$, and not $1/\mathrm{m}$ as on a line.

The momentum has three components, and each one belongs to its own direction:
$$ \hat{p}_x = -i\hbar\,\frac{\partial}{\partial x} , \qquad \hat{p}_y = -i\hbar\,\frac{\partial}{\partial y} , \qquad \hat{p}_z = -i\hbar\,\frac{\partial}{\partial z} . $$ {#eq:agm-momenta}
The round $\partial$ is a partial derivative. For $\partial/\partial x$ you change $x$ and keep $y$ and $z$ fixed (math3:N2). The kinetic energy is $(p_x^2 + p_y^2 + p_z^2)/2m$, so the equation for a state with a sharp energy becomes
$$ -\frac{\hbar^2}{2m}\left(\frac{\partial^2\psi}{\partial x^2} + \frac{\partial^2\psi}{\partial y^2} + \frac{\partial^2\psi}{\partial z^2}\right) + U(x, y, z)\,\psi = E\,\psi . $$ {#eq:agm-tise}

This looks harder than @eq:sst-tise, and in general it is. For a box it falls apart into three easy pieces.

## One wave for each direction

Take a box with the sides $a$, $b$ and $c$. Inside it $U = 0$, and at the walls $\psi = 0$. If the particle were a small ball, its motion along $x$ would not care about its motion along $y$. So try a wave function that is a product, with one factor for each direction.

::: derivation der:agm-product (The box splits)
Put $\psi = X(x)\,Y(y)\,Z(z)$ into @eq:agm-tise. The derivative along $x$ acts only on $X$, and the other two factors stay. Divide the whole equation by $XYZ$:
$$ -\frac{\hbar^2}{2m}\frac{X''}{X} - \frac{\hbar^2}{2m}\frac{Y''}{Y} - \frac{\hbar^2}{2m}\frac{Z''}{Z} = E . $$
The first term depends on $x$ only, the second on $y$ only, and the third on $z$ only. Now walk along $x$ and keep $y$ and $z$ fixed. The second and the third term do not change, and $E$ does not change. So the first term cannot change either. It is a constant, and we call it $E_x$. The same holds for the other two, and $E = E_x + E_y + E_z$.

What is left for $X$ is $-\frac{\hbar^2}{2m}X'' = E_x X$, with $X = 0$ at $x = 0$ and $x = a$. This is the box of @eq:sst-box. Its solutions are $\sin(n_1\pi x/a)$ with $E_x = h^2n_1^2/(8ma^2)$ and $n_1 = 1, 2, 3, \dots$
:::

So a state of the box has three whole numbers as its name:
$$ \psi = \sqrt{\frac{8}{abc}}\,\sin\frac{n_1\pi x}{a}\,\sin\frac{n_2\pi y}{b}\,\sin\frac{n_3\pi z}{c} , \qquad E = \frac{h^2}{8m}\left(\frac{n_1^2}{a^2} + \frac{n_2^2}{b^2} + \frac{n_3^2}{c^2}\right) . $$ {#eq:agm-box}
The factor in front is the product of three factors $\sqrt{2/a}$, $\sqrt{2/b}$ and $\sqrt{2/c}$. None of the three numbers may be zero, because then the wave would vanish everywhere.

Not every wave function in the box is a product. But every one is a sum of such products, as in @eq:sst-sum. So we have not lost any states.

## A cube: states that share a level

Now let the three sides be equal, $a = b = c$. Then only the sum of the three squares counts:
$$ E = \varepsilon_0\,\bigl(n_1^2 + n_2^2 + n_3^2\bigr) , \qquad \varepsilon_0 = \frac{h^2}{8ma^2} . $$ {#eq:agm-cube}

::: example ex:agm-cube-levels (The first five levels of a cube)
An electron sits in a cube with sides of $\qty{1.00}{nm}$. Find the first five levels, and the number of states of each one.

*Unit.* $\varepsilon_0 = h^2/(8ma^2) = \qty{0.376}{eV}$, as for a box on a line.

*Sums.* The smallest sum is $1 + 1 + 1 = 3$. Next comes one 2 and two 1s, $4 + 1 + 1 = 6$. The 2 can stand in three places. Go on like this:

| Sum | Numbers | States | Energy in eV |
| --- | --- | --- | --- |
| 3 | 111 | 1 | 1.13 |
| 6 | 211, 121, 112 | 3 | 2.26 |
| 9 | 221, 212, 122 | 3 | 3.38 |
| 11 | 311, 131, 113 | 3 | 4.14 |
| 12 | 222 | 1 | 4.51 |

*Light.* To lift the electron from the lowest level to the second one, a photon needs $3\varepsilon_0 = \qty{1.13}{eV}$. Its wavelength is $\qty{1.10}{\micro m}$, in the infrared.
:::

The three states 211, 121 and 112 have the same energy, but they are not the same state. @fig:agm-cube-states shows two of them. In one the electron is on the left or on the right, and in the other in front or at the back.

::: figure fig:agm-cube-states {fig=q2-07-cube-states width=1}
An electron in a cube, seen from above. The shading is the density in the middle plane, and the signs are those of the wave function. (a) The state 211. (b) The state 121. (c) Their sum, divided by $\sqrt2$. All three have the same energy.
:::

Picture (c) shows a third one, the sum of the first two. By @eq:agm-tise a sum of two solutions with the same $E$ is a solution with this $E$ again. So there are endlessly many states with this energy. But they are all made of three. To count, we ask how many states we need so that all others are sums of them. This number is called the **degeneracy** of the level. A level is *degenerate* if the number is larger than one. The word sounds like an illness, and it means nothing bad.

This changes how we speak about states. On a line the energy was the name of a state in a well. Now a measurement of the energy can give $\qty{2.26}{eV}$, and you still do not know the state. You need more names, as for the four wells of @fig:cmt-labels.

## Why states share a level

Is it chance that three states have the same energy? Take the state 211 and turn the cube by a quarter turn about the axis $z$. The cube looks as before, so nothing about the energy can have changed. But the state has become 121. If a turn leaves the box as it is, and turns one state into another, the two must have the same energy.

So the sharing comes from the symmetry of the box. Spoil the symmetry, and the levels should split. @fig:agm-cube-levels shows what happens if one side becomes 20 % longer.

::: figure fig:agm-cube-levels {fig=q2-07-cube-levels width=1}
The first levels of an electron in a cube with sides of $\qty{1}{nm}$, and in a box where the side along $z$ is $\qty{1.2}{nm}$ long. The short lines at each level are its states. The numbers are $n_1n_2n_3$.
:::

The longer side makes the waves along $z$ longer, and all energies fall. The state 112 has the most to gain, because more of its energy sits in the motion along $z$. It drops to $\qty{1.80}{eV}$, and the other two stay together at $\qty{2.14}{eV}$. The cube has lost some of its symmetry and not all. You can still exchange $x$ and $y$.

This works in both directions. If you press a crystal from one side and one spectral line becomes two, a symmetry has been broken. If you find levels that share an energy, look for a symmetry behind it. In the next sections the symmetry is the largest one there is, because a molecule in empty space can be turned about any axis.

A small warning belongs here. The numbers 333 and 511 both have the sum 27, and no turn of the cube makes one out of the other. Here whole numbers have met by chance. Such pairs exist, but you cannot count on them.

## Counting many states

How many states has an electron below a certain energy? For the first levels you can make a list. For a grain of metal you need a better way.

Draw each state as a dot. Its three numbers are its place in a space with the axes $n_1$, $n_2$ and $n_3$, @fig:agm-dots. By @eq:agm-cube the energy depends only on the distance of the dot from the corner. All states with an energy below $E$ lie inside a ball with the radius
$$ R = \sqrt{E/\varepsilon_0} . $$

::: figure fig:agm-dots {fig=q2-07-dots width=1}
Counting states. (a) The dots of the layer $n_3 = 1$. Each dot has a square of its own. The arc is the energy $100\,\varepsilon_0$, and the red dots lie below it. (b) The number of states in the whole cube with an energy below $R^2\varepsilon_0$: the stairs are the exact count, and the curve is $\pi R^3/6$.
:::

::: derivation der:agm-count (The number of states below an energy)
Give each dot a small cube with the sides 1. The cubes fill the space without gaps, so the number of dots is about equal to the volume. The three numbers are positive. So we do not need the whole ball but one of its eight parts:
$$ N \approx \frac18 \cdot \frac{4\pi}{3}R^3 = \frac{\pi}{6}\,R^3 . $$ {#eq:agm-count}
With $R^2 = 8ma^2E/h^2$ and the volume $V = a^3$ this is
$$ N \approx \frac{\pi}{6}\,V\left(\frac{8mE}{h^2}\right)^{3/2} . $$ {#eq:agm-count-volume}
:::

For $R = 10$ the formula gives 524, and the exact count is 410. The error sits at the three flat sides, where the ball cuts through many small cubes. With $R = 30$ it is only 8 %, and it falls like $1/R$. In an ordinary piece of matter $R$ is so large that you can forget it.

::: example ex:agm-one-centimetre (An electron in a cube of one centimetre)
How many states below $\qty{1}{eV}$ has an electron in an empty cube with sides of $\qty{1}{cm}$?

*Unit of energy.* The side is $10^7$ times as long as in @ex:agm-cube-levels, so $\varepsilon_0 = \qty{3.76e-15}{eV}$.

*Radius.* $R = \sqrt{1/(3.76 \times 10^{-15})} = 1.63 \times 10^7$.

*Number.* $N = \frac{\pi}{6}R^3 = 2.3 \times 10^{21}$.

*Distance.* If they were spread evenly, two neighbours would be $\qty{4e-22}{eV}$ apart. No instrument can see that. The levels are there, but they look like a continuous band.
:::

Look at @eq:agm-count-volume once more. The side $a$ is gone, and only the volume is left. For large numbers even the shape of the box does not matter. The electron has one more property, its spin, and it doubles the number of states. You will meet it in Chapter 9.

::: check chk:agm-box
1. Which states of a cube have the sum 14? How large is the degeneracy of this level?
2. A box has a square base and a different height. Can the states 123 and 213 have different energies? And 123 and 132?
3. You make all three sides of a cube twice as long. What happens to $\varepsilon_0$, and what to the number of states below $\qty{1}{eV}$?
:::
