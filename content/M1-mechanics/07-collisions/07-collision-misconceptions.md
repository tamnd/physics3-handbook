---
title: Misconceptions about collisions
---

A collision problem needs two laws, momentum and energy, and the right one for each stage. A test of energy and momentum was given to more than 3000 students in first courses of physics. Many of them mixed the two laws up. The ballistic pendulum, a problem that needs both, was the only one on which the students did not improve [@singh2003]. Each box names an idea, says why it fails and points to the place where the text settles it.

::: misconception mis:elastic-means-stretchy (Elastic means stretchy)
"A rubber ball has an elastic collision, because rubber is elastic." In daily speech an elastic body is one that stretches and springs back. In physics an elastic collision is one in which the total kinetic energy is the same before and after. The two meanings often go together but need not. A soft rubber ball deforms a large amount and loses a fair part of its energy to internal friction, with $e$ near 0.8. Two hard steel balls bend only a little and come close to $e = 1$, as @fig:misconception-elastic-means-stretchy shows. What matters is whether the body gives back the work of the deformation, not how far it deforms. See @sec:restitution.
:::

::: figure fig:misconception-elastic-means-stretchy {fig=m1-07-misconception-elastic-means-stretchy width=1}
A soft ball and a hard ball dropped from the same height onto a hard floor. (a) During the contact the soft ball is squashed much more than the hard one. (b) The soft ball bounces lower: it deforms more but gives back less of the work. A collision is elastic when the energy comes back, not when the body stretches.
:::

::: misconception mis:kinetic-energy-always-conserved (Kinetic energy is conserved in every collision)
"There is no friction, so no kinetic energy is lost." Friction with the ground is not the only way to lose kinetic energy. In a collision the bodies deform, and the work of the deformation is given back only in part. In a sticky collision a fixed part of the kinetic energy is always lost, $m_2/(m_1 + m_2)$ of it when body 2 starts at rest, by @eq:sticky-energy-ratio, however smooth the floor. Kinetic energy is also not a vector, so it cannot cancel between two bodies that move in opposite directions, as momentum does. See @sec:collisions-in-1d.
:::

::: misconception mis:sticky-loses-momentum (A sticky collision loses momentum)
"The carts stick and slow down, so momentum is lost." The pair moves more slowly than the faster cart did, but it has more mass. The total momentum $m_1 v_1 + m_2 v_2$ is exactly the same before and after any collision with no external force, elastic or not, by @eq:momentum-1d. What a sticky collision loses is kinetic energy. The converse error is common too: in the ballistic pendulum the momentum of the block and the bullet is not conserved during the swing, because the strings and gravity pull on them. See @sec:real-collisions.
:::

::: misconception mis:conserved-for-each-body (Each body keeps its momentum)
"Momentum is conserved, so the ball keeps its momentum when it bounces off the wall." Many students apply the conservation laws to one body [@singh2003]. Momentum is conserved for a system on which the net external force is zero. A ball that bounces straight back off a wall at the same speed changes its momentum by $2mv$. The wall, held by the Earth, takes the opposite change. A person on ice who is hit by a ball that bounces back moves off faster than if the ball had stuck to them. See @sec:collisions-in-1d.
:::

::: misconception mis:bounce-same-force (A ball that bounces pushes as hard as one that sticks)
"Both balls have the same mass and hit at the same speed, so they push the floor equally hard." A ball that bounces back has its momentum reversed, not only stopped. Its change of momentum is $(1 + e)mv$, up to twice that of a ball of putty that sticks. Over the same contact time the mean force is up to twice as large, as @fig:misconception-bounce-vs-stick shows. So of two equal blocks, the one off which a bullet bounces moves away faster than the one in which a bullet sticks. See @sec:real-collisions.
:::

::: figure fig:misconception-bounce-vs-stick {fig=m1-07-misconception-bounce-vs-stick width=1}
A rubber ball and a putty ball of the same mass hit the floor at the same speed $v$. (a) The momentum arrows before and after: the rubber ball leaves at $ev$ upward, and the putty ball stops. (b) The change of momentum of each ball: $(1 + e)mv$ for the rubber ball and $mv$ for the putty ball. Over the same contact time the rubber ball pushes the floor harder.
:::

::: misconception mis:assist-from-nowhere (A gravity assist makes energy from nothing)
"The probe leaves the planet at the speed it came in with. How can it gain energy?" It leaves at the same speed relative to the planet, but the planet moves. In the frame of the Sun the probe gains kinetic energy, and the planet loses exactly as much. The planet is so heavy that its change of speed, about \qty{1e-20}{m/s}, can never be measured. But its change of energy is not small. See @sec:real-collisions and @ex:jupiter-assist.
:::
