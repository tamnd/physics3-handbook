---
title: Symmetries that are not motions
---

Every symmetry so far moved the points of space or the clock. A puck tied to a pin by a spring has more conserved quantities than those motions explain. Its paths all close after one turn, and each ellipse keeps its tilt for ever. Something must hold the tilt fixed. This section finds the symmetry behind it, which mixes places with velocities.

## The puck on a spring

A puck of mass $m$ slides on an air table, tied to a pin at the origin by a spring of stiffness $k$ that pulls the same in every direction. Its Lagrangian is

$$ \mathcal{L} = \tfrac12 m(\dot x^2 + \dot y^2) - \tfrac12 k(x^2 + y^2) . $$ {#eq:noe-puck}

A step in time keeps the energy, and a turn about the pin keeps $L_z = m(x\dot y - y\dot x)$. But the two directions do not mix at all. Each one is an oscillator with the angular frequency $\omega = \sqrt{k/m}$, so the energies of the two motions are kept one by one:

$$ A_{xx} = \tfrac12 m\dot x^2 + \tfrac12 kx^2 , \qquad A_{yy} = \tfrac12 m\dot y^2 + \tfrac12 ky^2 . $$

There is one more. The quantity

$$ A_{xy} = \tfrac12\bigl(m\dot x\dot y + kxy\bigr) $$ {#eq:noe-axy}

has the rate $\tfrac12(m\ddot x\dot y + m\dot x\ddot y + k\dot xy + kx\dot y)$. With $m\ddot x = -kx$ and $m\ddot y = -ky$ the four terms cancel in pairs. The three numbers $A_{xx}$, $A_{yy}$ and $A_{xy}$ form a table of constants with two rows and two columns, and $A_{xx} + A_{yy}$ is the energy.

## What the constants fix

The path is an ellipse with its centre at the pin, and the constants give its shape. The tilt $\beta$ of the long axis from the $x$ axis follows from

$$ \tan 2\beta = \frac{2A_{xy}}{A_{xx} - A_{yy}} . $$ {#eq:noe-tilt}

The semi-axes $a$ and $b$ make $\tfrac12 ka^2$ and $\tfrac12 kb^2$ the two values at which the table has a zero determinant (@exr:noe-puck-axes). The angular momentum fixes the area: $L_z = m\omega ab$. A tilt that stays the same means a path that closes, and that is what the extra constant holds.

::: example ex:noe-puck (The ellipse of a puck)
*Problem.* A puck of \qty{0.10}{kg} is tied to a pin by a spring of \qty{4.0}{N/m}. It starts at $(\qty{0.20}{m}, 0)$ with the velocity $(\qty{0.30}{m/s}, \qty{0.60}{m/s})$. Find its period, energy and $L_z$, the tilt of its ellipse, and the semi-axes.

*Solution.* Here $\omega = \sqrt{k/m} = \qty{6.32}{rad/s}$, and the period is \qty{0.993}{s}. At the start $A_{xx} = \tfrac12(\qty{0.10}{kg})(\qty{0.30}{m/s})^2 + \tfrac12(\qty{4.0}{N/m})(\qty{0.20}{m})^2 = \qty{0.0845}{J}$. In the same way $A_{yy} = \qty{0.0180}{J}$ and $A_{xy} = \qty{0.0090}{J}$. The energy is \qty{0.1025}{J}, and $L_z = (\qty{0.10}{kg})(\qty{0.20}{m})(\qty{0.60}{m/s}) = \qty{0.0120}{kg.m^2/s}$. @eq:noe-tilt gives $\tan 2\beta = 0.271$, so $\beta = 7.6^\circ$. The values of the table are \qty{0.0857}{J} and \qty{0.0168}{J}, so $a = \qty{0.207}{m}$ and $b = \qty{0.092}{m}$.

*Check.* $m\omega ab = (\qty{0.10}{kg})(\qty{6.32}{rad/s})(\qty{0.207}{m})(\qty{0.092}{m}) = \qty{0.0120}{kg.m^2/s}$, which is $L_z$.
:::

::: figure fig:noe-oscillator {fig=m3-04-oscillator width=1}
Pucks tied to a pin, computed. (a) The puck of @ex:noe-puck for \qty{5}{s}: five turns on one ellipse, tilted by $7.6^\circ$. (b) The same start with a spring twice as stiff along $y$: the path never closes, and in \qty{5}{s} it fills much of a box.
:::

## The symmetry behind the tilt

Which family keeps $A_{xy}$? Try a change that moves each coordinate by the rate of the other one:

$$ \delta x = \varepsilon\dot y , \qquad \delta y = \varepsilon\dot x . $$

The change of @eq:noe-puck is

$$ \delta\mathcal{L} = \varepsilon\bigl(m\dot x\ddot y + m\dot y\ddot x - kx\dot y - ky\dot x\bigr) = \varepsilon\,\frac{\mathrm{d}}{\mathrm{d}t}\bigl(m\dot x\dot y - kxy\bigr) , $$

a total derivative for every path, true or not. Noether's theorem, with $K_x = \dot y$, $K_y = \dot x$ and $F = m\dot x\dot y - kxy$, keeps

$$ Q = m\dot x\,\dot y + m\dot y\,\dot x - (m\dot x\dot y - kxy) = m\dot x\dot y + kxy = 2A_{xy} . $$

This change is not a motion of space. The step of each point depends on its velocity, so two pucks at one place but with different velocities move differently. A symmetry of this kind is called hidden: it does not show in a picture of the potential, but it shows in the closed paths (@fig:noe-oscillator). When the spring is stiffer along one direction, the family is no longer a symmetry, and the path no longer closes.

## A look ahead: the Kepler problem

A planet goes round the Sun on a closed ellipse. A pull of $1/r^2$ is the other central force whose paths all close, besides the spring. Its hidden constant is a vector along the long axis of the ellipse, from the Sun to the nearest point. For a potential energy $U = -\kappa/r$ it reads

$$ \mathbf{A} = \mathbf{p}\times\mathbf{L} - m\kappa\,\frac{\mathbf{r}}{r} , $$ {#eq:noe-runge-lenz}

the Runge-Lenz vector. Its length is $m\kappa$ times the eccentricity. Chapter 12 derives it, finds the family that keeps it, and uses it to get the orbit in two lines.

A small extra force breaks the symmetry, and the axis starts to turn. The axis of Mercury's orbit turns by about 43 seconds of arc a century more than the pulls of the other planets explain. Einstein's theory of gravity, which changes the $1/r^2$ law slightly, gives this turning.

::: check chk:noe-hidden
1. Check that $A_{xx}$ is constant for the puck of @eq:noe-puck.
2. A puck moves on a circle round the pin. What are $A_{xx} - A_{yy}$ and $A_{xy}$? What does @eq:noe-tilt then say about the tilt?
3. Why is $\delta x = \varepsilon\dot y$, $\delta y = \varepsilon\dot x$ not a motion of space?
4. With a spring twice as stiff along $y$, which of $A_{xx}$, $A_{yy}$, $A_{xy}$, $L_z$ stay constant?
:::
