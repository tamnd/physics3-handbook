---
title: The Galilean transformation
---

Suppose every inertial frame is as good as every other. Then a physicist in the cabin and one on the ground must be able to turn each other's measurements into their own. What rule does that? M1 gave one, the Galilean transformation, and this section puts it in the form R1 will change in Chapter 3. It then checks that the laws of mechanics come out the same in both frames, as the principle of relativity demands.

## Two frames on one line

Take two frames, $S$ on the ground and $S'$ in a train. The train moves along the $x$ axis of $S$ at a constant speed $v$. The axes of the two frames are parallel, and their origins pass each other at the time zero, so both clocks start then (@fig:gal-frames). An event, a flash of a lamp or the click of a switch, has the place and time $(x, y, z, t)$ in $S$ and $(x', y', z', t')$ in $S'$.

::: figure fig:gal-frames {fig=r1-01-frames width=0.8}
The two frames of this chapter. The frame $S'$ moves along the $x$ axis of $S$ at the speed $v$; at the time zero the two origins coincide. After a time $t$ the origin of $S'$ has moved a distance $vt$. So an event at the place $x$ in $S$ lies at $x' = x - vt$ in $S'$.
:::

After a time $t$ the origin of $S'$ lies at $x = vt$ in $S$. An event at the place $x$ is then a distance $x - vt$ ahead of that origin. The other two coordinates do not change, since the motion is along $x$. And Newton took it for granted that the two clocks, once set together, agree for ever. So

$$
x' = x - vt, \qquad y' = y, \qquad z' = z, \qquad t' = t .
$$ {#eq:gal-transformation}

This is M1's Galilean transformation (@eq:galilean-transformation) with the velocity of the frame along $x$. The inverse follows from it at once: $x = x' + vt'$ and $t = t'$. It has the same form, with $v$ replaced by $-v$, as it must, since $S$ moves at $-v$ in the frame $S'$.

## What the rule takes for granted

The last equation, $t' = t$, looks too plain to write down. It says that time is the same for everyone. The time between two events, and the order of two events, do not depend on the frame. Newton put it in the *Principia* in strong words: absolute time flows uniformly "without reference to anything external" [@newton1999, Scholium to the Definitions].

The first equation hides a second assumption. Take a rod at rest in $S'$, with its ends at $x'_1$ and $x'_2$. To measure its length in $S$, find its two ends at one time $t$. Then $x'_2 - x'_1 = (x_2 - vt) - (x_1 - vt) = x_2 - x_1$. The length is the same in both frames. Both results follow from the rule, and the rule was built on everyday experience, where every speed is tiny next to the speed of light. Chapters 2 to 4 test the two assumptions again, and both fail.

## Velocities add

Let a body move along $x$ at the velocity $u$ in $S$, so $x = ut$ plus a constant. Then in $S'$ its place is $x' = ut - vt$ plus the same constant, with $t' = t$. Its velocity in $S'$ is the rate of change of $x'$ with $t'$:

$$
u' = u - v .
$$ {#eq:gal-velocity}

This is M1's rule for adding velocities (@eq:velocity-transformation) along one line. Here $u$ is the velocity of a body and $v$ that of a frame. The two letters stay apart through the whole volume.

::: example ex:gal-ball-car (A ball thrown from a car)
*Problem.* A car moves along a straight road at \qty{30}{m/s}. A passenger throws a ball forward out of the window at \qty{20}{m/s} relative to the car. How fast does the ball move over the road? How fast does a cyclist riding forward at \qty{10}{m/s} see it move?

*Solution.* Let $S$ be the road and $S'$ the car, so $v = \qty{30}{m/s}$ and $u' = \qty{20}{m/s}$. The inverse of @eq:gal-velocity gives $u = u' + v = \qty{50}{m/s}$. For the cyclist, take $S'$ to move at $v = \qty{10}{m/s}$: then $u' = 50 - 10 = \qty{40}{m/s}$.

*Check.* The ball gains on the cyclist by $\qty{40}{m/s}$. That is $\qty{20}{m/s}$ relative to the car plus the $\qty{20}{m/s}$ by which the car gains on the cyclist. The three frames agree.
:::

This is the rule that @fig:gal-predict put to the test with a lamp in place of the ball. If light obeys it, the light of the headlamp moves at $c + \qty{30}{m/s}$ over the road.

## Same acceleration, same force

Differentiate @eq:gal-velocity with respect to time. The frame velocity $v$ is constant and $t' = t$, so

$$
a' = a ,
$$ {#eq:gal-acceleration}

as M1 showed in @prop:same-acceleration. The mass of a body does not depend on the frame, in Newton's mechanics. Some forces depend on the distances between bodies, as gravity and the force of a spring do. Others depend on the relative velocities of bodies, as friction and drag do. Distances and relative velocities are the same in both frames, so the forces are too. Then $F = ma$ in $S$ gives $F = ma'$ in $S'$. The second law has the same form in every inertial frame.

## Momentum in two frames

The conservation of momentum must hold in every inertial frame, too. The values of the momenta change from frame to frame; the conservation stays. An example shows how.

::: example ex:gal-carts (A collision seen from two frames)
*Problem.* On a level track a cart of mass \qty{1.0}{kg} at \qty{2.0}{m/s} hits a cart of \qty{2.0}{kg} at rest, and the two stick together (@fig:gal-carts). Find the velocity after the collision. Check the momentum and the kinetic energy in the frame of the track and in a frame moving at \qty{1.0}{m/s} along the track.

*Solution.* In the frame of the track, the momentum before is $1.0 \times 2.0 = \qty{2.0}{kg.m/s}$. After, the \qty{3.0}{kg} pair carries the same momentum, so it moves at $2.0 / 3.0 = \qty{0.67}{m/s}$.

In the moving frame, @eq:gal-velocity gives the velocities $2.0 - 1.0 = \qty{1.0}{m/s}$ and $0 - 1.0 = \qty{-1.0}{m/s}$ before, and $0.67 - 1.0 = \qty{-0.33}{m/s}$ after. The momentum before is $1.0 \times 1.0 + 2.0 \times (-1.0) = \qty{-1.0}{kg.m/s}$, and after, $3.0 \times (-0.33) = \qty{-1.0}{kg.m/s}$. It is conserved here too, at a different value.

The kinetic energy in the frame of the track is \qty{2.0}{J} before and $\tfrac12 \times 3.0 \times 0.67^2 = \qty{0.67}{J}$ after. In the moving frame it is $0.5 + 1.0 = \qty{1.5}{J}$ before and \qty{0.17}{J} after. The values differ, but the loss is \qty{1.33}{J} in both frames.

*Check.* The loss goes into heat and the bending of the latch, and a thermometer on the latch reads the same in every frame. So the two frames must agree on the loss, and they do.
:::

::: figure fig:gal-carts {fig=r1-01-carts width=1}
One collision in two frames. (a) In the frame of the track: a \qty{1.0}{kg} cart at \qty{2.0}{m/s} hits a \qty{2.0}{kg} cart at rest, and the pair moves on at \qty{0.67}{m/s}. (b) In a frame moving at \qty{1.0}{m/s}: the velocities are \qty{1.0}{m/s} and \qty{-1.0}{m/s} before, \qty{-0.33}{m/s} after. The bars give the momentum before and after, \qty{2.0}{kg.m/s} in (a) and \qty{-1.0}{kg.m/s} in (b). It changes from frame to frame and is conserved in each.
:::

The example is not special. The derivation below shows that it holds for every collision.

::: derivation der:gal-momentum (Conservation of momentum holds in every inertial frame)
Let bodies of masses $m_1, m_2, \ldots$ collide, with velocities $u_i$ before and $w_i$ after in the frame $S$. Suppose the momentum is conserved in $S$:

$$
\sum_i m_i u_i = \sum_i m_i w_i .
$$

In the frame $S'$ the velocities are $u_i - v$ and $w_i - v$ by @eq:gal-velocity, and the masses do not change. The momentum before is

$$
\sum_i m_i (u_i - v) = \sum_i m_i u_i - v \sum_i m_i ,
$$

and the momentum after is the same with $w_i$ in place of $u_i$. The two first terms are equal by the conservation in $S$. The two last terms are equal if the total mass is the same before and after the collision. So the momentum is conserved in $S'$ as well.
:::

The derivation used one more fact without saying so: the total mass does not change in a collision. Newton's mechanics takes that for granted. Chapter 9 shows that it is not exactly true, and that the conservation of momentum, kept in every frame, is what forces the change. M1 used the same algebra for the frame of the centre of mass (@sec:centre-of-mass-frame).

So mechanics passes its test. The Galilean transformation turns the laws of mechanics into themselves, and the principle of relativity of @def:gal-relativity holds. The next section asks whether the laws of light pass the same test.

::: check chk:gal-transformation
1. A plane flies east at \qty{250}{m/s} over the ground, in a wind blowing east at \qty{40}{m/s}. What is its speed relative to the air?
2. An event happens at $x = \qty{600}{m}$, $t = \qty{4.0}{s}$ in $S$. The frame $S'$ moves at $v = \qty{50}{m/s}$. Find $x'$ and $t'$.
3. Two events happen at one place in $S'$, \qty{3.0}{s} apart. Are they at one place in $S$? What is the time between them in $S$?
4. In @ex:gal-carts, which quantities are the same in the two frames, and which differ?
:::
