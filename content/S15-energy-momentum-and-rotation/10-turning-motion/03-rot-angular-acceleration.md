---
title: Angular acceleration
---

Switch off a desk fan, and the blades do not stop at once. They slow down over several seconds and turn many more times before they come to rest. How many turns do they make? The equations of S14 for motion on a line give the answer, once each quantity is swapped for its turning twin.

## Speeding up and slowing down

A wheel that speeds up or slows down has a changing angular velocity. The **angular acceleration** $\alpha$, the Greek letter alpha, is the change of angular velocity divided by the time it takes [@urone2022, Section 10.1]:
$$ \alpha = \frac{\Delta\omega}{\Delta t} . $$ {#eq:rot-alpha}
Its unit is the radian per second per second, rad/s². Compare @eq:acc-definition, $a = \Delta v/\Delta t$, in @sec:acc-changing-velocity. A wheel that goes from \qty{2.0}{rad/s} to \qty{5.0}{rad/s} in \qty{1.5}{s} has $\alpha = \qty{2.0}{rad/s^2}$. Its angular velocity grows by \qty{2.0}{rad/s} in each second. A constant angular acceleration adds the same amount in every second, as a constant acceleration does for a velocity.

The sign of $\alpha$ follows the sign rule of @sec:rot-angular-velocity. When $\alpha$ has the same sign as $\omega$, the turn speeds up. When the signs differ, the turn slows down. A fan that turns counterclockwise has $\omega > 0$, so as it slows, $\alpha < 0$. A wheel that turns clockwise has $\omega < 0$. As it slows from $-\qty{10}{rad/s}$ to $-\qty{5}{rad/s}$, the change is $\Delta\omega = +\qty{5}{rad/s}$, so its angular acceleration is positive.

On a graph of $\omega$ against time, $\alpha$ is the slope. In the same way, the acceleration is the slope of a velocity-time graph, as @sec:acc-velocity-graphs showed. A constant angular acceleration gives a straight line, and a steeper line means a faster change. What makes a body speed up or slow down its turn? A net torque does, and Chapter 11 shows how much angular acceleration a given torque gives.

## Four equations for a steady change

When $\alpha$ stays constant, a turn follows the same rules as motion on a line with constant acceleration. @sec:acc-equations built four equations from two facts: the definition of the acceleration, and the straight velocity-time graph. Both facts hold here, with $\Delta\theta$ for $\Delta x$, $\omega$ for $v$ and $\alpha$ for $a$, @tbl:rot-twins. So the four equations carry over, each beside its partner from S14 [@ling2016, Section 10.2]:
$$ \omega = \omega_0 + \alpha t \qquad (v = v_0 + at) , $$ {#eq:rot-omega-t}
$$ \Delta\theta = \frac{1}{2}(\omega_0 + \omega)\,t \qquad \left(\Delta x = \frac{1}{2}(v_0 + v)\,t\right) , $$ {#eq:rot-theta-mean}
$$ \Delta\theta = \omega_0 t + \frac{1}{2}\alpha t^2 \qquad \left(\Delta x = v_0 t + \frac{1}{2}at^2\right) , $$ {#eq:rot-theta-t}
$$ \omega^2 = \omega_0^2 + 2\alpha\,\Delta\theta \qquad (v^2 = v_0^2 + 2a\,\Delta x) . $$ {#eq:rot-omega2}
The partners are @eq:acc-v, @eq:acc-x-mean, @eq:acc-x and @eq:acc-v2. Here $\omega_0$ is the angular velocity at the start, and $\omega$ is the angular velocity after the time $t$. The rule for the choice stays the same: use the equation that leaves out the quantity you neither know nor need. A turn has one thing that a line lacks: the body comes round again and again. The equations still hold, because an angular displacement keeps growing past one turn, as in @sec:rot-angle. Divide it by $2\pi$ to count the turns.

| motion on a line | turn about a fixed axis |
| --- | --- |
| displacement $\Delta x$, in m | angular displacement $\Delta\theta$, in rad |
| velocity $v$, in m/s | angular velocity $\omega$, in rad/s |
| acceleration $a$, in m/s² | angular acceleration $\alpha$, in rad/s² |
| time $t$, in s | time $t$, in s |

: Each quantity of motion on a line and its twin for a turn. The time is the same in both. {#tbl:rot-twins}

::: example ex:rot-fan (A fan that slows down)
A desk fan turns counterclockwise, seen from the front, at 1200 rpm. After it is switched off, it slows steadily and stops in \qty{8.0}{s}. Find its angular acceleration and the number of turns it makes before it stops.

Inputs: 1200 turns in \qty{60}{s}; $\omega = 0$ at $t = \qty{8.0}{s}$.

Estimate: 20 turns in each second is about \qty{125}{rad/s}, and the fan loses it in \qty{8}{s}, about \qty{16}{rad/s} in each second. On average it turns at half its start rate, 10 turns per second, so it makes about 80 turns.

*The start.* 1200 rpm is 1200 turns in \qty{60}{s}, so $f = \qty{20.0}{Hz}$. By @eq:rot-period, $\omega_0 = 2\pi f = \qty{125.7}{rad/s}$.

*The angular acceleration.* By @eq:rot-omega-t with $\omega = 0$,
$$ \alpha = \frac{\omega - \omega_0}{t} = \frac{0 - \qty{125.7}{rad/s}}{\qty{8.0}{s}} = -\qty{15.7}{rad/s^2} . $$
The minus sign shows that the fan slows a counterclockwise turn.

*The angle.* @eq:rot-theta-mean leaves out $\alpha$, so it needs no rounded value of it:
$$ \Delta\theta = \frac{1}{2}(\omega_0 + \omega)\,t = \frac{1}{2} \times (\qty{125.7}{rad/s} + 0) \times \qty{8.0}{s} = \qty{502.8}{rad} , $$
or \qty{503}{rad} to three figures. One turn is $2\pi$ rad, so the fan makes $502.8/2\pi = 80.0$ turns.

Units: $(\mathrm{rad/s})/\mathrm{s} = \mathrm{rad/s^2}$; $\mathrm{rad/s} \times \mathrm{s} = \mathrm{rad}$.

Check: @eq:rot-theta-t gives $\qty{125.7}{rad/s} \times \qty{8.0}{s} - \frac{1}{2} \times \qty{15.7}{rad/s^2} \times (\qty{8.0}{s})^2 = \qty{503}{rad}$ too. Without any slowing, the fan would turn \qty{1005}{rad} in \qty{8.0}{s}, twice as far. A steady stop from full speed takes half of that.
:::

::: figure fig:rot-slowdown {fig=s15-10-slowdown width=0.7 interactive=rot-slowdown}
The angular velocity of the fan of @ex:rot-fan against time, from 125.7 rad/s at the switch to zero at 8.0 s. Look at the steady slope, and at the shaded area under the line, which is the angle turned.
:::

The area under the line in @fig:rot-slowdown is a triangle, and its area is the angle turned. The fan makes 60 turns in the first \qty{4.0}{s} and only 20 in the last \qty{4.0}{s}, because it turns slowly near the end. In the moving version of the figure, you can set the start rate and the stopping time, and watch the slope and the area change.

## The tangential acceleration

Which point of a blade slows fastest? At each instant, a point at a distance $r$ from the axis has the speed $v = \omega r$, by @eq:rot-speed. When the angular velocity changes by $\Delta\omega$, its speed changes by $\Delta v = r\,\Delta\omega$. Divide by the time $\Delta t$, and the rate of change of the speed is
$$ a_t = \alpha r . $$ {#eq:rot-tangential}
This $a_t$ is the tangential acceleration of the point, along the tangent to its circle, @fig:rot-blade. Points far from the axis speed up or slow down the most. Every point of the blade shares one angular acceleration, as it shares one angular velocity. A point near the hub, \qty{0.05}{m} from the axis, has a quarter of the tangential acceleration of a point \qty{0.20}{m} out.

::: example ex:rot-blade (The tip of a blade)
A point on a blade of the fan of @ex:rot-fan is \qty{0.20}{m} from the axis. Find its tangential acceleration as the fan slows.

Inputs: $\alpha = -\qty{15.7}{rad/s^2}$; $r = \qty{0.20}{m}$.

Estimate: $16 \times 0.2$ is about 3, so the size is about \qty{3}{m/s^2}.

*The tangential acceleration.* By @eq:rot-tangential,
$$ a_t = \alpha r = -\qty{15.7}{rad/s^2} \times \qty{0.20}{m} = -\qty{3.14}{m/s^2} , $$
or \qty{3.1}{m/s^2} in size. The minus sign shows that it points against the motion of the point, which slows down.

Units: $\mathrm{rad/s^2} \times \mathrm{m} = \mathrm{m/s^2}$.

Check: the point starts at $v_0 = \omega_0 r = \qty{125.7}{rad/s} \times \qty{0.20}{m} = \qty{25.1}{m/s}$. It loses all of this speed in \qty{8.0}{s}, and $\qty{25.1}{m/s}/\qty{8.0}{s} = \qty{3.14}{m/s^2}$. A point at the axis, with $r = 0$, has no tangential acceleration.
:::

::: figure fig:rot-blade {fig=s15-10-blade width=0.5}
A blade of the fan seen from the front, as it slows. At a point 0.20 m from the axis, the velocity points along the tangent, and the tangential acceleration points the other way.
:::

The angle, the angular velocity and the angular acceleration now describe any turn about a fixed axis. Math 3.0 treats the slope of a graph in math3:S14, Chapter 2. Chapter 11 brings in the moment of inertia, which links a net torque to the angular acceleration it gives. At university level, M1 treats turning in Chapters 2 and 8.

::: check chk:rot-angular-acceleration
1. A wheel speeds up steadily from \qty{2.0}{rad/s} to \qty{8.0}{rad/s} in \qty{3.0}{s}. Find its angular acceleration.
2. Find the tangential acceleration of a point \qty{0.25}{m} from the axis of the wheel in question 1.
3. A disc starts from rest with an angular acceleration of \qty{4.0}{rad/s^2}. Find its angular velocity after \qty{5.0}{s} and the angle it turns in that time.
4. A wheel at \qty{30}{rad/s} slows steadily to rest while it turns through \qty{60}{rad}. Choose an equation, and find the angular acceleration.
5. Seen from the front, a wheel turns clockwise and speeds up. Give the signs of its angular velocity and its angular acceleration.
:::
