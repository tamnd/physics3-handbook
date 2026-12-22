---
title: Uniform circular motion
---

The basket of a salad spinner turns at a steady rate, so a leaf at its rim keeps the same speed. Even so, its acceleration can be many times that of a falling stone, because the direction of its velocity changes all the time. The same holds for a point on a turning wheel, and nearly so for the Moon on its orbit. @sec:velocity-and-acceleration-vectors found this acceleration as $a_\perp = v^2/\rho$. This section finds it again from the circle itself, with coordinates that suit the circle. Then it lets the speed change.

## Plane polar coordinates {#sec:polar-coordinates}

When a body moves on a circle, $x$ and $y$ both change, but the distance from the centre does not. Coordinates that use this distance make the work short. Put the origin at the centre of the circle and the $x$ and $y$ axes in its plane. A point $P$ of the plane has the distance $r = \lvert\mathbf{r}\rvert$ from the origin and the angle $\theta$ from the $x$ axis, measured counterclockwise. These are its [plane polar coordinates]{.idx}, and

$$ x = r\cos\theta, \qquad y = r\sin\theta. $$ {#eq:polar-to-cartesian}

At $P$ we use two unit vectors. The [radial unit vector]{.idx key="unit vector!radial"} $\hat{\mathbf{r}}$ points away from the origin. The [angular unit vector]{.idx key="unit vector!angular"} $\hat{\boldsymbol{\theta}}$ points in the direction in which $P$ moves when $\theta$ increases and $r$ stays the same. In components,

$$ \hat{\mathbf{r}} = \cos\theta\,\hat{\mathbf{x}} + \sin\theta\,\hat{\mathbf{y}}, \qquad \hat{\boldsymbol{\theta}} = -\sin\theta\,\hat{\mathbf{x}} + \cos\theta\,\hat{\mathbf{y}}. $$ {#eq:polar-unit-vectors}

Each has length 1, and their dot product is $-\cos\theta\sin\theta + \sin\theta\cos\theta = 0$, so they are perpendicular. The position vector is $\mathbf{r} = r\,\hat{\mathbf{r}}$, as in @fig:polar-unit-vectors.

::: figure fig:polar-unit-vectors {fig=m1-02-polar-unit-vectors width=0.6}
The plane polar coordinates $r$ and $\theta$ of a point $P$. At $P$ the unit vector $\hat{\mathbf{r}}$ points away from the origin and $\hat{\boldsymbol{\theta}}$ points toward larger $\theta$. The unit vectors $\hat{\mathbf{x}}$ and $\hat{\mathbf{y}}$ are the same at every point; $\hat{\mathbf{r}}$ and $\hat{\boldsymbol{\theta}}$ are not.
:::

## The unit vectors turn {#sec:turning-unit-vectors}

The vectors $\hat{\mathbf{x}}$ and $\hat{\mathbf{y}}$ are fixed. The vectors $\hat{\mathbf{r}}$ and $\hat{\boldsymbol{\theta}}$ depend on $\theta$, so they turn when a body moves round the origin. That is the price of the short coordinates: when we differentiate, the unit vectors have derivatives too.

::: proposition prop:polar-unit-derivatives (The derivatives of the polar unit vectors)
If the angle $\theta(t)$ of a moving point changes with time, then

$$ \frac{\mathrm{d}\hat{\mathbf{r}}}{\mathrm{d}t} = \dot{\theta}\,\hat{\boldsymbol{\theta}}, \qquad \frac{\mathrm{d}\hat{\boldsymbol{\theta}}}{\mathrm{d}t} = -\dot{\theta}\,\hat{\mathbf{r}}. $$ {#eq:polar-unit-derivatives}
:::

::: proof
Differentiate @eq:polar-unit-vectors component by component, as @prop:vector-derivative allows, with the chain rule. Then $\mathrm{d}\hat{\mathbf{r}}/\mathrm{d}t = \dot{\theta}\,(-\sin\theta\,\hat{\mathbf{x}} + \cos\theta\,\hat{\mathbf{y}}) = \dot{\theta}\,\hat{\boldsymbol{\theta}}$, and $\mathrm{d}\hat{\boldsymbol{\theta}}/\mathrm{d}t = \dot{\theta}\,(-\cos\theta\,\hat{\mathbf{x}} - \sin\theta\,\hat{\mathbf{y}}) = -\dot{\theta}\,\hat{\mathbf{r}}$.
:::

You can also see this result in a picture. A unit vector cannot change its length, so its change is perpendicular to it. In a short time $\mathrm{d}t$, the vector $\hat{\mathbf{r}}$ turns by the angle $\mathrm{d}\theta$, and its tip moves the distance $1 \times \mathrm{d}\theta$ in the direction of $\hat{\boldsymbol{\theta}}$. The vector $\hat{\boldsymbol{\theta}}$ turns by the same angle, and its tip moves toward $-\hat{\mathbf{r}}$. @fig:unit-vector-derivative shows the two unit vectors at four places on a circle.

::: figure fig:unit-vector-derivative {fig=m1-02-unit-vector-derivative interactive=unit-vector-derivative width=0.75}
A body moves counterclockwise on a circle at constant speed. At four places the figure shows $\hat{\mathbf{r}}$ and $\hat{\boldsymbol{\theta}}$ (grey), the velocity $\mathbf{v}$ along $\hat{\boldsymbol{\theta}}$, and the acceleration $\mathbf{a}$ along $-\hat{\mathbf{r}}$. All four vectors turn with the body. In the online book you move the body round the circle.
:::

With @eq:polar-unit-derivatives, the velocity of any motion in a plane follows from $\mathbf{r} = r\,\hat{\mathbf{r}}$ and the product rule:

$$ \mathbf{v} = \dot{r}\,\hat{\mathbf{r}} + r\dot{\theta}\,\hat{\boldsymbol{\theta}}. $$ {#eq:velocity-polar}

The first part changes the distance from the origin, and the second part turns the position about the origin. Chapter 12 uses this formula for the orbits of the planets, and @exr:polar-acceleration finds the acceleration in the same way.

## Uniform circular motion {#sec:uniform-circular-motion}

::: definition def:uniform-circular-motion (Uniform circular motion)
**Uniform circular motion** is the motion of a body on a circle at constant speed.
:::

::: definition def:angular-velocity (Angular velocity)
A body moves on a circle about an axis, and $\theta$ is its angle about the axis. Its **angular velocity** is $\omega = \dot{\theta}$, in radians per second. The angular velocity vector $\boldsymbol{\omega}$ has the size $\lvert\dot{\theta}\rvert$ and points along the axis. Its direction follows the right-hand rule: when the fingers of your right hand curl in the direction of the motion, your thumb points along $\boldsymbol{\omega}$.
:::

For a counterclockwise motion in the $xy$ plane, $\boldsymbol{\omega} = \omega\,\hat{\mathbf{z}}$. In uniform circular motion $\omega$ is constant, and $\theta = \theta_0 + \omega t$. The body goes round once in the [period]{.idx} $T = 2\pi/\omega$. The number of turns per second is the [frequency]{.idx} $f = 1/T = \omega/(2\pi)$, in hertz (Hz). On a circle of radius $r$, the distance $r$ is constant, so @eq:velocity-polar gives $\mathbf{v} = r\omega\,\hat{\boldsymbol{\theta}}$ and the speed $v = \omega r$ that you met at school. In vector form $\mathbf{v} = \boldsymbol{\omega} \times \mathbf{r}$, when the origin is the centre of the circle.

::: derivation der:centripetal-acceleration (The acceleration of uniform circular motion)
A body moves on a circle of radius $r$ about the origin with constant $\omega$. Its velocity is $\mathbf{v} = r\omega\,\hat{\boldsymbol{\theta}}$, where $r$ and $\omega$ are constant. By @eq:polar-unit-derivatives, $\mathbf{a} = r\omega\,\mathrm{d}\hat{\boldsymbol{\theta}}/\mathrm{d}t = -r\omega^2\,\hat{\mathbf{r}}$. With $\mathbf{r} = r\,\hat{\mathbf{r}}$ and $v = \omega r$, this is

$$ \mathbf{a} = -\omega^2\,\mathbf{r}, \qquad a = \omega^2 r = \frac{v^2}{r}. $$ {#eq:centripetal-acceleration}
:::

::: definition def:centripetal-acceleration (Centripetal acceleration)
The acceleration $-\omega^2\,\mathbf{r}$ of uniform circular motion is the **centripetal acceleration**. It points from the body to the centre of the circle, and its size is $v^2/r$.
:::

The word comes from the Latin for "seeking the centre". The result agrees with @eq:acceleration-parts: the speed is constant, so $a_\parallel = 0$, and a circle of radius $r$ has the radius of curvature $\rho = r$ at every point, so $a_\perp = v^2/r$.

## The velocity triangle {#sec:velocity-triangle}

You can also find $v^2/r$ with no unit vectors. In a short time $\Delta t$ the body turns by the angle $\Delta\theta = \omega\,\Delta t$ about the centre. Its velocity has the constant length $v$ and stays perpendicular to the radius, so it also turns by $\Delta\theta$. Put the two velocities tail to tail, as in @fig:circular-velocity-triangle. They make an isosceles triangle with the angle $\Delta\theta$ between its two equal sides, so the change of velocity has the size $\lvert\Delta\mathbf{v}\rvert = 2v\sin(\Delta\theta/2)$. For small $\Delta\theta$ this is $v\,\Delta\theta$. Then

$$ a = \lim_{\Delta t \to 0}\frac{\lvert\Delta\mathbf{v}\rvert}{\Delta t} = v\,\frac{\mathrm{d}\theta}{\mathrm{d}t} = v\omega = \frac{v^2}{r}. $$ {#eq:velocity-triangle}

As $\Delta t \to 0$, the base of the triangle becomes perpendicular to the velocity, and $\Delta\mathbf{v}$ points to the centre. [Huygens]{.idx} and Newton found $v^2/r$ in the seventeenth century with arguments from the geometry of the circle (see the notes).

::: figure fig:circular-velocity-triangle {fig=m1-02-circular-velocity-triangle width=0.9}
Left: a body on a circle at two times, $\Delta t$ apart, with the velocities $\mathbf{v}_1$ and $\mathbf{v}_2$ of the same length. Right: the two velocities tail to tail. The angle between them is $\Delta\theta$, the same as the angle at the centre, and $\Delta\mathbf{v}$ points to the centre of the circle.
:::

::: example ex:salad-spinner-rim (The rim of a salad spinner)
The basket of a salad spinner has a radius of $r = \qty{0.11}{m}$ and turns 10 times per second, $f = \qty{10}{Hz}$. Find the speed and the acceleration of a lettuce leaf at the rim.

The angular velocity is $\omega = 2\pi f = \qty{62.83}{rad/s}$. The speed is $v = \omega r = \qty{6.91}{m/s}$. The acceleration is $a = \omega^2 r = \qty{434}{m/s^2}$, about 44 times $g$. It points to the axis of the basket. The water drops on the leaf need this acceleration to stay on their circle, and the leaf cannot give it to them, so they fly off. Chapter 3 says why. @lab:salad-spinner measures $a$ against $\omega$ with a phone in the basket.
:::

::: example ex:moon-acceleration (The acceleration of the Moon)
The Moon moves round the Earth on a nearly circular orbit of radius $r = \qty{3.844e8}{m}$, and it goes round once in 27.3217 days [@williams2024]. Find its acceleration.

The period is $T = 27.3217 \times \qty{86400}{s} = \qty{2.3606e6}{s}$, so $\omega = 2\pi/T = \qty{2.6617e-6}{rad/s}$. Then $a = \omega^2 r = \qty{2.723e-3}{m/s^2}$. This is $g/3602$. The Moon is about 60 Earth radii away, and $60^2 = 3600$. Chapter 11 shows that this is not a coincidence.
:::

## Circular motion with changing speed {#sec:changing-speed}

A car that brakes on a roundabout stays on its circle, but its motion is no longer uniform. Let the body stay on the circle of radius $r$, and let its speed change. It moves counterclockwise, so $\dot{\theta} > 0$ and $v = r\dot{\theta}$. Differentiate $\mathbf{v} = r\dot{\theta}\,\hat{\boldsymbol{\theta}}$ with the product rule and @eq:polar-unit-derivatives:

$$ \mathbf{a} = r\ddot{\theta}\,\hat{\boldsymbol{\theta}} - r\dot{\theta}^2\,\hat{\mathbf{r}} = \frac{\mathrm{d}v}{\mathrm{d}t}\,\hat{\boldsymbol{\theta}} - \frac{v^2}{r}\,\hat{\mathbf{r}}. $$ {#eq:circular-acceleration}

The part along $\hat{\boldsymbol{\theta}}$, the direction of motion, changes the speed. The part along $-\hat{\mathbf{r}}$ turns the velocity. These are $a_\parallel$ and $a_\perp$ of @eq:acceleration-parts, with $\hat{\mathbf{t}} = \hat{\boldsymbol{\theta}}$, $\hat{\mathbf{n}} = -\hat{\mathbf{r}}$ and $\rho = r$. When the speed changes, the acceleration no longer points to the centre, as @fig:circular-changing-speed shows.

::: figure fig:circular-changing-speed {fig=m1-02-circular-changing-speed width=0.6}
A body speeds up on a circle of radius $\qty{20}{m}$. At $\qty{10}{m/s}$, with $\mathrm{d}v/\mathrm{d}t = \qty{3.0}{m/s^2}$, the acceleration has the part $\qty{5.0}{m/s^2}$ toward the centre and the part $\qty{3.0}{m/s^2}$ along the motion. Its size is $\qty{5.8}{m/s^2}$, at 31° ahead of the radius. The arrows are to scale.
:::

::: pitfall
"Uniform" means that the speed is constant, not the velocity. A body in uniform circular motion accelerates at every instant, toward the centre. Only a body at rest or in motion on a line at constant speed has $\mathbf{a} = 0$.
:::

::: check chk:circular-motion
1. A wheel turns at 3.0 turns per second. Find $\omega$ and $T$.
2. Two points of a turning disc are at $\qty{5}{cm}$ and $\qty{10}{cm}$ from its axis. Compare their speeds and their accelerations.
3. A car goes round a roundabout counterclockwise and slows down. Draw the directions of $\hat{\mathbf{r}}$, $\hat{\boldsymbol{\theta}}$, $\mathbf{v}$ and $\mathbf{a}$.
:::
