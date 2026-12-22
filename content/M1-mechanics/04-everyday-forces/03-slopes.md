---
title: Slopes
---

Put a block on a level table, and each force on it points straight up or straight down. Now lift one end of the table. The weight still points straight down, but the normal force turns with the surface, and friction points along it. On a [slope]{.idx} the forces on a body no longer line up with one axis. The method of Chapter 3 still works, but you choose the axes with care. This section solves the block on a slope with and without friction, finds the best angle to pull a [sledge]{.idx}, and asks what holds a car on a hill.

## The block on a slope

A block of mass $m$ rests on a slope that rises at the angle $\theta$. @fig:block-on-slope-fbd shows the three forces on it: the weight $\mathbf{F}_g$, the normal force $\mathbf{F}_N$ across the slope, and the static friction $\mathbf{F}_{f,s}$ along the slope.

::: figure fig:block-on-slope-fbd {fig=m1-04-block-on-slope-fbd width=0.8}
(a) A block at rest on a rough slope, with its three forces. (b) The free-body diagram, with the axis $x$ down the slope and the axis $y$ out of it. Two of the three forces lie along an axis.
:::

You can take any two axes at a right angle, and the physics comes out the same. But if you take the axis $x$ down the slope and the axis $y$ out of it, two of the forces lie along an axis, and you split only the weight. With horizontal and vertical axes you would split the normal force and the friction instead, and you would solve two equations for two unknowns. The motion of the block is also along the slope, so $a_y = 0$ for every block that stays on the slope.

@fig:slope-components splits the weight. The line across the slope is turned from the vertical by the same angle as the slope is turned from the floor, so the angle between $\mathbf{F}_g$ and the axis $-y$ is $\theta$. Then
$$ F_{g,x} = mg\sin\theta, \qquad F_{g,y} = -mg\cos\theta. $$ {#eq:slope-components}
A check: at $\theta = 0$ the slope is a floor, and the weight lies across it, with no part along it. At $\theta = 90°$ the slope is a wall, and all the weight lies along it. Both limits agree with @eq:slope-components.

::: figure fig:slope-components {fig=m1-04-slope-components width=0.8}
The weight on a slope at the angle $\theta$, split into the part $F_g\sin\theta$ down the slope and the part $F_g\cos\theta$ into the slope. The angle between $\mathbf{F}_g$ and the line across the slope is $\theta$, because both lines are turned by $\theta$ from the vertical and from the floor.
:::

*Without friction.* On smooth ice friction is so small that you can leave it out, and only the weight and the normal force are left. Newton's second law along $y$ gives $F_N - mg\cos\theta = 0$, and along $x$ it gives $mg\sin\theta = m a_x$. So
$$ F_N = mg\cos\theta, \qquad a = g\sin\theta. $$ {#eq:slope-frictionless}
The normal force is smaller than the weight, and it gets smaller as the slope gets steeper. The acceleration does not depend on the mass. [Galileo]{.idx} used this result: a ball that rolls on a gentle slope falls slowly enough to time it. (A rolling ball is a little slower than a sliding block, because a part of its motion is rotation; Chapter 8 gives the factor.)

*With friction, at rest.* The block stays at rest when $F_{f,s} = mg\sin\theta$ and $F_{f,s} \le \mu_s F_N = \mu_s mg\cos\theta$. As in Section 4.2, this gives $\tan\theta \le \mu_s$.

*With friction, sliding down.* Kinetic friction $\mu_k mg\cos\theta$ points up the slope, against the sliding, so
$$ a = g\,(\sin\theta - \mu_k\cos\theta). $$ {#eq:slope-friction}
The mass cancels again. A heavy block and a light block of the same material slide down the same slope with the same acceleration. @fig:slope-a-vs-angle shows the acceleration against the angle of the slope.

::: figure fig:slope-a-vs-angle {fig=m1-04-slope-a-vs-angle width=0.85 interactive=slope-a-vs-angle}
The acceleration of a block released from rest on a slope, against the angle of the slope. Dashed: no friction, $a = g\sin\theta$. Solid: $\mu_s = 0.50$ and $\mu_k = 0.40$. The block stays at rest up to $\theta = \arctan\mu_s = 26.6°$; past that angle it slides with $a = g(\sin\theta - \mu_k\cos\theta)$, which starts at $\qty{0.88}{m/s^2}$. In the moving figure you tilt the slope and set $\mu_s$ and $\mu_k$.
:::

The jump in @fig:slope-a-vs-angle is the slip of the opening. At the angle where the block starts, static friction lets go, and the smaller kinetic friction cannot hold the block. So the block does not creep away; it starts with a finite acceleration, $g\cos\theta\,(\mu_s - \mu_k)$, as the book of @fig:opening-book-on-slope does.

::: example ex:push-up-slope (A block pushed up a slope)
A block of 5.0 kg is on a slope at 25°, with $\mu_k = 0.30$. You push it up the slope with a force of 40 N along the slope, and it slides up. Find its acceleration.

@fig:ex-push-up-slope shows the free-body diagram. Take the axis $x$ up the slope this time. The block moves up, so kinetic friction points down the slope. Along $y$:
$$ F_N = mg\cos \qty{25}{°} = \qty{5.0}{kg} \times \const{g} \times 0.9063 = \qty{44.45}{N}, $$
so $F_{f,k} = 0.30 \times \qty{44.45}{N} = \qty{13.34}{N}$. Along $x$:
$$ m a_x = F - mg\sin \qty{25}{°} - F_{f,k} = (40 - 20.73 - 13.34)\ \mathrm{N} = \qty{5.93}{N}, $$
so $a_x = \qty{5.93}{N} / \qty{5.0}{kg} = \qty{1.19}{m/s^2}$, up the slope.

A check of the sign: with no push, the block would slow down at $(20.73 + 13.34)\ \mathrm{N} / \qty{5.0}{kg} = \qty{6.8}{m/s^2}$. A push of 40 N is a little more than the 34.07 N that holds the speed constant, so a small acceleration up the slope is right.
:::

::: figure fig:ex-push-up-slope {fig=m1-04-ex-push-up-slope width=0.8}
@ex:push-up-slope. (a) A block pushed up a slope at 25°. (b) The free-body diagram to scale: the push of 40 N, kinetic friction of 13.3 N down the slope, the normal force of 44.5 N and the weight of 49.1 N.
:::

## The sledge

You pull a sledge across level snow with a rope. Should the rope be level, or should it point up at some angle? A rope that points up does two things. Its level part pulls the sledge forward. Its upward part lifts a little of the weight off the snow, so the normal force and the friction get smaller.

Let the rope make the angle $\phi$ with the snow, and let the sledge move at a constant speed, so the net force is zero. With the tension $F_T$ in the rope:
$$ F_N = mg - F_T\sin\phi, \qquad F_T\cos\phi = \mu_k F_N. $$
Put the first equation into the second and solve for $F_T$:
$$ F_T(\phi) = \frac{\mu_k mg}{\cos\phi + \mu_k\sin\phi}. $$ {#eq:sledge-pull}
The pull is least where the denominator is largest. Its derivative, $-\sin\phi + \mu_k\cos\phi$, is zero at
$$ \tan\phi = \mu_k. $$ {#eq:sledge-best}
At that angle the denominator is $\sqrt{1 + \mu_k^2}$, so the least pull is $\mu_k mg/\sqrt{1 + \mu_k^2}$.

::: example ex:sledge-angle (The best angle for a sledge)
A sledge and its load have a mass of 30 kg, and $\mu_k = 0.10$ on the snow. Find the pull at a constant speed with a level rope, at the best angle, and at 30°.

With a level rope, $F_T = \mu_k mg = 0.10 \times \qty{30}{kg} \times \const{g} = \qty{29.43}{N}$. The best angle is $\arctan 0.10 = 5.71°$, and there
$$ F_T = \frac{\qty{29.43}{N}}{\sqrt{1.01}} = \qty{29.28}{N}. $$
At 30°, @eq:sledge-pull gives $F_T = \qty{29.43}{N} / (0.8660 + 0.0500) = \qty{32.13}{N}$.

The best angle saves only 0.5 percent. A rope at 30° costs 9 percent more than a level rope. On snow, where friction is small, a long and nearly level rope is best. @fig:sledge-angle compares this with a rough floor.
:::

::: figure fig:sledge-angle {fig=m1-04-sledge-angle width=1.0}
(a) A sledge pulled at a constant speed by a rope at the angle $\phi$, with its four forces. (b) The pull, as a share of the pull with a level rope, against $\phi$, for $\mu_k = 0.10$ and for $\mu_k = 0.50$. Each curve has its least value $1/\sqrt{1 + \mu_k^2}$ at $\tan\phi = \mu_k$, at 5.7° and at 26.6°.
:::

@fig:sledge-angle shows why the answer depends on $\mu_k$. With $\mu_k = 0.50$, as for a box dragged on a rough floor, the best angle is 26.6° and it saves 11 percent. When friction is large, it pays to lift.

## A car on a hill

A car is parked on a hill that rises at 12°. Its brakes lock the wheels, so the tyres do not turn. What holds the car? @fig:car-on-hill shows the forces. The road pushes on the tyres with a normal force across the road and with static friction along it. Static friction points up the hill, against the slip that would start without it, and its size is $mg\sin 12° = 0.21\,mg$. The car stays where it is while $\tan\theta \le \mu_s$, so it needs $\mu_s \ge 0.21$ between the tyres and the road.

::: figure fig:car-on-hill {fig=m1-04-car-on-hill width=0.8}
(a) A car parked on a hill at $\theta = 12°$, with its weight $\mathbf{F}_g$ at the centre of mass and the normal force $\mathbf{F}_N$ of the road. (b) The free-body diagram adds the static friction $\mathbf{F}_{f,s}$ of the road on the tyres, up the hill. Each force of the road is drawn as one force, and the arrows are to scale.
:::

Now let the car drive up the hill at a constant speed. The engine turns the driving wheels. Each tyre pushes back on the road where it touches, and the road pushes forward on the tyre with static friction. The tyre rolls without sliding, so the friction is static, even though the car moves. This forward friction is the force that drives the car up the hill: the engine is inside the car, and only an outside force can accelerate the car or hold it against gravity. The steepest hill that a car with four driving wheels can climb has $\tan\theta = \mu_s$. A car that drives only two of its wheels can climb less, because only the normal force on those wheels counts.

::: check chk:slopes
1. A block slides down a slope at 20° with no friction. Find its acceleration.
2. The same block slides down the same slope with $\mu_k = 0.20$. Find its acceleration.
3. A block of 2 kg and a block of 4 kg of the same wood slide down the same board. Which one has the larger acceleration?
4. What is the least value of $\mu_s$ that holds a parked car on a hill at 12°? Why does the answer not depend on the mass of the car?
:::
