---
title: Velocity and acceleration vectors
---

A car goes around a bend and the needle of its speedometer does not move. Even so, you feel the door push you toward the inside of the bend: the car accelerates. In Chapter 1 the velocity was the derivative of $x(t)$, one number with a sign. In two and three dimensions we take the derivative of the position vector $\mathbf{r}(t)$, and the result is an arrow, which can change by turning. This section shows that the velocity points along the path. It also shows that the acceleration has two parts: one that changes the speed and one that turns the velocity.

## The derivative of a vector

The average velocity over a time $\Delta t$ is the displacement divided by the time, $\Delta\mathbf{r}/\Delta t$. It is a vector along the chord from $\mathbf{r}(t)$ to $\mathbf{r}(t + \Delta t)$. To find the velocity at one instant we make the time shorter and shorter, as in Chapter 1, and take the limit:

$$ \mathbf{v} = \dot{\mathbf{r}} = \lim_{\Delta t \to 0} \frac{\mathbf{r}(t + \Delta t) - \mathbf{r}(t)}{\Delta t}. $$ {#eq:velocity-vector}

The acceleration is the derivative of the velocity in the same way, $\mathbf{a} = \dot{\mathbf{v}} = \ddot{\mathbf{r}}$. A limit of arrows looks hard to compute, but the components do the work.

::: proposition prop:vector-derivative (The derivative of a vector, component by component)
Let $\mathbf{r}(t) = x(t)\,\hat{\mathbf{x}} + y(t)\,\hat{\mathbf{y}} + z(t)\,\hat{\mathbf{z}}$, where the unit vectors are fixed and $x$, $y$ and $z$ are differentiable functions of $t$. Then $\mathbf{r}$ is differentiable, and

$$ \dot{\mathbf{r}} = \dot{x}\,\hat{\mathbf{x}} + \dot{y}\,\hat{\mathbf{y}} + \dot{z}\,\hat{\mathbf{z}}. $$ {#eq:derivative-components}
:::

::: proof
The fraction in @eq:velocity-vector has the components $(x(t + \Delta t) - x(t))/\Delta t$ and the same for $y$ and $z$, because the unit vectors do not change. A vector tends to a limit when each of its components does, since the length of the difference is at most the sum of the sizes of the component differences. Each component fraction tends to the derivative $\dot{x}$, $\dot{y}$ or $\dot{z}$.
:::

::: lean prop:vector-derivative
Lean checks this proposition at one time $t$. If $x$, $y$ and $z$ have the derivatives $\dot x$, $\dot y$ and $\dot z$ at $t$, then $\mathbf{r}$ has the derivative of @eq:derivative-components at $t$. The three vectors need only be fixed. In Lean they can be any three fixed vectors of a real normed space, so they need not have length 1 or be at right angles.
:::

So $v_x = \dot{x}$, $v_y = \dot{y}$, $v_z = \dot{z}$, and in the same way $a_x = \dot{v}_x = \ddot{x}$ and so on. A motion in space is three motions on lines, one along each axis, and you can already handle each of them. The proposition needs fixed unit vectors. In @sec:circular-motion the unit vectors turn with the body, and their derivatives then add new terms.

## The velocity is tangent to the path

@fig:velocity-tangent shows the chord $\Delta\mathbf{r}$ for three values of $\Delta t$. As $\Delta t$ shrinks, the second point slides along the path toward the first, and the chord turns toward the [tangent]{.idx sub="to a path"} line. The velocity is therefore tangent to the path, and it points in the direction of motion. Its size is the speed. In a short time $\mathrm{d}t$ the body moves the distance $\mathrm{d}s$ along the path, and the chord and the arc have the same length to first order, so

$$ v = \lvert\mathbf{v}\rvert = \frac{\mathrm{d}s}{\mathrm{d}t}. $$ {#eq:speed-arc}

::: figure fig:velocity-tangent {fig=m1-02-velocity-tangent width=0.8}
The chords $\Delta\mathbf{r}$ from $\mathbf{r}(t)$ to $\mathbf{r}(t + \Delta t)$ for three shorter and shorter times. They turn toward the tangent, and their limit, divided by $\Delta t$, is the velocity $\mathbf{v}$, which lies along the tangent.
:::

## The acceleration along and across the path

On a line the acceleration changes the speed. On a curve it can also change the direction. The car that takes a bend at a steady $\qty{20}{m/s}$ has a velocity that turns, so it accelerates, although its speed is constant. To separate the two effects, write the velocity as its size times a unit vector $\hat{\mathbf{t}}$ along the tangent, $\mathbf{v} = v\,\hat{\mathbf{t}}$. The size can change, and the direction can change. For the second we need a measure of how sharply the path bends.

::: definition def:radius-of-curvature (Radius of curvature)
At a point of a smooth path, the circle that fits the path best has its centre on the inner side of the bend, on the normal to the path. The **radius of curvature** $\rho$ is the radius of this circle. When the direction of the tangent turns by a small angle $\mathrm{d}\psi$ over the arc length $\mathrm{d}s$, then $\rho = \mathrm{d}s/\mathrm{d}\psi$.
:::

A straight line has $\rho = \infty$, and a circle of radius $R$ has $\rho = R$ at every point. @fig:curvature-circle shows a path with a small radius of curvature where it bends sharply and a large one where it bends gently. In this chapter $\rho$ with no subscript is the radius of curvature, and $\rho_\text{air}$ in @sec:projectiles-in-air is the density of the air. From Chapter 4 on, $\rho$ is the density. The unit vector $\hat{\mathbf{n}}$ is the normal to the path, from the point toward the centre of the circle.

::: figure fig:curvature-circle {fig=m1-02-curvature-circle width=0.8}
The circle that fits the path best at two points. Where the path bends sharply the circle is small, $\rho_1 = 2$ units; where it bends gently the circle is large, $\rho_2 = 4.2$ units. Each centre lies on the inner side of the bend.
:::

::: proposition prop:tangent-normal-acceleration (The parts of the acceleration)
Let a body move on a smooth path at the speed $v(t)$, and let $\rho$ be the radius of curvature at its position. Then

$$ \mathbf{a} = \frac{\mathrm{d}v}{\mathrm{d}t}\,\hat{\mathbf{t}} + \frac{v^2}{\rho}\,\hat{\mathbf{n}}, \qquad a_\parallel = \frac{\mathrm{d}v}{\mathrm{d}t}, \qquad a_\perp = \frac{v^2}{\rho}. $$ {#eq:acceleration-parts}
:::

::: proof
Take the derivative of $\mathbf{v} = v\,\hat{\mathbf{t}}$ with the product rule: $\mathbf{a} = \dot{v}\,\hat{\mathbf{t}} + v\,\dot{\hat{\mathbf{t}}}$. The vector $\hat{\mathbf{t}}$ has length 1 at all times, so $\hat{\mathbf{t}} \cdot \hat{\mathbf{t}} = 1$. The derivative of this equation is $2\,\hat{\mathbf{t}} \cdot \dot{\hat{\mathbf{t}}} = 0$, so $\dot{\hat{\mathbf{t}}}$ is at right angles to $\hat{\mathbf{t}}$. It points toward the inner side of the bend, along $\hat{\mathbf{n}}$, because the tangent turns that way. In the time $\mathrm{d}t$ the tangent turns by $\mathrm{d}\psi = \mathrm{d}s/\rho = v\,\mathrm{d}t/\rho$, and a unit vector that turns by a small angle $\mathrm{d}\psi$ changes by an arrow of length $\mathrm{d}\psi$. So $\lvert\dot{\hat{\mathbf{t}}}\rvert = v/\rho$ and $v\,\dot{\hat{\mathbf{t}}} = (v^2/\rho)\,\hat{\mathbf{n}}$.
:::

::: lean prop:tangent-normal-acceleration
Lean checks the step of the product rule and the right angle. It takes a tangent $\hat{\mathbf{t}}$ of length 1 at all times, a speed $v$ with the derivative $\dot v$, and the turn of the tangent $\dot{\hat{\mathbf{t}}} = (v/\rho)\,\hat{\mathbf{n}}$. From these it shows @eq:acceleration-parts and $\hat{\mathbf{t}} \cdot \dot{\hat{\mathbf{t}}} = 0$. The turn of the tangent is an assumption in Lean; the proof above derives it from the radius of curvature.
:::

Each part has one effect. The part along the path, $a_\parallel$, changes the speed. It is positive when the body speeds up and negative when it slows down. The part across the path, $a_\perp$, turns the velocity. It is never negative, and it points toward the inner side of the bend. A body at constant speed on a curve has $a_\parallel = 0$ and $a_\perp = v^2/\rho > 0$: it accelerates. For a circle, $\rho$ is the radius, and @sec:circular-motion finds $a_\perp = v^2/r$ again in another way.

::: example ex:car-on-bend (A car that speeds up on a bend)
A car takes a bend with a radius of curvature of $\rho = \qty{80}{m}$. At one instant its speed is $v = \qty{20}{m/s}$, and it speeds up at $\qty{1.5}{m/s^2}$. Find its acceleration.

The part $a_\parallel$ along the path is the rate at which the car speeds up, $\qty{1.5}{m/s^2}$. The part $a_\perp$ across the path is $v^2/\rho = \qty{5.0}{m/s^2}$.

The two parts are at right angles, so $a = \sqrt{a_\parallel^2 + a_\perp^2}$, which is $\sqrt{(\qty{1.5}{m/s^2})^2 + (\qty{5.0}{m/s^2})^2} = \qty{5.2}{m/s^2}$. The acceleration points at $\arctan(5.0/1.5) = 73^\circ$ from the velocity, toward the inside of the bend, as in @fig:acceleration-split. Most of the acceleration turns the car; a small part speeds it up.
:::

::: figure fig:acceleration-split {fig=m1-02-acceleration-split width=0.6}
The car of @ex:car-on-bend. The acceleration $\mathbf{a}$ splits into $a_\parallel$ along the velocity and $a_\perp$ toward the centre of curvature, at a distance $\rho$. The arrows of the acceleration are to scale.
:::

## A path in space

::: example ex:helix-ramp (A car on a spiral ramp)
A car drives up the spiral ramp of a car park at a steady rate. Its position is

$$ \mathbf{r}(t) = R\cos(\omega t)\,\hat{\mathbf{x}} + R\sin(\omega t)\,\hat{\mathbf{y}} + ct\,\hat{\mathbf{z}}, $$

with $R = \qty{12}{m}$, one turn in $\qty{20}{s}$ so that $\omega = 2\pi/(\qty{20}{s}) = \qty{0.314}{rad/s}$, and a rise of $\qty{3.0}{m}$ for each turn, so that $c = \qty{0.15}{m/s}$. Find the velocity, the speed, the acceleration and the radius of curvature.

By @prop:vector-derivative, take each component in turn, with the chain rule:

$$ \mathbf{v} = -R\omega\sin(\omega t)\,\hat{\mathbf{x}} + R\omega\cos(\omega t)\,\hat{\mathbf{y}} + c\,\hat{\mathbf{z}}, \qquad \mathbf{a} = -R\omega^2\cos(\omega t)\,\hat{\mathbf{x}} - R\omega^2\sin(\omega t)\,\hat{\mathbf{y}}. $$

The speed is $v = \sqrt{R^2\omega^2 + c^2} = \qty{3.77}{m/s}$, the same at all times. The acceleration is horizontal and points to the axis of the ramp. Its size is $R\omega^2 = \qty{1.18}{m/s^2}$. The speed is constant, so $a_\parallel = 0$ and all of $\mathbf{a}$ is $a_\perp$. Then @eq:acceleration-parts gives $\rho = v^2/a = (R^2\omega^2 + c^2)/(R\omega^2) = \qty{12.02}{m}$.

The path bends a little less than the circle of radius $\qty{12}{m}$ below it, because the car also climbs. @fig:helix-ramp shows the two vectors.
:::

::: figure fig:helix-ramp {fig=m1-02-helix-ramp width=0.5}
The spiral ramp of @ex:helix-ramp. The velocity $\mathbf{v}$ lies along the helix. The acceleration $\mathbf{a}$ is horizontal and points to the axis, at the distance $R$.
:::

::: pitfall
The velocity is along the path; the acceleration in general is not. Do not draw $\mathbf{a}$ along the path out of habit. On a curve $\mathbf{a}$ always has a part toward the inner side of the bend, and only $a_\parallel$ lies along the path.
:::

::: check chk:velocity-and-acceleration-vectors
1. A body has $\mathbf{r}(t) = (3.0\,t)\,\hat{\mathbf{x}} + (12\,t - 4.9\,t^2)\,\hat{\mathbf{y}}$ in metres, with $t$ in seconds. Find $\mathbf{v}$ and $\mathbf{a}$ at $t = \qty{1.0}{s}$.
2. A cyclist rides at a steady $\qty{8.0}{m/s}$ on a curve of radius of curvature $\qty{20}{m}$. Find $a_\parallel$ and $a_\perp$.
3. A train brakes on a straight track. Which of $a_\parallel$ and $a_\perp$ is zero, and what is the sign of the other?
:::
