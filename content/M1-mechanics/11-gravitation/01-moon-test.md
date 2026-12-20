---
title: The Moon test
---

A body that moves at constant speed on a circle of radius $r$ with the period $T$ has the speed $v = 2\pi r/T$. Its acceleration points to the centre and has the size $v^2/r$, the centripetal acceleration of Chapter 2. In terms of the period,
$$ a = \frac{v^2}{r} = \frac{4\pi^2 r}{T^2} . $$ {#eq:moon-acceleration}
The orbit of the Moon is almost a circle. So @eq:moon-acceleration gives the acceleration of the Moon from two numbers that astronomers measure well: its distance and its period. This section compares that acceleration with the acceleration $g$ of an apple near the ground.

## The acceleration of the Moon

The mean distance from the centre of the Earth to the centre of the Moon is $r = \qty{3.844e8}{m}$ [@williams2024]. The Moon goes once around the Earth, measured against the stars, in $T = \qty{27.3217}{d}$. This is the [sidereal month]{.idx}. The month of the phases, from one new Moon to the next, is longer, 29.5 days. The reason is that the Earth moves along its own orbit in the same time, so the Sun is no fixed mark. With the sidereal month, @eq:moon-acceleration gives
$$ a_\text{Moon} = \frac{4\pi^2 \times \qty{3.844e8}{m}}{(\qty{27.3217}{d})^2} = \qty{2.72e-3}{m/s^2} . $$
That is a small acceleration. In one minute, a body that starts with no velocity along the line to the Earth falls $\tfrac12 a t^2 = \qty{4.90}{m}$ toward it, the gap of @fig:moon-falls.

The acceleration of an apple near the ground is $g$, about \qty{9.8}{m/s^2}. The ratio of the two accelerations is
$$ \frac{g}{a_\text{Moon}} \approx 3600 . $$
The ratio of the two distances from the centre of the Earth is $r/R_\oplus$, with the mean radius of the Earth $R_\oplus = \qty{6371}{km}$. It is 60.3. Its square is 3640. The two numbers agree to about one percent: the acceleration falls as the inverse square of the distance from the centre of the Earth.

::: experiment xp:moon-test (The Moon test)
If the pull of the Earth on a body falls as $1/r^2$, where $r$ is the distance from the centre of the Earth, the acceleration of the Moon must be
$$ a_\text{Moon} = g \left( \frac{R_\oplus}{r} \right)^2 . $$ {#eq:moon-test}
Newton made this test in Book 3 of the *Principia* [@newton1999, Book 3, Proposition 4]. He took the distance of the Moon as 60 radii of the Earth and the sidereal month as 27 days, 7 hours and 43 minutes. For the circumference of the Earth he took 123 249 600 Paris feet, from the French survey of his time. From these numbers he found how far the Moon falls toward the Earth in one minute: about 15 Paris feet. Near the ground the inverse square law makes the acceleration $60^2$ times larger. A distance of fall is proportional to the acceleration times the square of the time. So a body near the ground must fall the same 15 feet in one second, a time 60 times shorter. [Huygens]{.idx} had measured the length of a pendulum that beats seconds in Paris. From it Newton found that a body near the ground falls 15 Paris feet, 1 inch and $1\tfrac79$ lines in the first second. The two falls agreed to better than one percent.
:::

We call this comparison the **Moon test**. @fig:moon-test-numbers shows it with today's numbers and with the distances to scale.

::: figure fig:moon-test-numbers {fig=m1-11-moon-test-numbers width=1}
The Moon test with today's numbers. The Earth and the Moon are drawn to scale on one line, 60.3 Earth radii apart. The acceleration of free fall at the ground is 3600 times the centripetal acceleration of the Moon, and the square of the ratio of the distances is 3640.
:::

::: example ex:moon-test (The Moon test with round numbers)
Do the Moon test with the round numbers that Newton used: the Moon at 60 Earth radii, with the radius of the Earth $R = \qty{6.37e6}{m}$, and the month $T = \qty{27.3}{d}$. Take $g = \qty{9.80}{m/s^2}$.

*Solution.* The distance of the Moon is $60R$, so $r = \qty{3.82e8}{m}$. Its acceleration from @eq:moon-acceleration is
$$ a = \frac{4\pi^2 r}{T^2} = \qty{2.71e-3}{m/s^2} . $$
The inverse square law predicts
$$ a_\text{pred} = \frac{g}{60^2} = \qty{2.72e-3}{m/s^2} . $$
The two values differ by less than one percent.

*Check.* The ratio $g/a$ must be close to $60^2 = 3600$. Here it is $9.80/0.00271 = 3.62 \times 10^3$.
:::

Why do the values not agree exactly? The data are good to many more digits than one percent. The reason is that the Earth does not stay at rest. The Moon pulls the Earth as the Earth pulls the Moon, and both move around their common centre of mass. Chapter 12 shows that the acceleration of the Moon relative to the Earth is then $G(M + m)/r^2$, where $m$ is the mass of the Moon, one eighty-first of the mass of the Earth. That raises the prediction by 1.2 percent. The Sun pulls both bodies too, and it changes the orbit of the Moon a little. Newton knew both corrections and discussed them in the *Principia*.

## The inverse square from the data

The Moon test uses only two points: the ground and the Moon. Two points fit many laws. A better test uses many bodies that go around one centre at different distances. Jupiter has four large moons, found by Galileo in 1610. For each moon, @eq:moon-acceleration gives the acceleration toward Jupiter from the radius and the period of its orbit.

Suppose that the acceleration follows a power law, $a = C r^n$. Then $\log a = \log C + n \log r$, and on log-log axes the points lie on a straight line with the slope $n$. The inverse square law predicts $n = -2$. @fig:inverse-square-check shows the test. The four moons of Jupiter lie on a line with the slope $-2.000$. The apple and the Moon lie on a second line of slope $-2$, lower because the Earth has less mass than Jupiter.

::: figure fig:inverse-square-check {fig=m1-11-inverse-square-check width=0.9}
The acceleration toward the centre against the distance from the centre, on log-log axes. For the Earth, the line of slope $-2$ through the apple at the ground passes through the Moon. For Jupiter, the four moons of Galileo, with the radii and periods of their orbits fitted to the JPL Horizons positions of 2024 [@horizons2026], lie on a line with the fitted slope $-2.000$.
:::

The same result follows from Kepler's third law, $T^2 \propto r^3$ for the orbits around one centre. Put $T^2 = k r^3$ into @eq:moon-acceleration: $a = 4\pi^2/(k r^2)$, so $a \propto 1/r^2$. Newton went this way too. Chapter 12 goes back the other way, from the law of gravitation to the three laws of Kepler, and for orbits that are not circles.

The data show that the acceleration toward a body falls as $1/r^2$. They do not yet say what the force depends on. @sec:law-of-gravitation answers that question.

::: check chk:moon-test
1. A satellite moves on a circle of radius $2R_\oplus$ about the centre of the Earth. By the inverse square law, what is its acceleration in units of $g$?
2. Why does the Moon test use the period of \qty{27.3}{d} and not the time of \qty{29.5}{d} from one full Moon to the next?
3. The Moon falls \qty{4.9}{m} toward the Earth in each minute. Why does it not come closer to the Earth?
4. On a log-log graph of $a$ against $r$, the points of some moons lie on a line of slope $-3$. How does their acceleration depend on $r$?
:::
