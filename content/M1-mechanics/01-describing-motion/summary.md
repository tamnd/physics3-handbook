---
title: Summary
---

- **Position and displacement.** The position $x(t)$ of a particle is its coordinate on an axis with an origin and a positive direction, in a frame of reference. The displacement $\Delta x = x_2 - x_1$ does not depend on the origin. The distance travelled is the sum of the sizes of all the displacements, and it is never less than $\lvert \Delta x \rvert$. Unit: m.
- **Velocity.** The average velocity is $\bar v = \Delta x / \Delta t$, the slope of a secant of the $x$-$t$ graph. The velocity at an instant is the limit $v = \mathrm{d}x/\mathrm{d}t$, the slope of the tangent. Its sign gives the direction of motion; the speed is $\lvert v \rvert$. Unit: m/s.
- **Acceleration.** The acceleration is $a = \mathrm{d}v/\mathrm{d}t = \mathrm{d}^2x/\mathrm{d}t^2$, the slope of the tangent to the $v$-$t$ graph. The speed grows when $v$ and $a$ have the same sign, and it falls when they have opposite signs. Unit: $\mathrm{m/s^2}$.
- **Motion from acceleration.** $v(t) = v(0) + \int_0^t a\,\mathrm{d}t'$ and $x(t) = x(0) + \int_0^t v\,\mathrm{d}t'$. The displacement is the area under the $v$-$t$ graph, with the area below the axis taken as negative. A record of the acceleration cannot give the two starting values, so you must know them from another source.
- **Constant acceleration.** $v = v_0 + a t$, $x = x_0 + v_0 t + \tfrac12 a t^2$ and $v^2 = v_0^2 + 2a(x - x_0)$. They hold only while $a$ is constant.
- **Free fall.** With the $y$ axis up, $a_y = -g$ for every body, as long as the force of the air is small against the weight. Near the ground $g$ is between $9.78$ and $\qty{9.83}{m/s^2}$. A fall from rest through a height $h$ takes $\sqrt{2h/g}$ and ends at the speed $\sqrt{2gh}$. At the top of a throw, $v = 0$ and $a = -g$.
- **The opening pattern.** The gaps of @fig:opening-strobe grow by $g\,\Delta t^2 = \qty{2.45}{cm}$ in each flash interval, because the second difference of $d = \tfrac12 g t^2$ is $g$ (@sec:rate-of-change-of-velocity). Equal growth of the gaps means a constant acceleration.
- **Dimensions and estimates.** Each term of an equation has the same dimensions. Dimensions give the form of a result, such as $t = C\sqrt{h/g}$, but not the number $C$. An estimate uses round inputs that it states, and gives one or two significant figures.
- **Uncertainty.** A measured value has a standard uncertainty, given with one or two significant figures, as $g = 9.8 \pm 0.4\ \mathrm{m/s^2}$. For a product of powers the relative uncertainties add in squares, each multiplied by its power: for $g = 2H/t^2$, $\delta g/g = \sqrt{(\delta H/H)^2 + (2\,\delta t/t)^2}$.
- **Numbers from a sensor.** A derivative of sampled data makes the noise larger, as $1/\Delta t$ for a velocity and $1/\Delta t^2$ for an acceleration. The trapezoid rule integrates samples, and random noise partly cancels in the sum. A constant offset $\delta a$ gives a position error $\tfrac12\,\delta a\,t^2$ that grows without limit.
- **What a phone measures.** The accelerometer reads $R = g + a$ along an upward axis: $\qty{9.8}{m/s^2}$ at rest and zero in free fall. The acceleration is $a = R - R_0$, with $R_0$ the reading at rest. In a lift the accelerometer and the barometer give the same height when you set the velocity to zero at each stop.
- **Common mistakes.** The acceleration can point against the motion. A velocity of zero does not mean an acceleration of zero, and a negative acceleration does not mean slowing down. An $x$-$t$ graph is not a picture of the path. Two bodies at one place can have different speeds.

## Symbols

| Symbol | Meaning | Unit |
| --- | --- | --- |
| $x$, $y$ | position on an axis | m |
| $\Delta x$ | displacement | m |
| $t$, $\Delta t$ | time; interval of time or sample interval | s |
| $v$ | velocity (component on the axis) | m/s |
| $\bar v$ | average velocity | m/s |
| $\lvert v \rvert$ | speed | m/s |
| $a$ | acceleration (component on the axis) | $\mathrm{m/s^2}$ |
| $\bar a$ | average acceleration | $\mathrm{m/s^2}$ |
| $\dot x$, $\ddot x$ | $\mathrm{d}x/\mathrm{d}t$ and $\mathrm{d}^2x/\mathrm{d}t^2$ | m/s, $\mathrm{m/s^2}$ |
| $v_0$, $x_0$ | velocity and position at $t = 0$ | m/s, m |
| $g$ | acceleration of free fall (positive) | $\mathrm{m/s^2}$ |
| $h$, $H$ | height of a fall | m |
| $\sigma_x$ | standard deviation of a measured position | m |
| $\delta g$ | standard uncertainty of $g$ | $\mathrm{m/s^2}$ |
| $\delta a$ | offset of an acceleration sensor | $\mathrm{m/s^2}$ |
| $f$ | sample rate | Hz |
| $R$, $R_0$ | reading of a phone accelerometer; its value at rest | $\mathrm{m/s^2}$ |
