---
title: Rapidity and the accelerating rocket
---

Speeds do not add, yet two boosts along a line make one boost. Turns in a plane behave in a similar way. The slopes of two turns do not add, but their angles do. Is there an angle of a boost, a number that adds when boosts follow each other? This section finds it, and uses it to follow a rocket that speeds up for a year.

## A quantity that adds

Take two boosts along one line, at $\beta_1 c$ and $\beta_2 c$, which make the boost $\beta c$ of @eq:lrt-two-boosts. We look for a function of $\beta$ whose values add. The factors of @eq:lrt-add-limit point to one. They give $1 - \beta$ and, with the signs changed, $1 + \beta$. Divide the two:

$$
\frac{1 + \beta}{1 - \beta} = \frac{1 + \beta_1}{1 - \beta_1} \times \frac{1 + \beta_2}{1 - \beta_2} .
$$

The denominators $1 + \beta_1\beta_2$ cancel, and the ratio of the combined boost is the product of the ratios of the two. A logarithm turns a product into a sum.

::: definition def:lrt-rapidity (Rapidity)
The **rapidity** of a boost at the speed $\beta c$ is

$$
\phi = \frac12 \ln\frac{1 + \beta}{1 - \beta} = \operatorname{artanh}\beta .
$$ {#eq:lrt-rapidity}

Its sign is the sign of $\beta$, and it has no unit.
:::

The function $\operatorname{artanh}$ is the inverse of the hyperbolic tangent of math3:N1, $\tanh\phi = (e^\phi - e^{-\phi})/(e^\phi + e^{-\phi})$. Solve @eq:lrt-rapidity for $\beta$ to check it: $e^{2\phi}(1 - \beta) = 1 + \beta$ gives $\beta = (e^{2\phi} - 1)/(e^{2\phi} + 1) = \tanh\phi$.

::: derivation der:lrt-rapidity-sum (Rapidities add)
Take half the logarithm of both sides of the ratio above. The left side is the rapidity $\phi$ of the combined boost. The right side is a sum, by @eq:lrt-rapidity:

$$
\phi = \phi_1 + \phi_2 .
$$ {#eq:lrt-rapidity-sum}
:::

The rule extends to any number of boosts along one line. Add their rapidities, and the speed of the result is the hyperbolic tangent of the sum. The order does not matter.

## Rapidity and the speed

At small speeds the rapidity is close to the speed in units of $c$. The series of the logarithm gives $\phi = \beta + \beta^3/3 + \dots$, so at $0.1c$ the rapidity is $0.1003$. Adding rapidities is then adding speeds, and the Galilean rule comes back.

At large speeds the two part ways (@fig:lrt-rapidity). The rapidity is 0.549 at $0.5c$, 1.472 at $0.9c$, 2.647 at $0.99c$ and 3.800 at $0.999c$. It grows without bound as $\beta$ nears 1. Each boost adds a fixed amount of rapidity, but the speed creeps toward $c$ and never reaches it.

The Lorentz factor has a simple form in the rapidity. Since $1 - \tanh^2\phi = 1/\cosh^2\phi$, with $\cosh\phi = (e^\phi + e^{-\phi})/2$,

$$
\gamma = \cosh\phi , \qquad \beta\gamma = \sinh\phi .
$$

The matrix of @eq:lrt-matrix becomes

$$
\Lambda = \begin{pmatrix} \cosh\phi & -\sinh\phi \\ -\sinh\phi & \cosh\phi \end{pmatrix} .
$$

It looks like the matrix of a turn by an angle, with hyperbolic functions in place of the cosine and the sine. Two turns in a plane add their angles. Two boosts along one line add their rapidities, and the formulas for $\cosh(\phi_1 + \phi_2)$ and $\sinh(\phi_1 + \phi_2)$ give the product of @der:lrt-two-boosts in one line.

The factors of the light rays in @eq:lrt-light-rays are exponentials of the rapidity: $\gamma(1 - \beta) = \cosh\phi - \sinh\phi = e^{-\phi}$ and $\gamma(1 + \beta) = e^{\phi}$. At $0.6c$ they are 0.5 and 2, so the rapidity of $0.6c$ is $\ln 2 = 0.693$.

::: example ex:lrt-three-boosts (Three boosts of half the speed of light)
*Problem.* A frame moves at $0.5c$ along $S$, a second frame at $0.5c$ along the first, and a third frame at $0.5c$ along the second. How fast does the third frame move along $S$?

*Solution.* Each boost has the rapidity $\phi_1 = \tfrac12 \ln 3 = 0.5493$, by @eq:lrt-rapidity. By @eq:lrt-rapidity-sum the three make $\phi = 3 \times 0.5493 = 1.648$. Then $e^{2\phi} = 27$, and

$$
\beta = \frac{e^{2\phi} - 1}{e^{2\phi} + 1} = \frac{26}{28} = 0.9286 .
$$

The third frame moves at $0.929c$. The Galilean rule would give $1.5c$.

*Check.* Two boosts of $0.5c$ make $0.8c$ (@ex:lrt-two-halves). One more gives $(0.8 + 0.5)/(1 + 0.4) = 1.3/1.4 = 0.9286$ by @eq:lrt-two-boosts.
:::

::: figure fig:lrt-rapidity {fig=r1-04-rapidity width=1 interactive=lrt-rapidity}
Rapidity and speed. (a) The rapidity $\phi$ against the speed $\beta$. Near zero the curve follows the line $\phi = \beta$ (dashed); near $\beta = 1$ it grows without bound. (b) The speed after $N$ boosts of $0.5c$ each. The rapidities add, and the speed nears $c$ but never reaches it. The Galilean sum (dashed) passes $c$ after two boosts.
:::

## A rocket with a constant acceleration

A crew wants to feel its normal weight for the whole trip. An accelerometer on board must then read $g = \qty{9.81}{m/s^2}$ at every moment. Such a reading is the proper acceleration of M1, Chapter 13 (@sec:linear-acceleration). It is the acceleration in the inertial frame in which the rocket is at rest at that moment. In the frame of the Earth the acceleration cannot stay at $g$, since the speed must stay below $c$. Rapidity gives the motion in a few lines (@fig:lrt-rocket).

::: derivation der:lrt-rocket (The rocket with a constant proper acceleration)
Let the rocket start from rest at the origin of $S$ at the time zero. Let $g$ be its proper acceleration, now any constant, and $\tau$ the time of its own clock. Take a frame in which the rocket is at rest at the time $\tau$. In the next short interval $d\tau$ the rocket gains the speed $g\,d\tau$ in that frame. This speed is small, so its rapidity is $g\,d\tau/c$.

The frames line up along one line, so rapidities add, by @eq:lrt-rapidity-sum. Each interval $d\tau$ adds $g\,d\tau/c$, and the rapidity of the rocket in $S$ grows at a constant rate:

$$
\phi = \frac{g\tau}{c} .
$$

Its speed and its Lorentz factor follow from the hyperbolic functions:

$$
\beta = \tanh\frac{g\tau}{c} , \qquad \gamma = \cosh\frac{g\tau}{c} .
$$

The clock of the rocket runs at the rate of a clock with the speed of that moment, so $dt = \gamma\,d\tau$ in $S$. The distance in $S$ grows by $dx = v\,dt = c\beta\gamma\,d\tau = c\sinh(g\tau/c)\,d\tau$. The derivative of $\sinh$ is $\cosh$, and the derivative of $\cosh$ is $\sinh$, so the integrals from zero are

$$
t = \frac{c}{g}\sinh\frac{g\tau}{c} , \qquad x = \frac{c^2}{g}\left(\cosh\frac{g\tau}{c} - 1\right) .
$$ {#eq:lrt-rocket}
:::

The step $dt = \gamma\,d\tau$ uses the clock hypothesis of @mis:tdl-acceleration: the rate of a clock depends on its speed, not on its acceleration. The muons of @sec:tdl-storage-ring test it at $10^{18}\,g$.

Since $\cosh^2 - \sinh^2 = 1$, the two lines of @eq:lrt-rocket give $(x + c^2/g)^2 - c^2t^2 = c^4/g^2$. The path is a hyperbola in the plane of $x$ and $ct$, and the motion is called hyperbolic motion. At large times the path nears the line $x = ct - c^2/g$. It runs parallel to a ray of light but stays behind it.

::: example ex:lrt-rocket-year (A year at the acceleration $g$)
*Problem.* A rocket starts from rest and keeps the proper acceleration $g = \qty{9.81}{m/s^2}$ for one year of its own clock. Find its speed, the time on the Earth and the distance from the Earth at the end.

*Solution.* The time $c/g = 2.998 \times 10^8/9.81 = \qty{3.056e7}{s}$ is 0.9684 year. The year of the crew is \qty{3.1558e7}{s}, so $g\tau/c = 3.1558/3.0561 = 1.0326$. By @der:lrt-rocket the speed is $\beta = \tanh 1.0326 = 0.775$, and $\gamma = \cosh 1.0326 = 1.582$. By @eq:lrt-rocket the Earth time is $t = 0.9684 \times \sinh 1.0326 = 0.9684 \times 1.2262 = 1.187$ years. The distance $c^2/g$ is $c$ times 0.9684 year, 0.9684 light year. So $x = 0.9684 \times (1.5822 - 1) = 0.564$ light year.

*Check.* The rule of Newton gives the speed $g\tau = 9.81 \times 3.156 \times 10^7 = \qty{3.096e8}{m/s}$, more than $c$. The year of the crew is shorter than the 1.19 years of the Earth, as time dilation demands.
:::

::: figure fig:lrt-rocket {fig=r1-04-rocket width=1}
A rocket with the proper acceleration $g$, for two years of its own clock. (a) Its path in the frame of the Earth, with $ct$ and $x$ in light years. It nears the line of a ray of light (dashed) that left $0.968$ light year behind the start. (b) Its speed against its own time, in years. The rule of Newton (dashed) passes $c$ before the end of the first year.
:::

::: check chk:lrt-rapidity
1. Find the rapidity of $0.8c$ in the form $\ln$ of a whole number.
2. Two boosts along one line have the rapidity 1 each. How fast is the combined boost?
3. Why is the rapidity of $0.01c$ almost exactly 0.01?
4. Find the speed of the rocket of @ex:lrt-rocket-year after half a year of its own clock.
:::
