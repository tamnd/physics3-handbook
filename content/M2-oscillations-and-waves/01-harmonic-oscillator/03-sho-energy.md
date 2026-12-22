---
title: Energy
---

Pull a block on a spring to one side and let it go. For an instant it is at rest, and then it moves faster and faster. The energy of this motion was in the stretched spring. In the middle the spring is relaxed, and all the energy is in the motion. At the next turning point the block is at rest again, and the spring has the energy back. This section computes the two stores, shows that their sum stays the same, and finds their means over a period.

## Kinetic and potential energy

By @eq:u-spring of M1 Chapter 6, the spring stores $U = \tfrac12 kx^2$. With @eq:sho-solution and @eq:sho-velocity,
$$ U = \tfrac12 kA^2\cos^2(\omega_0 t - \varphi) , \qquad K = \tfrac12 m\dot{x}^2 = \tfrac12 mA^2\omega_0^2\sin^2(\omega_0 t - \varphi) . $$
Since $m\omega_0^2 = k$, both have the factor $\tfrac12 kA^2$, and $\cos^2 u + \sin^2 u = 1$ gives
$$ E = K + U = \tfrac12 kA^2 . $$ {#eq:sho-energy}
The energy grows as the square of the amplitude. Twice the amplitude stores four times the energy.

::: derivation der:sho-energy-conservation (The energy of an oscillator is constant)
Let $x(t)$ be any solution of $m\ddot{x} = -kx$, and let $E = \tfrac12 m\dot{x}^2 + \tfrac12 kx^2$. Then
$$ \dot{E} = m\dot{x}\ddot{x} + kx\dot{x} = \dot{x}\,(m\ddot{x} + kx) = 0 . $$
So $E$ is constant along every motion. The proof does not use the form of the solution. It is the same step as in @der:sho-uniqueness, used for $x$ in place of $d$.
:::

::: lean der:sho-energy-conservation
Lean checks this derivation for any motion on a line that obeys the second law with the force $-kx$, for any real $m$ and $k$. It shows that $E(t) = E(0)$ at each time, and it does not use the form @eq:sho-solution of the motion. Lean also checks @der:sho-means. For $\omega_0 \ne 0$ and any $\varphi$, it shows that the mean of $\cos^2(\omega_0 t - \varphi)$ and the mean of $\sin^2(\omega_0 t - \varphi)$ over one period, from any $t_0$ to $t_0 + 2\pi/\omega_0$, are both $\tfrac12$. There Lean computes the integrals with the formulas of Mathlib for $\cos^2$ and $\sin^2$, and not with the shift of the curve.
:::

The proof also covers the hanging spring of @der:sho-hanging. There the potential energy is $\tfrac12 ky^2 + mgy$, the energy of the spring and the energy of gravity. Put $y = x - mg/k$ into it. The terms in $x$ to the first power cancel, and what is left is $\tfrac12 kx^2$ plus a constant. A constant in $U$ changes nothing, so the hanging body has the energy @eq:sho-energy with $x$ measured from its position of rest.

@fig:sho-energy-bars shows the two stores at eight moments of one period. The total does not change, but the shares do. @fig:sho-energy-time plots them against time. Each one swings between $0$ and $E$, at twice the frequency of the motion: the spring is full twice in each period, once at each turning point.

::: figure fig:sho-energy-bars {fig=m2-01-energy-bars width=1 interactive=sho-energy-bars}
Eight moments of one period of a block on a spring, an eighth of a period apart, with a bar of the kinetic energy $K$ and a bar of the potential energy $U$ under each. The dashed line is the total energy. On the site, the block moves and the two bars move with it.
:::

::: figure fig:sho-energy-time {fig=m2-01-energy-time width=0.9}
The kinetic energy, the potential energy and their sum against time, over two periods of the motion. The thin curve at the bottom is the position, for the timing.
:::

## The means over a period

The [mean]{.idx key="mean over a period"} of a quantity $g(t)$ over one period is
$$ \langle g \rangle = \frac{1}{T}\int_0^T g(t)\,\mathrm{d}t . $$
The means of $K$ and $U$ need the means of $\cos^2$ and $\sin^2$.

::: derivation der:sho-means (The mean of the square of a cosine)
Let $u = \omega_0 t - \varphi$. Over one period, $u$ runs over an interval of length $2\pi$. The function $\sin^2 u$ is $\cos^2 u$ moved by a quarter of a period, since $\sin u = \cos(u - \pi/2)$. A mean over a whole period does not change when the curve is moved in time, because the part that leaves the interval at one end comes back at the other end. So $\langle\cos^2 u\rangle = \langle\sin^2 u\rangle$. Their sum is $\langle\cos^2 u + \sin^2 u\rangle = \langle 1 \rangle = 1$. So
$$ \langle\cos^2(\omega_0 t - \varphi)\rangle = \langle\sin^2(\omega_0 t - \varphi)\rangle = \tfrac12 . $$
:::

So the mean kinetic energy equals the mean potential energy, and each is half the total:
$$ \langle K \rangle = \langle U \rangle = \tfrac12 E = \tfrac14 kA^2 . $$ {#eq:sho-mean-energy}
Thermal physics uses this result for the atoms of a solid, where each atom is a small oscillator. It is a property of the parabola. For a well with $U \propto x^4$, the bottom is flat and the walls are steep, so a body spends most of its time where $U$ is small. The same kind of calculation gives $\langle K \rangle = 2\langle U \rangle$. The equal shares of @eq:sho-mean-energy are one more mark of a linear force.

## The energy diagram

M1 Chapter 6 read the motion in a well from its [energy diagram]{.idx} (@der:small-oscillations and @fig:small-oscillation-parabola). For the oscillator the well is the parabola $U = \tfrac12 kx^2$, and the energy is a horizontal line at $\tfrac12 kA^2$ (@fig:sho-energy-well). The body can be only where the line is above the parabola, between the turning points $x = \pm A$. At each $x$, the gap between the line and the parabola is the kinetic energy. The ellipses of @fig:sho-phase-plane are the same idea in the phase plane: $\tfrac12 m\dot{x}^2 + \tfrac12 kx^2 = E$ is the equation of an ellipse, one for each value of $E$.

::: figure fig:sho-energy-well {fig=m2-01-energy-well width=0.8}
The potential energy of a spring against the position, and the total energy as a horizontal line. The body moves between the two points where the line meets the parabola. At the position $x$, the potential energy is the height of the parabola and the kinetic energy is the gap above it.
:::

::: example ex:sho-guitar (The energy of a plucked string)
The top [string of a guitar]{.idx key="guitar!string"} is steel, \qty{0.30}{mm} thick, with \qty{0.648}{m} between its fixed ends and the tension $F_\mathrm{T} = \qty{101}{N}$. A finger pulls its middle \qty{2.0}{mm} to one side and lets go. Treat the middle of the string as a body on a spring, and find the energy that the finger gives to the string.

*Solution.* Let the middle of a string of length $L$ be moved by $y$ to the side (@fig:sho-guitar). Each half of the string then makes a small angle $\theta$ with the line of the ends, with $\tan\theta = 2y/L$. Each half pulls on the middle with the tension $F_\mathrm{T}$ along itself, so the two pulls together have the part $2F_\mathrm{T}\sin\theta$ toward the line. For a small angle $\sin\theta \approx \tan\theta = 2y/L$, and the force is
$$ F = -\frac{4F_\mathrm{T}}{L}\,y . $$
This is a linear restoring force with $k = 4F_\mathrm{T}/L = 4 \times (\qty{101}{N})/(\qty{0.648}{m}) = \qty{623}{N/m}$. The energy is $\tfrac12 ky^2 = \tfrac12 (\qty{623}{N/m})(\qty{2.0e-3}{m})^2 = \qty{1.25e-3}{J}$.

*Check.* We kept the tension constant. The pull stretches the string by about $2y^2/L = 2(\qty{2.0e-3}{m})^2/(\qty{0.648}{m}) = \qty{12}{\mu m}$. Steel has a [Young's modulus]{.idx} of about \qty{200}{GPa}, so this stretch raises the tension of the wire by about \qty{0.3}{N}, 0.3 percent. The [lumped model]{.idx} also gives a rough frequency. The string has the mass \qty{0.36}{g}; if about half of it moves with the middle, $\omega_0 = \sqrt{k/(\qty{0.18}{g})}$ gives $f = \qty{296}{Hz}$. The string in fact sounds near \qty{330}{Hz}. A lumped model gets the size right and the number wrong by 10 percent. Chapter 8 treats the string as a wave and gets the exact value.
:::

::: figure fig:sho-guitar {fig=m2-01-guitar width=0.9}
A string with fixed ends, pulled at its middle by $y$ to the side. The two halves pull on the middle with the tension along each half; their parts along the line between the ends cancel, and their parts across that line add. The sideways scale is stretched for clarity.
:::

::: check chk:sho-energy
1. An oscillator has the energy \qty{0.40}{J} when its amplitude is \qty{5.0}{cm}. Find $k$. What is its energy at the amplitude \qty{10}{cm}?
2. At which positions are the kinetic and the potential energy equal?
3. The position of an oscillator repeats with the frequency $f$. With which frequency does its kinetic energy repeat?
:::
