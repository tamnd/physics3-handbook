---
title: Two particles become one
---

A hydrogen atom has an electron and a proton. Both are small, and both can move. So the wave function has six variables: three for the place of the electron and three for the place of the proton. This looks hopeless. But you have met this trouble in mechanics. There the sun and a planet became one body that moves around a fixed centre. The trick works for waves too, and it is exact.

## The place of the atom and the distance inside it

Instead of the two places, use two other quantities. One is the centre of mass, and it tells you where the atom is. The other one is the arrow from the proton to the electron, and it tells you what the atom looks like inside, @fig:hyd-two-particles.

::: figure fig:hyd-two-particles {fig=q2-08-two-particles width=1}
(a) The electron and the proton have two places, measured from any origin O. (b) The same two places, given by the centre of mass C and the arrow $\mathbf{r}$ from the proton to the electron. The proton lies much closer to C than in this drawing.
:::

::: derivation der:hyd-two-to-one (Two kinetic energies in new variables)
It is enough to do it for one direction, because the other two go in the same way. The electron has the mass $m_1$ and the place $x_1$, the proton has $m_2$ and $x_2$. The new variables are
$$ X = \frac{m_1x_1 + m_2x_2}{M} , \qquad x = x_1 - x_2 , \qquad M = m_1 + m_2 . $$

*Small steps.* Move only the electron, by a small step $\mathrm{d}x_1$. Then $x$ grows by the same step, and $X$ grows by the share $m_1/M$ of it. Move only the proton, and $x$ gets smaller, while $X$ grows by the share $m_2/M$. In derivatives this reads
$$ \frac{\partial}{\partial x_1} = \frac{m_1}{M}\,\frac{\partial}{\partial X} + \frac{\partial}{\partial x} , \qquad \frac{\partial}{\partial x_2} = \frac{m_2}{M}\,\frac{\partial}{\partial X} - \frac{\partial}{\partial x} . $$

*Squares.* The kinetic energy needs each of them squared and divided by its mass. The mixed terms are $+\frac2M\,\frac{\partial^2}{\partial X\,\partial x}$ from the electron and $-\frac2M\,\frac{\partial^2}{\partial X\,\partial x}$ from the proton. They cancel.

*Sum.* The terms with $X$ add up to $(m_1 + m_2)/M^2$, which is $1/M$. The terms with $x$ add up to $1/m_1 + 1/m_2$. So
$$ -\frac{\hbar^2}{2m_1}\,\frac{\partial^2}{\partial x_1^2} - \frac{\hbar^2}{2m_2}\,\frac{\partial^2}{\partial x_2^2} = -\frac{\hbar^2}{2M}\,\frac{\partial^2}{\partial X^2} - \frac{\hbar^2}{2\mu}\,\frac{\partial^2}{\partial x^2} , \qquad \frac1\mu = \frac{1}{m_1} + \frac{1}{m_2} . $$ {#eq:hyd-split}
:::

The mass $\mu$ is the reduced mass of @eq:reduced-mass. For hydrogen it is $0.99946\,m_\mathrm{e}$.

The energy of the attraction depends on the distance $r$ and on nothing else. So the Hamiltonian is a sum of two parts that do not know of each other. You know from the box in three dimensions what this means (@sec:agm-box). The wave function is a product, and the energies add up:

- The factor with the centre of mass is the wave of a free particle with the mass $M$. The atom as a whole flies through the room like any other particle.
- The factor with $\mathbf{r}$ belongs to one particle with the mass $\mu$. It moves around a fixed centre that pulls with the Coulomb force.

The second factor is what we want. From now on $\psi(\mathbf{r})$ is this factor, and "the electron" is a short name for this one particle with the mass $\mu$. The proton is taken as a point. Its real radius is $\qty{0.84}{fm}$, and Chapter 11 looks at what that changes.

::: example ex:hyd-proton-moves (The other cloud)
Does the proton sit still? How large is the region in which you would find it, if the atom as a whole is at rest?

*Places.* Measure from the centre of mass. The electron is then at $(m_2/M)\,\mathbf{r}$ and the proton at $-(m_1/M)\,\mathbf{r}$. With $m_2/m_1 = 1836$ the factor for the proton is $1/1837$.

*Cloud.* So the proton has a cloud with the same form as that of the electron, but 1837 times smaller. Take $\qty{53}{pm}$ as the size of the electron's cloud, from @fig:hyd-opening. Then the one of the proton is $\qty{53}{pm}/1837 = \qty{29}{fm}$.

*Compare.* The proton has a radius of $\qty{0.84}{fm}$. So the region is about 34 times as large as the proton itself. The proton does not sit still. It moves far, measured by its own size.
:::

## The equation for the distance

The energy of a proton and an electron at the distance $r$ is $-e^2/4\pi\varepsilon_0r$. This depends on the distance only, so everything from Section 6 of Chapter 7 can be used. The state is $\frac{u(r)}{r}\,Y_l^{m_l}$, and @eq:agm-radial becomes
$$ -\frac{\hbar^2}{2\mu}\,u'' + \left(\frac{\hbar^2\,l(l + 1)}{2\mu r^2} - \frac{e^2}{4\pi\varepsilon_0r}\right)u = E\,u , \qquad u(0) = 0 . $$ {#eq:hyd-radial}

Four constants stand in this line: $\hbar$, $\mu$, $e$ and $\varepsilon_0$. For the oscillator you got rid of all constants with a good unit of length (@eq:qho-unitless). Do the same here. Let $a$ be a length that we choose later, and count the distance in this length, $r = a\rho$. The kinetic energy then comes in steps of $\hbar^2/2\mu a^2$, and the attraction in steps of $e^2/4\pi\varepsilon_0a$. Choose $a$ so that the second amount is exactly twice the first one:
$$ a = \frac{4\pi\varepsilon_0\hbar^2}{\mu e^2} , \qquad E_\mathrm{R} = \frac{\hbar^2}{2\mu a^2} . $$ {#eq:hyd-units}
Divide the whole equation by $E_\mathrm{R}$. All constants are gone:
$$ -u'' + \left(\frac{l(l + 1)}{\rho^2} - \frac2\rho\right)u = \varepsilon\,u , \qquad \varepsilon = \frac{E}{E_\mathrm{R}} . $$ {#eq:hyd-unitless}
Here $u''$ is the second derivative with respect to $\rho$.

What are the two units? Put in the numbers. The length is $a = \qty{52.95}{pm}$, and the energy is $E_\mathrm{R} = \qty{13.598}{eV}$. You know both of them. The first one is the radius of Bohr's smallest circle, with the reduced mass in it. The second one is the energy that it takes to pull the electron out of the atom. But we have not solved anything yet, and no circle was used. The constants $\hbar$, $e^2/4\pi\varepsilon_0$ and a mass can be put together to a length in only one way, and the same holds for an energy. Bohr's theory had the same constants in it. So up to some factor like 2 or $\pi$ it had to find the same length. That is the first part of the answer to our riddle.

For a nucleus without any motion, $\mu$ would be $m_\mathrm{e}$. The length is then the Bohr radius $a_0 = \qty{52.918}{pm}$ of the tables, and the energy is $\qty{13.606}{eV}$. The difference is one part in 1836. In this chapter it matters only when we compare with sharp spectral lines.

@eq:hyd-unitless has another surprise. The finite well had a number for its strength, and wells with different numbers had different pictures (@sec:sst-finite-well). Here no such number is left. All atoms with one electron have the same picture. Only the scale of length and the scale of energy are different.

## A hill in front of the proton

::: figure fig:hyd-wells {fig=q2-08-wells width=1}
The bracket of @eq:hyd-unitless for $l = 0$, 1, 2 and 3. For $l = 0$ the curve falls without end. The other curves have a hill in front of the proton and a lowest place, marked by a dot. The dots lie at $\rho = 2$, 6 and 12, with the energies $-\frac12$, $-\frac16$ and $-\frac{1}{12}$. The dashed line is the measured energy of the ground state.
:::

The bracket in @eq:hyd-unitless is the effective potential, @fig:hyd-wells. For $l \ge 1$ the centrifugal barrier closes the way to the proton, and a bowl is left. Where is the bottom of this bowl? The derivative of $l(l+1)/\rho^2 - 2/\rho$ is zero at $\rho = l(l + 1)$, and the energy there is
$$ \varepsilon_\text{bottom} = -\frac{1}{l(l + 1)} . $$ {#eq:hyd-bottom}

Now something follows without any further calculation. It takes $\qty{13.6}{eV}$ to pull the electron out of a hydrogen atom in its ground state. So the ground state has $\varepsilon = -1$. A state must lie above the bottom of its bowl, because it needs some kinetic energy. For $l = 1$ the bottom is at $-\frac12$, and that is $-\qty{6.8}{eV}$. For larger $l$ it is still higher. Not one of these bowls is deep enough. So the ground state must have $l = 0$.

This settles the question of the opening. The electron in the ground state has no angular momentum, and the measured energy says so. For $l = 0$ there is no hill. The well has no bottom either: it goes down without end as you come closer. What stops the electron there? This is the subject of the next section.

::: check chk:hyd-one-particle
1. Why may we solve the problem for one particle, although two particles move?
2. Suppose $\hbar$ were twice as large. How would the size of the atom change, and how would its energies change?
3. An atom is in a state with the energy $-\qty{1.51}{eV}$. Which values of $l$ are ruled out by @eq:hyd-bottom?
:::
