---
title: Angular momentum
---

Turn a bicycle upside down, spin its front wheel by hand and let go. The wheel keeps turning for a long time, and it slows only a little in each turn. To stop it quickly, you must press on the tyre with a firm hand. A small toy wheel that turns at the same rate stops with a gentle touch of a finger. Both wheels have the same angular velocity, so the angular velocity does not tell the whole story. What measures the amount of turn in a body?

## The momentum of a turn

In Chapter 6, the momentum $p = m v$ of a body, @eq:imp-momentum, measured how hard its motion is to stop. A large mass or a large speed gives a large momentum. A turn has the same two parts. The moment of inertia $I$ says how hard a body is to turn, and the angular velocity $\omega$ says how fast it turns. Their product is the **angular momentum** of a body that turns about a fixed axis [@urone2022, Section 10.5]:
$$ L = I\omega . $$ {#eq:amo-l}
Each factor takes the place of one factor in $p = m v$: $I$ takes the place of $m$, and $\omega$ takes the place of $v$.

The angular velocity is in rad/s, with the angle in radians (math3:S19, Chapter 6). A moment of inertia in $\mathrm{kg\,m^2}$ times an angular velocity in rad/s gives $\mathrm{kg\,m^2/s}$, the unit of angular momentum. The radian is a pure number, so it does not show in the unit. The bicycle wheel has most of its mass far out on the rim, so its $I$ is large. At the same $\omega$ as the toy wheel, it has a much larger $L$, and it is harder to stop.

Angular momentum has a sign, as the angular velocity has. Choose the side from which you look along the axis, and name it. Seen from that side, a counterclockwise turn has a positive $L$, and a clockwise turn has a negative $L$. Like a moment of inertia, an angular momentum belongs to a body and an axis together. Does a body need to turn to have angular momentum?

## One small body

Take a small body of mass $m$ that moves on a circle of radius $r$ about an axis, @fig:amo-point(a). Its moment of inertia is $I = m r^2$, @eq:moi-point, and its speed is $v = \omega r$, @eq:rot-speed. Its angular momentum is then
$$ L = I\omega = m r^2 \omega = m (\omega r) r = m v r . $$
This is the momentum $m v$ of the body times its distance $r$ from the axis. The velocity is along the circle, at right angles to the radius.

A small body has angular momentum about an axis even when it does not move on a circle. In @fig:amo-point(b), a puck slides in a straight line on smooth ice and passes a point $O$. Take an axis through $O$, at right angles to the ice. The distance from the axis to the line of motion is $r_\perp$, measured at right angles to that line. It is the lever arm of Chapter 9, @eq:trq-lever-arm, here for the momentum in place of a force. The angular momentum of a small body about the axis is
$$ L = m v r_\perp . $$ {#eq:amo-point}
On a circle, the velocity is at right angles to the radius, so $r_\perp = r$, and @eq:amo-point gives $m v r$ again.

::: figure fig:amo-point {fig=s15-12-point width=0.85}
A small body of mass $m$, seen from above. (a) On a circle about an axis, the velocity $v$ is at right angles to the radius $r$. (b) On a straight line past a point $O$, the lever arm $r_\perp$ runs from $O$ at right angles to the line. Look at the faint copy of the body: its $r$ has changed, but $r_\perp$ has not.
:::

Seen from above, the puck passes $O$ counterclockwise, so its $L$ about $O$ is positive. As the puck moves on, its distance $r$ from $O$ changes, but $r_\perp$ stays the same. No net force acts on the puck, so $m v$ stays the same too. So its angular momentum about $O$ is the same at every point of the line. A puck that moves straight at $O$ has $r_\perp = 0$ and no angular momentum about $O$. At university level, M1 Chapter 9 writes the angular momentum as a vector, from the position and the momentum of the body. That form gives the results of this section for a body that moves in any direction.

## A torque changes the angular momentum

In Chapter 6, a net force changed the momentum of a body: $F_\text{net} = \Delta p/\Delta t$, @eq:imp-newton. A turn follows the same rule, with the net torque in place of the net force [@ling2016, Chapter 11]:
$$ \tau_\text{net} = \frac{\Delta L}{\Delta t} . $$ {#eq:amo-torque}
Here $\Delta L$ is the final angular momentum minus the first one. A counterclockwise net torque makes $L$ grow, and a clockwise one makes it fall. A torque in N m acts for a time in s, and $\mathrm{N\,m\,s} = \mathrm{kg\,m^2/s}$, so the units agree.

For a body with a fixed moment of inertia, $\Delta L = I\,\Delta\omega$. With $\alpha = \Delta\omega/\Delta t$, @eq:rot-alpha, this gives
$$ \tau_\text{net} = \frac{I\,\Delta\omega}{\Delta t} = I\alpha , $$
the second law for turning of Chapter 11, @eq:moi-second-law. @eq:amo-torque says more, though. It also holds for a body that changes its shape, and so its $I$, while it turns. @sec:amo-conservation uses this.

With no net torque, $\Delta L = 0$, and $L$ stays the same. Why, then, does the bicycle wheel slow at all? The friction in its axle and the air give a small torque against the turn. A small torque changes a large $L$ only slowly. A hand on the tyre gives a large torque and stops the wheel in a short time.

::: example ex:amo-disc (A spinning disc and the torque that stops it)
A solid disc turns about an axle through its centre, @fig:amo-disc. Find its angular momentum. A steady brake then stops it. Find the net torque on the disc during the stop.

Inputs: a mass of \qty{2.0}{kg}; a radius of \qty{0.15}{m}; an angular velocity of \qty{30}{rad/s}, counterclockwise; a stop in \qty{3.0}{s}.

Estimate: $0.15^2$ is about 0.02, so $I \approx \frac{1}{2} \times 2 \times 0.02 = \qty{0.02}{kg m^2}$. Then $L \approx 0.02 \times 30 = \qty{0.6}{kg m^2/s}$.

*The angular momentum.* A solid disc has $I = \frac{1}{2} m r^2$ about its axle, @tbl:moi-shapes:
$$ I = \frac{1}{2} \times \qty{2.0}{kg} \times (\qty{0.15}{m})^2 = \qty{0.0225}{kg m^2} . $$
By @eq:amo-l,
$$ L = I\omega = \qty{0.0225}{kg m^2} \times \qty{30}{rad/s} = \qty{0.675}{kg m^2/s} , $$
or about \qty{0.68}{kg m^2/s}.

*The stop.* The final angular momentum is zero, so $\Delta L = 0 - \qty{0.675}{kg m^2/s}$. By @eq:amo-torque,
$$ \tau_\text{net} = \frac{\Delta L}{\Delta t} = \frac{-\qty{0.675}{kg m^2/s}}{\qty{3.0}{s}} = -\qty{0.225}{N m} , $$
or about $-\qty{0.23}{N m}$. The minus sign says that the torque is clockwise, against the turn.

Units: $\mathrm{kg\,m^2/s}$ divided by s gives $\mathrm{kg\,m^2/s^2}$. A newton is $\mathrm{kg\,m/s^2}$, so this is N m, the unit of a torque.

Check: by Chapter 11, $\alpha = (0 - \qty{30}{rad/s})/\qty{3.0}{s} = -\qty{10}{rad/s^2}$, and $I\alpha = \qty{0.0225}{kg m^2} \times (-\qty{10}{rad/s^2}) = -\qty{0.225}{N m}$, the same torque. A stop in half the time needs twice the torque. A disc at rest has $L = 0$ and needs no torque to stay at rest.
:::

::: figure fig:amo-disc {fig=s15-12-disc width=0.9}
The disc of @ex:amo-disc. (a) The disc turns counterclockwise about its axle. (b) Its angular momentum while a steady torque stops it. Look at the slope of the straight line: it is the net torque, the same at every moment of the stop.
:::

::: check chk:amo-angular-momentum
1. A wheel has a moment of inertia of \qty{0.40}{kg m^2} about its axle and turns at \qty{5.0}{rad/s}. Find its angular momentum.
2. A stone of \qty{0.10}{kg} on a string moves on a circle of radius \qty{0.80}{m} at \qty{4.0}{m/s}. Find its angular momentum about the centre in two ways: from $m v r$, and from $I\omega$.
3. A puck of \qty{0.50}{kg} slides at \qty{2.0}{m/s} on a straight line that passes \qty{0.30}{m} from a post. Find its angular momentum about the post, and say how it changes as the puck moves on.
4. A fan has a moment of inertia of \qty{0.010}{kg m^2}. Its motor brings it from rest to \qty{50}{rad/s} in \qty{2.0}{s}. Find the net torque on the fan, taken as steady.
5. A wheel with a moment of inertia of \qty{0.20}{kg m^2} turns clockwise, seen from the front, at \qty{3.0}{rad/s}. Find its angular momentum, with its sign.
:::
