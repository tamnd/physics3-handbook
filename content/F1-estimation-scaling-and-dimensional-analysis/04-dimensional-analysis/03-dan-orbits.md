---
title: Orbits and Kepler's third law
---

A planet goes round the Sun on a near circle. Its period $T$, the year of the planet, can depend on the size $a$ of the orbit, on the constant of gravitation $G$ and on the mass $M$ of the Sun. For an ellipse, $a$ is the semi-major axis, half of the longest diameter. The list leaves out the mass of the planet, so the law that it gives holds for a body of much smaller mass than the central body. A planet falls toward the Sun as any body falls, with an acceleration that does not depend on its own mass, as the bob of the pendulum does.

## The exponents

Try $T = C\, a^{x} G^{y} M^{z}$, with $\dim G = \mathsf{M}^{-1}\mathsf{L}^{3}\mathsf{T}^{-2}$ from @ex:dim-gravitation. The equations are
$$ \mathsf{M}:\ -y + z = 0, \qquad \mathsf{L}:\ x + 3y = 0, \qquad \mathsf{T}:\ -2y = 1 . $$
So $y = -\frac{1}{2}$, $z = -\frac{1}{2}$ and $x = \frac{3}{2}$, and
$$ T = C\sqrt{\frac{a^{3}}{GM}} . $$ {#eq:dan-kepler}
$G$ and $M$ have the same exponent, so they come only as the product $GM$. The square of the period goes as the cube of the size of the orbit, $T^{2} \propto a^{3}$. Johannes Kepler found this law in 1619 from the orbits of the planets [@kepler1619], seventy years before Newton's law of gravitation explained it.

## The test on the planets

On log-log axes @eq:dan-kepler is a line of slope $\frac{3}{2}$ for the bodies that go round one centre. @fig:dan-kepler plots the eight planets with the data of `nasa-planets` [@williams2026]. A fit by least squares to the logarithms gives the slope $1.498 \pm 0.001$, with the uncertainty from the scatter about the line. The four large moons of Jupiter [@williams2023jovian] give $1.5002 \pm 0.0001$. The law holds over a factor of 78 in the size of the orbit for the planets.

::: figure fig:dan-kepler {fig=f1-04-kepler width=1 interactive=dan-kepler}
The periods of the eight planets and of the four large moons of Jupiter against the size of their orbits, on log-log axes. Each set lies on a line of slope 3/2. The line of the moons is higher, because Jupiter has less mass than the Sun.
:::

The two lines are parallel, and the gap between them is the mass. At one size of orbit, @eq:dan-kepler gives the ratio of the periods as $\sqrt{M_\odot/M_\text{J}}$, where $M_\odot$ is the mass of the Sun and $M_\text{J}$ that of Jupiter. For the data, $T/a^{3/2}$ of the four moons is on average 32.36 times that of the Earth. So the Sun has $32.36^{2} = 1047$ times the mass of Jupiter, with no constant and no $G$. The masses in the table give 1048.

::: example ex:dan-iss (The period of a low orbit from the Moon)
The Moon goes round the Earth in 27.3 days at $a = \qty{384000}{km}$ [@williams2026]. The International Space Station flies 400 km above the surface of the Earth, which has the radius 6378 km. Find the period of the station.

*The ratio.* Both go round the Earth, so $C$, $G$ and $M$ are the same, and $T \propto a^{3/2}$. The station has $a = 6378 + 400 = \qty{6778}{km}$.

*The period.* $T = 27.3\ \mathrm{d} \times (6778/384\,000)^{3/2} = 0.0640\ \mathrm{d}$, which is 92 min.

*Check.* In one day of 1440 min the station goes round the Earth about 16 times, and the crew sees 16 sunrises.
:::

## The constant and the mass of the Sun

The constant $C$ needs the equation of motion. The volume Mechanics (M1), Chapter 12, finds $C = 2\pi$ for a circular orbit. With it, one planet gives the mass of the Sun.

::: example ex:dan-sun-mass (The mass of the Sun from the year)
The Earth goes round the Sun in 365.2 days [@williams2026] at $a = \const{au}$. Find the mass of the Sun with $C = 2\pi$ and $G = \const{G}$.

*Solve for $M$.* From @eq:dan-kepler, $M = 4\pi^{2} a^{3}/(G T^{2})$.

*The numbers.* $T = 365.2 \times 86\,400\ \mathrm{s} = \qty{3.155e7}{s}$. So $M = 4\pi^{2} \times (1.496 \times 10^{11})^{3}/(6.674 \times 10^{-11} \times (3.155 \times 10^{7})^{2}) = \qty{1.99e30}{kg}$.

*Check.* The table gives $1.9884 \times 10^{30}$ kg [@williams2026]. The answer agrees to the three digits of the inputs.
:::

::: check chk:dan-orbits
1. Mars is 1.52 times as far from the Sun as the Earth. Find the year of Mars in Earth years.
2. A moon of Jupiter and a planet of the Sun have orbits of one size. Which one has the shorter period?
3. Why does the mass of the planet not appear in @eq:dan-kepler?
:::
