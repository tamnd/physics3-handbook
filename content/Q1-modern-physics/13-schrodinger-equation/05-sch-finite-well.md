---
title: Finite wells and tunnelling
---

Real walls are never infinitely high. An electron in a metal is held by a few electronvolts, and an alpha particle in a nucleus by a few tens of mega-electronvolts. This section lowers the walls of the box. The wave then reaches into the walls, the levels drop, and a particle can come out on the far side of a wall that it has not the energy to climb.

## A well with finite walls

Let $U = 0$ for $0 < x < L$ and $U = U_0$ outside. A dip of the potential energy that can hold a particle is a **potential well**. For a level with $0 < E < U_0$ the wave oscillates inside, as in the box. Outside, $E < U$, and by @eq:sch-kappa the wave dies away as $e^{-\kappa|x|}$ with $\kappa = \sqrt{2m(U_0 - E)}/\hbar$. The solution that grows outside is ruled out, since it cannot be normalized.

At each wall $\psi$ and its slope must be continuous, as at the step of Section 3. The oscillation inside must meet the decaying tail with the same value and the same slope. For most energies this fails at one of the two walls. Only some energies pass at both, and these are the levels of the well.

The levels of a finite well follow from an equation that has no solution in closed form, but a computer finds them at once. For an electron in a well $\qty{1.0}{nm}$ wide and $\qty{5.0}{eV}$ deep they are $\qty{0.272}{eV}$, $\qty{1.077}{eV}$, $\qty{2.379}{eV}$ and $\qty{4.059}{eV}$, @fig:sch-finite-well. The box of the same width has $\qty{0.376}{eV}$, $\qty{1.504}{eV}$, $\qty{3.384}{eV}$ and $\qty{6.016}{eV}$. Each level of the finite well lies lower. Its wave reaches into the walls, so it is a little longer than in the box, and it bends less.

::: figure fig:sch-finite-well {fig=q1-13-finite-well width=0.8 alt="A well drawn as a grey floor between x equals 0 and x equals 1 nanometre, with grey walls of height 5 electronvolts on both sides. Four horizontal lines inside the well mark the levels 0.27, 1.08, 2.38 and 4.06 electronvolts. On each line sits a wave with 0, 1, 2 and 3 nodes that does not end at the walls but runs into them and dies away there. Short dashed lines next to the right wall mark the box levels 0.38, 1.50, 3.38 and 6.02 electronvolts, the last one above the top of the walls."}
The four levels of an electron in a well $\qty{1.0}{nm}$ wide and $\qty{5.0}{eV}$ deep, each with its wave $\psi_n$ on a scale of its own. The waves reach into the walls and die away there. The short dashed lines mark the levels of the box of the same width. Each level of the finite well lies below the level of the box with the same number of nodes.
:::

A finite well has only a finite number of levels. A level needs $E < U_0$, and the levels grow roughly as $n^2$. The well of @fig:sch-finite-well holds four. The count is the smallest whole number above $L\sqrt{8mU_0}/h$, here above $3.65$. This rule holds for a well with flat bottom and equal walls on both sides. Such a well in one dimension holds at least one level, however shallow it is. A particle with $E > U_0$ is not held at all and can have any energy.

In the lowest level the tail outside has $1/\kappa = \qty{0.090}{nm}$, about a tenth of the width of the well. The electron is found inside the walls in 0.8 percent of all measurements. A classical particle with the same energy never goes there.

## The shooting method

A computer can find the levels of any well, whatever its shape, by trial. Start deep inside the left wall, where $\psi$ is tiny, and step the equation @eq:sch-tise across the well. On a grid with the step $h$ the second derivative is $(\psi_{j+1} - 2\psi_j + \psi_{j-1})/h^2$, and the equation becomes a rule for the next value:
$$
\psi_{j+1} = 2\psi_j - \psi_{j-1} + \frac{2m}{\hbar^2}(U_j - E)\,\psi_j\,h^2.
$$ {#eq:sch-shoot}
For an electron, with $x$ in nanometres and the energies in electronvolts, the factor $2m_\mathrm{e}/\hbar^2$ is 26.25 in these units. A short program in Python steps the well of @fig:sch-finite-well from $x = \qty{-1}{nm}$ to $x = \qty{2}{nm}$:

```text
def shoot(E):                       # psi far right of the well, for the energy E in eV
    h = 0.001                       # step in nm
    psi0, psi1 = 0.0, 1e-6          # deep inside the left wall
    for j in range(1, 3000):
        x = -1.0 + j * h
        U = 0.0 if 0 < x < 1 else 5.0
        psi0, psi1 = psi1, 2 * psi1 - psi0 + 26.25 * (U - E) * psi1 * h * h
    return psi1
```

For most energies the wave shoots off to large values beyond the right wall, upwards or downwards, @fig:sch-shooting. A growing wave cannot be normalized, so these energies are not levels. Between an energy where the end goes up and one where it goes down lies a level. Halve the interval forty times and the level is fixed to many figures. From the start values $\qty{0.1}{eV}$ and $\qty{0.5}{eV}$ the program finds $\qty{0.272}{eV}$, the level of the well to three figures.

::: figure fig:sch-shooting {fig=q1-13-shooting width=1 interactive=sch-shooting alt="A well between x equals 0 and 1 nanometre with walls of 5 electronvolts, drawn as grey areas. Three waves start at the left far inside the wall at zero and rise through the well. The wave for 0.262 electronvolts ends far to the right shooting upwards. The wave for 0.282 electronvolts ends shooting downwards. The wave for 0.272 electronvolts dies away towards zero inside the right wall."}
The shooting method for the lowest level of the well of @fig:sch-finite-well. Each wave starts at zero far inside the left wall and is stepped across with @eq:sch-shoot. Below the level the end shoots up, above it the end shoots down. At $\qty{0.272}{eV}$ the wave dies away inside the right wall.
:::

## A barrier

Now turn the well upside down. A barrier of height $U_0$ and width $a$ stands in the way of a particle with $E < U_0$, @fig:sch-barrier (a). A classical particle bounces back. The wave reaches into the barrier and dies away as $e^{-\kappa x}$, but the barrier ends before the wave has died away. Behind it, what is left of the wave runs on. The particle passes a wall that it cannot climb. This is **tunnelling**.

The fraction of the particles that come through is the transmission $T$. The full solution matches the waves at both faces. For a thick barrier the result is
$$
T \approx 16\,\frac{E}{U_0}\left(1 - \frac{E}{U_0}\right)e^{-2\kappa a}, \qquad \kappa = \frac{\sqrt{2m(U_0 - E)}}{\hbar}.
$$ {#eq:sch-tunnel}
The rule needs $\kappa a \gg 1$, a wave that has fallen far inside the barrier. Then the exponential sets the size of $T$, and the factor in front, at most 4, only adjusts it. The amplitude falls by $e^{-\kappa a}$ across the barrier, and $T$ is its square.

::: example ex:sch-tunnel-electron (An electron through a barrier)
An electron with $E = \qty{1.0}{eV}$ meets a barrier $\qty{2.0}{eV}$ high and $\qty{1.0}{nm}$ wide. Find the fraction that comes through. What changes for a barrier of $\qty{0.50}{nm}$, and for a proton in place of the electron?

Here $U_0 - E = \qty{1.0}{eV}$, and as in @exr:sch-step-tail, $\kappa = \qty{5.12e9}{m^{-1}}$. So $\kappa a = 5.12$, large enough for @eq:sch-tunnel, and $e^{-2\kappa a} = 3.55 \times 10^{-5}$. With $E/U_0 = 0.5$ the factor in front is 4, and $T = 1.4 \times 10^{-4}$. The full solution gives the same to two figures. About one electron in 7000 comes through.

For the barrier of $\qty{0.50}{nm}$, $e^{-2\kappa a} = 5.96 \times 10^{-3}$ and $T \approx 0.024$, a hundred and seventy times more. Halving the width took the square root of the exponential. A proton has a mass 1836 times larger, so $\kappa$ grows by $\sqrt{1836} = 42.8$. Through $\qty{1.0}{nm}$ it has $e^{-2\kappa a} \approx 10^{-191}$. Heavy particles do not tunnel through barriers of atomic size.
:::

::: figure fig:sch-barrier {fig=q1-13-barrier width=1 interactive=sch-tunnel alt="Two graphs. Graph a: a barrier drawn as a grey block between x equals 0 and x equals 0.5 nanometre. On the left a wave oscillates with large swings; inside the block a curve falls steeply; on the right a wave with small swings runs on. Graph b: the transmission on a logarithmic axis from 10 to the minus 6 to 1 against the width of the barrier from 0 to 1.2 nanometres. A solid curve falls nearly as a straight line, and a dashed curve lies on it except at the smallest widths, where it rises above."}
An electron of $\qty{1.0}{eV}$ at a barrier $\qty{2.0}{eV}$ high. (a) The real part of the wave for a barrier $\qty{0.50}{nm}$ wide: the wave that comes in and is reflected on the left, the falling wave inside, and the weaker wave that runs on behind. (b) The transmission against the width of the barrier, from the full solution (solid) and from @eq:sch-tunnel (dashed). On the logarithmic axis $T$ falls as a straight line once $\kappa a$ is larger than about 1.
:::

## Alpha decay

Chapter 7 left a puzzle. Among the even isotopes of polonium the energy of the alpha particle changes by less than a factor of two, and the half-life by 14 powers of ten (@fig:dcy-geiger-nuttall). In 1928 George Gamow, and independently Ronald Gurney and Edward Condon, explained it by tunnelling [@gamow1928].

Gamow pictured the alpha particle inside the nucleus as a particle in a well of radius $R$, @fig:sch-gamow. Outside $R$ the nuclear force ends, and the daughter nucleus of charge $Z_\mathrm{d}e$ repels the alpha particle with the Coulomb energy $U(r) = 2Z_\mathrm{d}e^2/(4\pi\varepsilon_0r)$. For polonium the daughter is lead, $Z_\mathrm{d} = 82$. With $R = \qty{1.2}{fm}\,(A_\mathrm{d}^{1/3} + 4^{1/3}) = \qty{9.0}{fm}$, the top of the Coulomb wall is about $\qty{26}{MeV}$ high. An alpha particle of energy $E$ meets the wall again at $b = 2Z_\mathrm{d}e^2/(4\pi\varepsilon_0E)$. Between $R$ and $b$ it is inside the wall.

::: figure fig:sch-gamow {fig=q1-13-gamow width=0.8 alt="A graph of the potential energy in megaelectronvolts, from minus 10 to 30, against the distance r in femtometres, from 0 to 50. Inside 9 femtometres the energy is a flat well below zero. At 9 femtometres it jumps up to 26 and then falls as a curve towards zero. Two horizontal lines mark the energies 8.95 and 5.22 megaelectronvolts. Each runs from the inner edge of the curve, at 9 femtometres, to the point where it meets the curve again, at 26 and at 45 femtometres, and these stretches are drawn thick."}
Gamow's picture of alpha decay of polonium. Inside $R = \qty{9.0}{fm}$ the nuclear force holds the alpha particle in a well; outside, the Coulomb energy of the alpha particle and the lead nucleus falls as $1/r$. The thick stretches show the part of the wall that the alpha particle of $^{212}\mathrm{Po}$, $\qty{8.95}{MeV}$, and of $^{208}\mathrm{Po}$, $\qty{5.22}{MeV}$, must tunnel through.
:::

The wall is not flat, so @eq:sch-tunnel does not apply as it stands. A thick wall that changes slowly can be cut into thin slices, each with its own $\kappa(r)$. The exponentials of the slices multiply, and their exponents add:
$$
T \approx e^{-2G}, \qquad 2G = \frac{2}{\hbar}\int_R^b\sqrt{2m_\alpha\,(U(r) - E)}\,\mathrm{d}r.
$$ {#eq:sch-gamow}
The factor in front is dropped: it changes $T$ by a factor of a few, while the exponent changes it by many powers of ten. The integral has a closed form, and a computer gives it at once.

Inside the nucleus the alpha particle moves at the speed $v = \sqrt{2E/m_\alpha}$, and it hits the wall about $v/(2R)$ times a second. Each hit gives a chance $T$ to leave. So the decay constant is $\lambda = (v/2R)\,e^{-2G}$, and the half-life is $\ln 2/\lambda$.

::: example ex:sch-gamow (Two isotopes of polonium)
Use Gamow's model to compare $^{212}\mathrm{Po}$, with $E = \qty{8.95}{MeV}$, and $^{208}\mathrm{Po}$, with $E = \qty{5.22}{MeV}$. Take the alpha energy equal to the $Q$ value of Chapter 7 (@sec:dcy-energy).

For $^{212}\mathrm{Po}$ the alpha particle meets the wall again at $b = \qty{26.4}{fm}$, and the integral gives $2G = 32.6$. With $v = 0.069\,c$ and $R = \qty{9.0}{fm}$ the alpha particle hits the wall $1.2 \times 10^{21}$ times a second. The model gives $t_{1/2} = \qty{8.7e-8}{s}$, against the measured $\qty{2.94e-7}{s}$.

For $^{208}\mathrm{Po}$ the alpha particle meets the wall again at $b = \qty{45.3}{fm}$, and $2G = 64.3$. The wall is nearly twice as thick and the alpha particle is deeper below its top. The exponent doubles, and $e^{-2G}$ shrinks by $e^{31.7} = 6 \times 10^{13}$. The model gives $t_{1/2} = \qty{6.8e6}{s}$, against the measured $\qty{9.15e7}{s}$, which is 2.9 years.
:::

For the six even isotopes of @fig:dcy-geiger-nuttall the model, with no fitted number, follows the measured half-lives over 14 powers of ten. It misses each by a factor between 1.4 and 22. The factor in front, the chance that an alpha particle is formed in the nucleus, and the radius are crude. None of them changes the slope. The Geiger-Nuttall rule follows too. The largest part of $2G$ is proportional to $Z_\mathrm{d}/v$, and $v$ grows as $\sqrt{E}$, so $\log t_{1/2}$ grows in a straight line with $1/\sqrt{E}$. Q2 does the integral and the factor in front.

## The scanning tunnelling microscope

An electron in a metal needs the work function $\phi$, a few electronvolts, to leave it (@sec:pho-einstein-equation). Between a metal tip and a metal surface a gap of vacuum is a barrier of height about $\phi$. Put a small voltage across a gap of a few tenths of a nanometre, and electrons tunnel across. The current follows $e^{-2\kappa a}$, where $a$ is the width of the gap.

For $\phi = \qty{4.5}{eV}$, the work function of tungsten, $1/\kappa = \qty{0.092}{nm}$. A gap wider by $\qty{0.1}{nm}$ cuts the current by a factor of 8.8, and a change of $\qty{0.01}{nm}$ changes it by a quarter. Gerd Binnig, Heinrich Rohrer and co-workers measured this steep fall in 1982 [@binnig1982]. They then moved a sharp tip across a surface and kept the current fixed by moving the tip up and down. The motion of the tip traces the atoms of the surface. Binnig and Rohrer received one half of the Nobel Prize in Physics for 1986 for this microscope. The other half went to Ernst Ruska for the electron microscope.

::: check chk:sch-finite-well
1. Does the lowest level of a finite well lie above or below the lowest level of the box of the same width?
2. A barrier is made twice as thick, with $\kappa a$ large. By what power does $e^{-2\kappa a}$ change?
3. Why can an alpha particle with $\qty{9}{MeV}$ leave a nucleus whose Coulomb wall is $\qty{26}{MeV}$ high?
:::
