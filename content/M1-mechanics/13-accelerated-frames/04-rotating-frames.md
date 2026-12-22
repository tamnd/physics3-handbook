---
title: Rotating frames
---

The ground under your feet turns. The Earth makes one turn relative to the stars in a sidereal day of 86164 s, so it turns at $\Omega = 2\pi/\qty{86164}{s} = \qty{7.292e-5}{rad/s}$. A [merry-go-round]{.idx}, a turntable and the drum of a washing machine turn much faster. Whoever measures from such a frame turns with it, and so do the instruments. In Section 13.1 the frame accelerated in a line and its axes kept their directions. Now the axes turn, so the rule for a derivative changes. This section finds the new rule, and from it the equation of motion.

## The derivative in a turning frame {#sec:rotating-derivative}

::: definition def:rotating-frame (Rotating frame)
A **rotating frame** $S'$ has the same origin as an inertial frame $S$, and its axes turn relative to the axes of $S$ with the angular velocity $\boldsymbol{\Omega}$. The vector $\boldsymbol{\Omega}$ points along the axis of the turn, by the right-hand rule, and its size $\Omega$ is the rate of the turn in radians per second.
:::

Observers in $S$ and in $S'$ agree on a vector at one instant: an arrow is the same arrow in both frames. They disagree on how fast it changes. An arrow that is fixed in $S'$ does not change in $S'$, but it turns with $S'$ when seen from $S$. Chapter 2 found how fast a turning arrow changes. @fig:rotating-vector-derivative shows the result for an arrow $\mathbf{Q}$ fixed in $S'$, at the angle $\alpha$ from the axis. Its tip moves on a circle of radius $Q\sin\alpha$ around the axis. In the time $\mathrm{d}t$ the tip moves by $\Omega\,Q\sin\alpha\,\mathrm{d}t$, at right angles to both $\boldsymbol{\Omega}$ and $\mathbf{Q}$. That is the vector $\boldsymbol{\Omega} \times \mathbf{Q}\,\mathrm{d}t$ (math3:A1, Chapter 1). So an arrow fixed in $S'$ changes in $S$ at the rate $\boldsymbol{\Omega} \times \mathbf{Q}$.

::: figure fig:rotating-vector-derivative {fig=m1-13-rotating-vector-derivative width=0.55}
An arrow $\mathbf{Q}$ fixed in a frame that turns with the angular velocity $\boldsymbol{\Omega}$. Its tip moves on a circle of radius $Q\sin\alpha$ around the axis. In the time $\mathrm{d}t$ the arrow changes by $\boldsymbol{\Omega} \times \mathbf{Q}\,\mathrm{d}t$, along the circle.
:::

::: derivation der:rotating-derivative (The derivative of a vector in a rotating frame)
Let $\mathbf{e}'_1$, $\mathbf{e}'_2$ and $\mathbf{e}'_3$ be the unit vectors along the axes of $S'$. Each is fixed in $S'$, so by @fig:rotating-vector-derivative it changes in $S$ at the rate
$$ \left(\frac{\mathrm{d}\mathbf{e}'_i}{\mathrm{d}t}\right)_S = \boldsymbol{\Omega} \times \mathbf{e}'_i. $$
Write any vector with its components in $S'$: $\mathbf{Q} = Q'_1\mathbf{e}'_1 + Q'_2\mathbf{e}'_2 + Q'_3\mathbf{e}'_3$. An observer in $S'$ sees only the components change, so
$$ \left(\frac{\mathrm{d}\mathbf{Q}}{\mathrm{d}t}\right)_{S'} = \dot Q'_1\mathbf{e}'_1 + \dot Q'_2\mathbf{e}'_2 + \dot Q'_3\mathbf{e}'_3. $$
An observer in $S$ sees the components and the unit vectors change. The product rule gives
$$ \left(\frac{\mathrm{d}\mathbf{Q}}{\mathrm{d}t}\right)_S = \sum_i \dot Q'_i\,\mathbf{e}'_i + \sum_i Q'_i\,\boldsymbol{\Omega} \times \mathbf{e}'_i. $$
The first sum is the derivative in $S'$. In the second sum, take $\boldsymbol{\Omega}$ out of the sum, by the distributive law of the cross product: $\sum_i Q'_i\,\boldsymbol{\Omega} \times \mathbf{e}'_i = \boldsymbol{\Omega} \times \mathbf{Q}$. So
$$ \left(\frac{\mathrm{d}\mathbf{Q}}{\mathrm{d}t}\right)_S = \left(\frac{\mathrm{d}\mathbf{Q}}{\mathrm{d}t}\right)_{S'} + \boldsymbol{\Omega} \times \mathbf{Q}. $$ {#eq:rotating-derivative}
The rule holds for each vector and at each instant, also when $\boldsymbol{\Omega}$ changes with time.
:::

::: lean der:rotating-derivative
Lean checks this rule at one instant $t$, in $\mathbb{R}^3$. It assumes that each $\mathbf{e}'_i$ has the derivative $\boldsymbol{\Omega} \times \mathbf{e}'_i$ at $t$ and that each component $Q'_i$ has a derivative at $t$. From these it shows @eq:rotating-derivative at $t$. Only the value of $\boldsymbol{\Omega}$ at $t$ enters, so the rule holds also when $\boldsymbol{\Omega}$ changes. Lean does not need the three vectors to have length 1 or to be at right angles.
:::

Apply the rule to $\mathbf{Q} = \boldsymbol{\Omega}$. Then $\boldsymbol{\Omega} \times \boldsymbol{\Omega} = \mathbf{0}$, and both frames see the same rate of change $\dot{\boldsymbol{\Omega}}$ of the angular velocity. So we can write $\dot{\boldsymbol{\Omega}}$ with no frame.

## The acceleration in a rotating frame {#sec:rotating-acceleration}

::: derivation der:rotating-acceleration (The acceleration in a rotating frame)
A body is at the position $\mathbf{r}$, the same arrow in $S$ and in $S'$, because the frames share their origin. Its velocity in $S'$ is $\mathbf{v}' = (\mathrm{d}\mathbf{r}/\mathrm{d}t)_{S'}$, and its acceleration in $S'$ is $\mathbf{a}' = (\mathrm{d}\mathbf{v}'/\mathrm{d}t)_{S'}$.

*Step 1: the velocity.* Apply @eq:rotating-derivative to $\mathbf{r}$:
$$ \mathbf{v} = \mathbf{v}' + \boldsymbol{\Omega} \times \mathbf{r}. $$ {#eq:rotating-velocity}

*Step 2: the acceleration.* Apply @eq:rotating-derivative to the vector $\mathbf{v}$ of Step 1:
$$ \mathbf{a} = \left(\frac{\mathrm{d}}{\mathrm{d}t}\right)_{S'}\!\left(\mathbf{v}' + \boldsymbol{\Omega} \times \mathbf{r}\right) + \boldsymbol{\Omega} \times \left(\mathbf{v}' + \boldsymbol{\Omega} \times \mathbf{r}\right). $$

*Step 3: the derivative in $S'$.* By the product rule, $(\mathrm{d}/\mathrm{d}t)_{S'}(\boldsymbol{\Omega} \times \mathbf{r}) = \dot{\boldsymbol{\Omega}} \times \mathbf{r} + \boldsymbol{\Omega} \times \mathbf{v}'$. So the first term of Step 2 is $\mathbf{a}' + \dot{\boldsymbol{\Omega}} \times \mathbf{r} + \boldsymbol{\Omega} \times \mathbf{v}'$.

*Step 4: collect the terms.* The term $\boldsymbol{\Omega} \times \mathbf{v}'$ comes once from Step 3 and once from the second term of Step 2:
$$ \mathbf{a} = \mathbf{a}' + 2\boldsymbol{\Omega} \times \mathbf{v}' + \boldsymbol{\Omega} \times (\boldsymbol{\Omega} \times \mathbf{r}) + \dot{\boldsymbol{\Omega}} \times \mathbf{r}. $$ {#eq:rotating-acceleration}

*Step 5: Newton's second law.* In $S$, $m\mathbf{a} = \mathbf{F}$, the sum of the forces of other bodies. Solve @eq:rotating-acceleration for $m\mathbf{a}'$:
$$ m\mathbf{a}' = \mathbf{F} - 2m\boldsymbol{\Omega} \times \mathbf{v}' - m\boldsymbol{\Omega} \times (\boldsymbol{\Omega} \times \mathbf{r}) - m\dot{\boldsymbol{\Omega}} \times \mathbf{r}. $$ {#eq:rotating-newton}
:::

::: lean der:rotating-acceleration
Lean checks Steps 1 to 4 in a model of a rotating frame: three vectors $\mathbf{e}'_i$ in $\mathbb{R}^3$ that change at the rates $\boldsymbol{\Omega} \times \mathbf{e}'_i$, and an angular velocity $\boldsymbol{\Omega}(t)$ with the derivative $\dot{\boldsymbol{\Omega}}$. The body has three coordinates in $S'$ with first and second derivatives at each time. From @der:rotating-derivative, Lean shows @eq:rotating-velocity and @eq:rotating-acceleration at each time. A second theorem, with no label of its own, gives Step 5 from $m\mathbf{a} = \mathbf{F}$.
:::

If the origin of $S'$ also accelerates, with $\mathbf{A}$, @eq:linear-inertial-force adds the term $-m\mathbf{A}$. The frame of the ground on the Earth is such a frame: the centre of the Earth falls around the Sun and the Moon, and the ground turns about the axis. Section 13.3 showed that the fall leaves only the tides. So for most motions near the ground, @eq:rotating-newton with the turn of the Earth is the equation of motion.

## Three inertial forces {#sec:three-forces}

::: definition def:rotating-inertial-forces (The inertial forces of a rotating frame)
In a rotating frame, a body of mass $m$ at the position $\mathbf{r}$ with the velocity $\mathbf{v}'$ feels three inertial forces. The **centrifugal force** is $-m\boldsymbol{\Omega} \times (\boldsymbol{\Omega} \times \mathbf{r})$. The **Coriolis force** is $-2m\boldsymbol{\Omega} \times \mathbf{v}'$. The **Euler force** is $-m\dot{\boldsymbol{\Omega}} \times \mathbf{r}$.
:::

@fig:rotating-frame-terms shows the three forces on a body that moves on a turntable. Each has a simple meaning.

::: figure fig:rotating-frame-terms {fig=m1-13-rotating-frame-terms width=0.55}
A disc turns anticlockwise seen from above, with $\boldsymbol{\Omega}$ out of the page, and its turn speeds up. A body at the position $\mathbf{r}$ moves with the velocity $\mathbf{v}'$ on the disc. The centrifugal force points away from the axis. The Coriolis force is at right angles to $\mathbf{v}'$, to its right. The Euler force points along the circle, against the sense in which the turn speeds up.
:::

The centrifugal force acts on every body in the frame, moving or not. Let $\rho$ be the distance from the axis and $\hat{\boldsymbol{\rho}}$ the unit vector away from it. Then $-\boldsymbol{\Omega} \times (\boldsymbol{\Omega} \times \mathbf{r}) = \Omega^2\rho\,\hat{\boldsymbol{\rho}}$, so the centrifugal force has the size $m\Omega^2\rho$ and points straight away from the axis. Seen from $S$, a body at rest in $S'$ moves on a circle with the centripetal acceleration $\Omega^2\rho$ of Chapter 2. Seen from $S'$, the body is at rest, and the centrifugal force balances the real force that gives this acceleration. Section 13.5 uses it on the Earth.

The Coriolis force acts only on a body that moves in $S'$. It is at right angles to $\mathbf{v}'$, so it does no work in $S'$: it turns the velocity and never changes the speed. Its size is $2m\Omega v'\sin\beta$, where $\beta$ is the angle between $\mathbf{v}'$ and the axis. On a disc that turns anticlockwise seen from above, it pushes each body that moves on the disc to the right of its motion. On a disc that turns clockwise, it pushes to the left. Section 13.6 follows it on the Earth.

The Euler force acts only while the rate or the axis of the turn changes. On a turntable that speeds up, it points along the circle, against the turn. It is the push that you feel on a merry-go-round when it starts.

None of the three forces acts in an inertial frame. Each comes from the turn of the frame, and no other body exerts it.

::: example ex:turntable-earth-terms (The sizes of the terms on a turntable and on the Earth)
A record turntable turns at 33⅓ turns a minute, that is at $\Omega = \qty{3.491}{rad/s}$. A puck on it is at $\rho = \qty{0.15}{m}$ from the axis and slides outward at $v' = \qty{0.40}{m/s}$. Find the centrifugal and the Coriolis accelerations. Compare the centrifugal acceleration at the equator of the Earth, with $\Omega_E = \qty{7.292e-5}{rad/s}$ and $R = \const{R_E}$.

*Solution.* On the turntable, $\mathbf{v}'$ is at right angles to the axis, so
$$ a_\text{cf} = \Omega^2 \rho = \qty{1.83}{m/s^2}, \qquad a_\text{Cor} = 2\Omega v' = \qty{2.79}{m/s^2}. $$
Both are a good fraction of $g$: you can see them on a turntable. At the equator of the Earth,
$$ a_{\text{cf},E} = \Omega_E^2 R = \qty{0.0339}{m/s^2}, $$
which is 0.35 percent of $g$.

*Check.* The rates differ by a factor $3.491/(7.292 \times 10^{-5}) = 4.8 \times 10^4$. The radius of the Earth makes up much of it for the centrifugal term. For the Coriolis term it does not: a body that moves at 0.40 m/s on the ground feels only $2\Omega_E v' = \qty{5.8e-5}{m/s^2}$. @fig:turntable-earth-terms compares the four accelerations with $g$.
:::

::: figure fig:turntable-earth-terms {fig=m1-13-turntable-earth-terms width=1.0 alt="Left: a record turntable seen from above, turning clockwise. A puck on it at 0.15 metres from the axis slides outward. Two arrows on the puck, to scale: the centrifugal acceleration, 1.83 metres per second squared, points out, and the Coriolis acceleration, 2.79, points to the left of the motion. Right: five bars on a log scale. The top bar is g, 9.81. On the turntable the two accelerations are 1.83 and 2.79. On the Earth the centrifugal one is 0.0339 and the Coriolis one 0.000058."}
(a) The puck of @ex:turntable-earth-terms on a record turntable, seen from above. The turntable turns clockwise, as a record player does, so the Coriolis force pushes the puck to the left of its motion. The arrows of the two accelerations are to scale. (b) The four accelerations and $g$ on a log scale. On the turntable both are a good fraction of $g$. On the Earth the Coriolis acceleration of a slow body is less than $10^{-5}$ of $g$.
:::

## A ball on a merry-go-round

Stand at the centre of a merry-go-round and throw a ball straight at a friend on the rim. You miss, though your aim was good. @fig:turntable-paths shows such a throw in both frames.

::: figure fig:turntable-paths {fig=m1-13-turntable-paths width=1.0 interactive=turntable-paths}
A ball thrown from the centre of a merry-go-round of radius 2.0 m that turns at 1.0 rad/s anticlockwise. It leaves at 3.0 m/s toward a friend on the rim. The dots are at equal times. (a) In the frame of the ground, the ball moves on a straight line, and the friend moves 38.2 degrees round the rim before the ball arrives. (b) In the frame of the merry-go-round, the friend is still and the path of the ball bends to the right. It reaches the rim 1.33 m from the friend. On the site you set the rate of the turn and launch the ball.
:::

::: example ex:merry-go-round-throw (A throw that misses)
A merry-go-round of radius $R = \qty{2.0}{m}$ turns anticlockwise at $\Omega = \qty{1.0}{rad/s}$. A child at the centre throws a ball at $v = \qty{3.0}{m/s}$ straight at a friend on the rim. Where does the ball cross the rim? Neglect gravity during the short flight, as if the ball rolled on a smooth floor.

*Solution in the frame of the ground.* The child is on the axis and does not move, so the ball leaves with the velocity of the throw. No horizontal force acts on it, so it moves on a straight line and reaches the rim after
$$ t = \frac{R}{v} = \qty{0.667}{s}. $$
In this time the friend moves round the rim by the angle
$$ \phi = \Omega t = \qty{38.2}{\degree}, $$
which is an arc of length $s = R\,\Omega t = \qty{1.33}{m}$. The ball crosses the rim 1.33 m behind the friend.

*Solution in the frame of the merry-go-round.* The friend is at rest. The ball leaves at the speed $v$ toward the friend, and the Coriolis force pushes it to the right of its motion, with the acceleration $2\Omega v = \qty{6.0}{m/s^2}$ at the start. By @eq:rotating-velocity, the velocity of the ball in this frame is $v$ outward plus $\Omega\rho$ sideways. The outward part stays $v$, so the sideways part of the Coriolis acceleration stays $2\Omega v$ during the flight. If the path did not bend, the ball would move sideways by
$$ y = \tfrac12 (2\Omega v)\, t^2 = \qty{1.33}{m}, $$
the same 1.33 m.

*Check.* The two frames agree, as they must. The sideways shift in the second frame is $\Omega v t^2 = \Omega t \cdot vt = \Omega t \cdot R$, the arc of the first frame. The child must aim ahead of the friend: @exr:merry-go-round-aim finds by how much.
:::

The example did not use the centrifugal force. It acts too, but it does not change the time of the flight. In the frame of the merry-go-round it pushes the ball outward, and the Coriolis force on the sideways part of the velocity pulls it inward. With the curve of the path, the two leave the outward speed at 3.0 m/s. In the frame of the ground this is plain: the ball moves at 3.0 m/s on a line from the centre.

A second example, with @fig:fixed-point-rotating, shows how the two forces work together on a body that is at rest in the frame of the ground.

::: figure fig:fixed-point-rotating {fig=m1-13-fixed-point-rotating width=0.6}
A lamp post at 5.0 m from the axis of a merry-go-round that turns at 0.50 rad/s anticlockwise, seen in the frame of the merry-go-round. The post moves clockwise on a circle at $v' = \qty{2.5}{m/s}$. The centrifugal force per unit mass, $\Omega^2 r = \qty{1.25}{m/s^2}$, points away from the axis. The Coriolis force per unit mass, $2\Omega v' = \qty{2.5}{m/s^2}$, points toward the axis. Their sum, dashed, is $v'^2/r = \qty{1.25}{m/s^2}$ toward the axis: the centripetal acceleration of the circle.
:::

::: example ex:lamp-post (A lamp post seen from a merry-go-round)
A lamp post stands at $r = \qty{5.0}{m}$ from the axis of a merry-go-round that turns at $\Omega = \qty{0.50}{rad/s}$. In the frame of the merry-go-round, what is the motion of the post, and which forces explain it?

*Solution.* In the frame of the ground the post is at rest, so by @eq:rotating-velocity its velocity in the rotating frame is $\mathbf{v}' = -\boldsymbol{\Omega} \times \mathbf{r}$. The post moves clockwise on a circle of radius $r$ at the speed
$$ v' = \Omega r = \qty{2.5}{m/s}. $$
A body on a circle needs the centripetal acceleration
$$ a_\text{c} = \frac{v'^2}{r} = \qty{1.25}{m/s^2} $$
toward the centre. The real forces on the post, its weight and the push of the ground, add up to zero. The centrifugal force per unit mass is $a_\text{cf} = \Omega^2 r = \qty{1.25}{m/s^2}$, away from the axis. The Coriolis force per unit mass has the size $a_\text{Cor} = 2\Omega v' = \qty{2.5}{m/s^2}$, and for a body that moves clockwise it points toward the axis. The sum is
$$ a_\text{Cor} - a_\text{cf} = \qty{1.25}{m/s^2} $$
toward the axis, the centripetal acceleration of the circle. @fig:fixed-point-rotating shows the forces.

*Check.* In this frame the whole world turns clockwise at 0.50 rad/s. The Coriolis force is twice the centrifugal force on each body at rest in the ground, so the stars and the lamp posts all keep on their circles.
:::

::: check chk:rotating-frames
1. A ladybird walks outward along a radius of a turntable that turns anticlockwise, seen from above. In the frame of the turntable, which way does the Coriolis force push it?
2. Which inertial forces act on a body at rest on a turntable that turns at a steady rate? And on a turntable that speeds up?
3. The drum of a washing machine has the radius 0.25 m and spins at 1200 turns a minute. Find the centrifugal acceleration of the clothes on the wall of the drum, in units of $g$.
4. Show from @def:rotating-inertial-forces that the Coriolis force does no work in the rotating frame.
:::
