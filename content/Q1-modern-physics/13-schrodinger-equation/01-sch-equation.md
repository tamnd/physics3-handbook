---
title: An equation for matter waves
---

Chapter 12 moved a packet by adding plane waves, each with its own frequency $\omega(k) = \hbar k^2/2m$ (@eq:wpk-free). That works for a free particle. An electron in an atom feels a force, and its waves are not plane waves. This section finds the equation that a matter wave obeys, first for a free particle and then with a potential energy.

## A plane wave

A free particle with the momentum $p$ and the energy $E$ has the wave
$$
\Psi(x, t) = A\,e^{i(kx - \omega t)}, \qquad p = \hbar k, \qquad E = \hbar\omega,
$$ {#eq:sch-plane}
where $A$ is a constant. The relations are de Broglie's, in the form of @eq:wpk-hbar. We write $\Psi$ with a capital letter for a wave that depends on the place and the time. By Euler's formula the wave is $A\cos(kx - \omega t) + iA\sin(kx - \omega t)$ (math3:N1, Chapter 16). Its real and imaginary parts are two cosine waves a quarter of a wavelength apart, @fig:sch-plane-wave (a). Its absolute value is $|A|$ at every place and at every time.

::: figure fig:sch-plane-wave {fig=q1-13-plane-wave width=1 alt="Two panels. Panel a: a graph against the position, from 0 to 2 wavelengths. A solid cosine wave labelled real part and a dashed wave labelled imaginary part, shifted by a quarter of a wavelength, both between minus A and A. A flat line at A is labelled absolute value of Psi. Panel b: a complex plane with a real axis across and an imaginary axis up, and a dashed circle of radius A. Three arrows from the centre end on the circle: one along the real axis labelled t equals 0, one turned 45 degrees clockwise labelled T over 8, and one pointing straight down labelled T over 4."}
The plane wave @eq:sch-plane. (a) At $t = 0$: the real part (solid), the imaginary part (dashed) and the absolute value $|\Psi| = A$ (flat line), against the position in wavelengths. (b) The value of $\Psi$ at $x = 0$ as an arrow in the complex plane, at three times. The arrow keeps its length $A$ and turns clockwise once in the period $T = 2\pi/\omega$.
:::

At a fixed place the value $\Psi$ is a complex number that turns, @fig:sch-plane-wave (b). In the time $t$ it turns through the angle $\omega t$, clockwise, and its length stays $|A|$. The crests of the real part move along $x$ at the phase velocity $\omega/k$.

## Reading the equation off the wave

Take the derivatives of @eq:sch-plane. A derivative in time brings down the factor $-i\omega$, and two derivatives in space bring down $(ik)^2 = -k^2$. So
$$
i\hbar\,\frac{\partial\Psi}{\partial t} = \hbar\omega\,\Psi = E\,\Psi, \qquad -\frac{\hbar^2}{2m}\,\frac{\partial^2\Psi}{\partial x^2} = \frac{(\hbar k)^2}{2m}\,\Psi = \frac{p^2}{2m}\,\Psi.
$$ {#eq:sch-derivatives}
The sign $\partial$ marks a partial derivative, taken with the other variable held fixed (math3:N4, Chapter 7). A free particle that is slow compared with light has $E = p^2/(2m)$. The two right sides are then equal, and so are the two left sides:
$$
i\hbar\,\frac{\partial\Psi}{\partial t} = -\frac{\hbar^2}{2m}\,\frac{\partial^2\Psi}{\partial x^2}.
$$ {#eq:sch-free}
A plane wave solves @eq:sch-free when its frequency and its wave number obey $\hbar\omega = \hbar^2k^2/(2m)$, and no other plane wave does. This is the relation $\omega(k)$ of the free particle in Chapter 12.

The equation turns the energy and the momentum into operations on the wave. The energy becomes $i\hbar\,\partial/\partial t$. The momentum becomes $-i\hbar\,\partial/\partial x$, since $-i\hbar\,\partial\Psi/\partial x = \hbar k\,\Psi$ for the plane wave. Put these operations into $E = p^2/(2m)$, let both sides act on $\Psi$, and @eq:sch-free comes out. Q2 builds its whole theory on this rule.

A wave on a string obeys the wave equation of M2, $\partial^2y/\partial t^2 = v^2\,\partial^2y/\partial x^2$ (@eq:weq-wave). It has two derivatives in time, and each harmonic wave with $\omega = vk$ solves it. A matter wave needs $\omega \propto k^2$, so one derivative in time must match two in space. The difference has two results. The first is that the wave at one instant fixes its whole future. A string needs both its shape and its velocity at the start. The second is that the wave must be complex, as the last part of this section shows.

## Adding a potential energy

Now let a force act on the particle, with the potential energy $U(x)$. Its energy is $E = p^2/(2m) + U(x)$, and the same rule turns this into an equation. Schrödinger found it in the winter of 1925 to 1926, first in the form for a fixed energy that Section 3 derives [@schrodinger1926]. The form with time followed a few months later.

::: law law:sch-schrodinger (The Schrödinger equation) {lean="none: a postulate of quantum mechanics; the evidence is the agreement of its solutions with measured spectra, which Q2 starts with hydrogen"}
A particle of mass $m$ that moves along the $x$ axis with the potential energy $U(x)$ has a wave $\Psi(x, t)$ that obeys
$$
i\hbar\,\frac{\partial\Psi}{\partial t} = -\frac{\hbar^2}{2m}\,\frac{\partial^2\Psi}{\partial x^2} + U(x)\,\Psi.
$$ {#eq:sch-schrodinger}
The law holds for one particle that is slow compared with light, in a potential energy that is real, when its spin plays no part. The potential energy may also change with time.
:::

This is the **Schrödinger equation** in one dimension. In three dimensions the second derivative becomes the sum of the second derivatives along $x$, $y$ and $z$. The three terms read as an energy balance. The left side stands for the total energy. On the right, the first term stands for the kinetic energy and the last for the potential energy.

Each term has the unit of an energy times the unit of $\Psi$. For the first term on the right, $\hbar^2/m$ divided by a length squared has the unit $\mathrm{J^2\,s^2/(kg\,m^2)} = \mathrm{J}$, since $\mathrm{J} = \mathrm{kg\,m^2/s^2}$. The check helps to find a lost factor in a long calculation.

The equation was not derived. The plane wave suggested it, and $E = p^2/(2m) + U$ fixed its form. A guess about matter is tested by its predictions. The first test was the hydrogen atom. In his first paper Schrödinger's equation gave the levels of Bohr, with no rule of quantization added by hand. Section 4 makes the first test of this chapter.

## Linearity

Every term of @eq:sch-schrodinger holds $\Psi$ once, to the first power. If $\Psi_1$ and $\Psi_2$ are solutions, then so is
$$
\Psi = c_1\Psi_1 + c_2\Psi_2
$$ {#eq:sch-superposition}
for any complex numbers $c_1$ and $c_2$. Put the sum into the equation. Each derivative of a sum is the sum of the derivatives. So each term splits into a part with $\Psi_1$ and a part with $\Psi_2$, and both parts balance. The equation is linear.

Two results follow at once. A packet of Chapter 12 is a sum of plane waves, and each of them solves @eq:sch-free, so the packet solves it too. And the amplitudes of two ways through two slits may be added, as Born's rule for two slits did (@eq:dbw-two-slit). The square of a solution, or its absolute value, is not a solution in general.

::: example ex:sch-standing (A standing matter wave)
Show that $\Psi(x, t) = A\sin(kx)\,e^{-i\omega t}$ solves @eq:sch-free when $\hbar\omega = \hbar^2k^2/(2m)$, and describe its density $|\Psi|^2$.

By Euler's formula, $\sin kx = (e^{ikx} - e^{-ikx})/(2i)$. So $\Psi$ is the sum of two plane waves with the momenta $+\hbar k$ and $-\hbar k$ and the same frequency $\omega$, each multiplied by a constant. Each solves @eq:sch-free under the stated condition, and by linearity the sum does too. A direct check gives the same: $\partial\Psi/\partial t = -i\omega\Psi$ and $\partial^2\Psi/\partial x^2 = -k^2\Psi$, so the two sides are $\hbar\omega\Psi$ and $(\hbar^2k^2/2m)\Psi$.

The density is $|\Psi|^2 = |A|^2\sin^2 kx$, since $|e^{-i\omega t}| = 1$. It does not change in time. It is zero at the nodes $x = 0, \pi/k, 2\pi/k$ and so on, which stay in place. Such a wave fits between two walls whose distance is a whole number of half wavelengths. Section 4 uses it.
:::

## Why the wave is complex

Could a real wave do the same job? Try $\Psi = \cos(kx - \omega t)$ in @eq:sch-free. The left side gives $i\hbar\omega\sin(kx - \omega t)$, and the right side gives $(\hbar^2k^2/2m)\cos(kx - \omega t)$. An imaginary sine cannot equal a real cosine at all places and times. The argument works for any real $\Psi$ and any real $U$. The left side of @eq:sch-schrodinger is then imaginary and the right side real, so both must be zero. A real solution could not change in time. A wave that moves must be complex.

The solution $\Psi(x, t)$ is the **wave function** of the particle. It is the probability amplitude of Chapter 11, now written as a function of the place and the time (@sec:dbw-one-at-a-time). Since it is complex, it is not the displacement of anything that a probe could touch. Neither its real part nor its imaginary part can be measured on its own. What a measurement reveals is $|\Psi|^2$, by Born's rule, and Section 2 makes this exact.

::: example ex:sch-electron-10 (The wave of a 10 eV electron)
An electron has the kinetic energy $\qty{10.0}{eV}$. Find the wave number, the wavelength and the angular frequency of its plane wave, and the time in which $\Psi$ at one place turns once. Check that the free equation holds.

The energy is $E = \qty{1.602e-18}{J}$, and the momentum is $p = \sqrt{2m_\mathrm{e}E} = \qty{1.708e-24}{kg.m/s}$. Then
$$
k = \frac{p}{\hbar} = \frac{\qty{1.7085e-24}{kg.m/s}}{\qty{1.0546e-34}{J.s}} = \qty{1.620e10}{m^{-1}},
$$
and the wavelength is $2\pi/k = \qty{0.388}{nm}$. The angular frequency is $\omega = E/\hbar = \qty{1.519e16}{s^{-1}}$. One turn takes $2\pi/\omega = h/E = \qty{0.414}{fs}$. For the check, $\hbar^2k^2/(2m_\mathrm{e}) = p^2/(2m_\mathrm{e}) = \qty{1.602e-18}{J}$, which equals $\hbar\omega$. The crests move at $\omega/k = \qty{9.38e5}{m/s}$, half the speed $p/m_\mathrm{e} = \qty{1.88e6}{m/s}$ of the electron, as in @eq:wpk-free.
:::

::: check chk:sch-equation
1. A plane wave of a free electron has $\hbar\omega = \qty{2.0}{eV}$. What is the kinetic energy of the electron?
2. $\Psi_1$ and $\Psi_2$ solve @eq:sch-schrodinger with the same $U$. Does $\Psi_1 - 3i\Psi_2$ solve it? Does $\Psi_1^2$?
3. Why can a real function that changes in time not solve @eq:sch-free?
:::
