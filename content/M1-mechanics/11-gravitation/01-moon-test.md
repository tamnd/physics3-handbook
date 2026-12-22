---
title: The Moon test
---

Nobody can hold the Moon still, let it go and time its fall. But the Moon is falling already, and its orbit tells how fast. A body that moves at constant speed on a circle of radius $r$ with the period $T$ has the speed $v = 2\pi r/T$. Its acceleration points to the centre and has the size $v^2/r$, the centripetal acceleration of Chapter 2. In terms of the period,
$$ a = \frac{v^2}{r} = \frac{4\pi^2 r}{T^2} . $$ {#eq:moon-acceleration}
The orbit of the Moon is almost a circle. So two numbers that astronomers measure well, its distance and its period, give its acceleration through @eq:moon-acceleration. We can then put this acceleration next to that of an apple near the ground, $g$.

## The acceleration of the Moon

The mean distance from the centre of the Earth to the centre of the Moon is $r = \qty{3.844e8}{m}$ [@williams2024]. The Moon goes once around the Earth, measured against the stars, in $T = \qty{27.3217}{d}$. This is the [sidereal month]{.idx}. From one new Moon to the next takes longer, 29.5 days. This is the month of the phases. It is longer because the Earth moves along its own orbit in the same time, so the Sun is no fixed mark. @fig:sidereal-month shows this. With the sidereal month, @eq:moon-acceleration gives
$$ a_\text{Moon} = \frac{4\pi^2 \times \qty{3.844e8}{m}}{(\qty{27.3217}{d})^2} = \qty{2.72e-3}{m/s^2} . $$
That is a small acceleration. In one minute, a body that starts with no velocity along the line to the Earth falls $\tfrac12 a t^2 = \qty{4.90}{m}$ toward it, the gap of @fig:moon-falls.

::: figure fig:sidereal-month {fig=m1-11-sidereal-month width=0.85 alt="A view from above, not to scale: the Sun in the middle, and an arc of the orbit of the Earth. At t = 0 the Moon lies between the Earth and the Sun: a new Moon. After 27.3 days the Earth has moved 26.9 degrees along its orbit. The Moon points again to the same far star, but it is not yet on the line to the Sun: it must turn 26.9 degrees more. The next new Moon comes after 29.5 days."}
The sidereal month and the month of the phases, seen from above and not to scale. In 27.3 days the Moon turns once relative to the stars, but in the same time the Earth moves $26.9^\circ$ along its orbit. The Moon must turn $26.9^\circ$ more before it is again between the Earth and the Sun, so the next new Moon comes after 29.5 days.
:::

An apple near the ground has the acceleration $g$, about \qty{9.8}{m/s^2}. The ratio of the two accelerations is
$$ \frac{g}{a_\text{Moon}} \approx 3600 . $$
Now compare the distances from the centre of the Earth. With the mean radius of the Earth $R_\oplus = \const{R_E_mean}$, their ratio $r/R_\oplus$ is 60.3, and its square is 3640. The two numbers agree to about one percent: the acceleration falls as the inverse square of the distance from the centre of the Earth.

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
Do the Moon test with the round numbers that Newton used: the Moon at 60 Earth radii, with the radius of the Earth $R = \const[3]{R_E_mean}$, and the month $T = \qty{27.3}{d}$. Take $g = \qty{9.80}{m/s^2}$.

*Solution.* The distance of the Moon is $60R$, so $r = \qty{3.82e8}{m}$. Its acceleration from @eq:moon-acceleration is
$$ a = \frac{4\pi^2 r}{T^2} = \qty{2.71e-3}{m/s^2} . $$
The inverse square law predicts
$$ a_\text{pred} = \frac{g}{60^2} = \qty{2.72e-3}{m/s^2} . $$
The two values differ by less than one percent.

*Check.* The ratio $g/a$ must be close to $60^2 = 3600$. Here it is $9.80/0.00271 = 3.62 \times 10^3$.
:::

Why do the values not agree exactly? The data are good to many more digits than one percent, so they are not the reason. But we took the Earth to be at rest, and it is not. The Moon pulls the Earth as the Earth pulls the Moon, and both move around their common centre of mass. Chapter 12 shows that the acceleration of the Moon relative to the Earth is then $G(M + m)/r^2$, where $m$ is the mass of the Moon, one eighty-first of the mass of the Earth. That raises the prediction by 1.2 percent. The Sun pulls both bodies too, and it changes the orbit of the Moon a little. Newton knew both corrections and discussed them in the *Principia*. @fig:moon-test-correction shows the measured value and the two predictions.

::: figure fig:moon-test-correction {fig=m1-11-moon-test-correction width=1.0 alt="(a) The Earth as a disc, with the common centre of mass C of the Earth and the Moon inside it, 4670 kilometres from the centre of the Earth. A dashed circle about C is the path of the centre of the Earth. The Moon is to the right, at 60.3 Earth radii, not to scale. (b) Three values of the acceleration of the Moon, in units of 0.001 metres per second squared: measured from the orbit, 2.723; predicted with the Earth fixed, GM over r squared, 2.698, 0.9 percent low; predicted with the Earth free to move, G times M plus m over r squared, 2.731, 1.2 percent higher and 0.3 percent above the measured value."}
Why the Moon test does not agree exactly. (a) The Earth and the Moon both move around their common centre of mass C. It is 4670 km from the centre of the Earth, inside the Earth. (b) The prediction $GM/r^2$ is 0.9 percent less than the measured acceleration $4\pi^2 r/T^2$. The prediction $G(M + m)/r^2$ is 1.2 percent larger, 0.3 percent above the measured value. Most of the remaining difference comes from the pull of the Sun.
:::

## The inverse square from the data

The Moon test uses only two points: the ground and the Moon. Many laws can pass through two points. A better test uses many bodies that go around one centre at different distances. Jupiter has four large moons, found by Galileo in 1610. For each moon, @eq:moon-acceleration gives the acceleration toward Jupiter from the radius and the period of its orbit.

Suppose that the acceleration follows a power law, $a = C r^n$. Then $\log a = \log C + n \log r$, and on log-log axes the points lie on a straight line with the slope $n$. The inverse square law predicts $n = -2$. @fig:inverse-square-check shows the test. The four moons of Jupiter lie on a line with the slope $-2.000$. The apple and the Moon lie on a second line of slope $-2$, lower because the Earth has less mass than Jupiter.

::: figure fig:inverse-square-check {fig=m1-11-inverse-square-check width=0.9}
The acceleration toward the centre against the distance from the centre, on log-log axes. For the Earth, the line of slope $-2$ through the apple at the ground passes through the Moon. For Jupiter, the four moons of Galileo, with the radii and periods of their orbits fitted to the JPL Horizons positions of 2024 [@horizons2026], lie on a line with the fitted slope $-2.000$.
:::

You can also get this result from Kepler's third law, $T^2 \propto r^3$ for the orbits around one centre. Put $T^2 = k r^3$ into @eq:moon-acceleration: $a = 4\pi^2/(k r^2)$, so $a \propto 1/r^2$. Newton went this way too. Chapter 12 goes back the other way, from the law of gravitation to the three laws of Kepler, and for orbits that are not circles.

So the data show that the acceleration toward a body falls as $1/r^2$. They do not yet say what the force depends on. @sec:law-of-gravitation answers that question.

::: check chk:moon-test
1. A satellite moves on a circle of radius $2R_\oplus$ about the centre of the Earth. By the inverse square law, what is its acceleration in units of $g$?
2. Why does the Moon test use the period of \qty{27.3}{d} and not the time of \qty{29.5}{d} from one full Moon to the next?
3. The Moon falls \qty{4.9}{m} toward the Earth in each minute. Why does it not come closer to the Earth?
4. On a log-log graph of $a$ against $r$, the points of some moons lie on a line of slope $-3$. How does their acceleration depend on $r$?
:::
