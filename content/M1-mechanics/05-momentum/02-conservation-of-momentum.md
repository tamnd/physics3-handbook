---
title: Conservation of momentum
---

Look again at the two cars of @fig:opening-cart-momenta. Car A loses momentum in the collision and car B gains it, and the loss and the gain are equal within the error bars. The cause is the third law. During the collision, A pushes on B and B pushes on A, and the two forces are equal and opposite at each instant.

## Two bodies

Write $\mathbf{F}_{AB}$ for the force of A on B, and $\mathbf{F}_{BA}$ for the force of B on A. Suppose these are the only forces on the two bodies, or that the other forces cancel on each body. Then the second law @eq:second-law-momentum, for each body, and the third law give
$$ \frac{\mathrm{d}\mathbf{p}_A}{\mathrm{d}t} = \mathbf{F}_{BA}, \qquad \frac{\mathrm{d}\mathbf{p}_B}{\mathrm{d}t} = \mathbf{F}_{AB} = -\mathbf{F}_{BA}. $$

@fig:two-body-forces shows the two forces during a collision of two cars.

::: figure fig:two-body-forces {fig=m1-05-two-body-forces width=1}
Top: during the collision, car A pushes car B forward and car B pushes car A back. Bottom: the $x$ components of the two forces against time. At each instant they are equal and opposite, so the two shaded areas, the impulses on A and on B, are equal and opposite too.
:::

::: derivation der:two-body-momentum (Momentum of two bodies)
Two bodies A and B exert forces on each other that obey the third law, and no other net force acts on either body. Then the total momentum $\mathbf{p}_A + \mathbf{p}_B$ does not change in time.
:::

::: proof
Add the two equations above: $\mathrm{d}(\mathbf{p}_A + \mathbf{p}_B)/\mathrm{d}t = \mathbf{F}_{BA} + \mathbf{F}_{AB} = \mathbf{0}$. A vector function with zero derivative on an interval is constant on it, so $\mathbf{p}_A + \mathbf{p}_B$ is constant.
:::

::: lean der:two-body-momentum
Lean checks the statement for two bodies A and B of fixed masses $m_A$ and $m_B$ that obey the second law. At each time the force on B is the negative of the force on A, and no other force acts. Then $m_A\mathbf{v}_A + m_B\mathbf{v}_B$ at each time $t$ is equal to its value at $t = 0$.
:::

In the language of impulse: the impulse of B on A and the impulse of A on B are the areas of the two curves of @fig:two-body-forces. The curves are mirror images, so the areas are equal and opposite. Whatever momentum A loses, B gains. We do not need to know the shape of the force, nor how long the collision lasts.

Try this on the cars of the opening. Car A of $\qty{0.152}{kg}$ moves at $\qty{0.80}{m/s}$ toward car B of $\qty{0.148}{kg}$, at rest. So the total momentum before the collision is $(\qty{0.152}{kg})(\qty{0.80}{m/s}) = \qty{0.1216}{kg m/s}$. After it, the cars move together at a speed $v$, with the total momentum $(\qty{0.300}{kg})\,v$. The two are equal, so $v = \qty{0.1216}{kg m/s}/\qty{0.300}{kg} = \qty{0.405}{m/s}$. The measured speed after the collision agrees with this within its error bar of $\qty{0.02}{m/s}$.

## Systems and their boundary

The argument works for any number of bodies, but then there are many forces, and we must say which ones cancel. So we first choose a *[system]{.idx key="system of bodies"}*: a set of bodies that we draw inside a boundary, as in @fig:isolated-system-boundary. A force between two bodies of the system is an internal force. A force from a body outside the boundary on a body inside is an external force. The choice is ours, and a good choice makes the problem easy.

::: figure fig:isolated-system-boundary {fig=m1-05-isolated-system-boundary width=1}
The system of two cars inside a dashed boundary. The forces of the cars on each other are internal, and they cancel in pairs. The weights and the normal forces of the floor are external; on a level floor they add to zero.
:::

::: definition def:isolated-system (Isolated system)
A system of bodies is an **isolated system** when the external forces on it add to zero at each instant, $\mathbf{F}_\text{ext} = \sum \mathbf{F}_\text{external} = \mathbf{0}$.
:::

::: derivation der:momentum-conservation (Conservation of momentum)
For a system of $N$ particles whose internal forces obey the third law,
$$ \frac{\mathrm{d}\mathbf{p}_\text{tot}}{\mathrm{d}t} = \mathbf{F}_\text{ext}, $$ {#eq:system-momentum}
where $\mathbf{p}_\text{tot}$ is the total momentum and $\mathbf{F}_\text{ext}$ is the sum of the external forces. In particular, the total momentum of an isolated system is constant.
:::

::: proof
Let $\mathbf{F}_{ji}$ be the force of particle $j$ on particle $i$, and $\mathbf{F}^\text{ext}_i$ the external force on particle $i$. The second law for particle $i$ is $\mathrm{d}\mathbf{p}_i/\mathrm{d}t = \mathbf{F}^\text{ext}_i + \sum_{j \neq i} \mathbf{F}_{ji}$. Add these $N$ equations. The left sides add to $\mathrm{d}\mathbf{p}_\text{tot}/\mathrm{d}t$. On the right, the external forces add to $\mathbf{F}_\text{ext}$. The internal forces come in pairs $\mathbf{F}_{ji} + \mathbf{F}_{ij}$, and each pair is zero by the third law. This gives @eq:system-momentum. If $\mathbf{F}_\text{ext} = \mathbf{0}$ at each instant, then $\mathbf{p}_\text{tot}$ has zero derivative and is constant.
:::

::: lean der:momentum-conservation
Lean checks the two parts for a system of a finite number of particles. Particle $i$ obeys the second law with the net force $\sum_j \mathbf{F}_{ji} + \mathbf{F}^\text{ext}_i$, and the internal forces obey the third law, $\mathbf{F}_{ji} = -\mathbf{F}_{ij}$. Then the derivative of $\mathbf{p}_\text{tot}$ at each time is the sum of the external forces. When all the external forces are zero, $\mathbf{p}_\text{tot}$ at each time is equal to its value at $t = 0$.
:::

This is the **conservation of momentum**. It holds for each component on its own. For bodies on a level track or in free fall, only the vertical external forces fail to cancel. Then the horizontal component of $\mathbf{p}_\text{tot}$ still stays the same.

The law holds whatever the internal forces are. Springs, clay, glue, friction between the bodies and explosions all cancel in pairs. In a collision where the bodies stick and get warm, energy of motion is lost, but momentum is not. The chapter on collisions uses both facts together.

## Short events

No real system is isolated. The cars of the opening roll with a little friction, and a football in a kick feels its weight. May we use the law for them at all? For a short event we may. By @eq:system-momentum, the change of $\mathbf{p}_\text{tot}$ in a time $\Delta t$ is the external impulse, at most $\mathbf{F}_\text{ext}\,\Delta t$. In a short event the internal forces are large, but the external forces stay at their usual size. So their impulse in the short time is small.

For the kick, @ex:kick-impulse found the impulse of the weight to be 0.3 percent of the impulse of the foot. For the cars, the rolling friction of the floor slows them by about $\qty{0.02}{m/s^2}$. In the $\qty{0.6}{s}$ of the record it changes $p_\text{tot}$ by $(\qty{0.300}{kg})(\qty{0.02}{m/s^2})(\qty{0.6}{s}) = \qty{0.0036}{kg m/s}$, which is 3 percent and about one error bar of the sum. During the collision itself, which lasts at most about $\qty{12}{ms}$ (@lab:toy-car-collisions), the change is at least fifty times smaller. So we use the conservation of momentum across a short event, from the instant before it to the instant after it, even when outside forces act.

## Recoil

Fire a rifle, and it kicks back against your shoulder. Before the shot, the gun and the bullet are at rest, and the total momentum is zero. The powder gas pushes the bullet forward and the gun back, but these are internal forces. So the instant after the shot the total momentum is still zero. The bullet carries momentum forward, so the gun must carry the same amount back. This is **recoil**. @fig:recoil-gun shows the momenta of a rifle and its bullet.

::: figure fig:recoil-gun {fig=m1-05-recoil-gun width=1}
A rifle and its bullet before and after the shot. Before, the total momentum is zero. After, the momentum of the bullet to the right and the momentum of the rifle to the left have the same size, $\qty{8}{kg m/s}$, and they still add to zero.
:::

::: example ex:rifle-recoil (The recoil of a rifle)
A rifle of mass $m_r = \qty{4.0}{kg}$ fires a bullet of mass $m_b = \qty{10}{g}$ at $v_b = \qty{800}{m/s}$. Take $x$ along the motion of the bullet. The total momentum is zero before the shot and the instant after it, so $m_b v_b + m_r v_r = 0$, and
$$ v_r = -\frac{m_b v_b}{m_r}. $$
With the numbers, $v_r = -(\qty{0.010}{kg})(\qty{800}{m/s})/(\qty{4.0}{kg}) = -\qty{2.0}{m/s}$, so the rifle moves back at $\qty{2.0}{m/s}$. A shooter holds the rifle tight against the shoulder. Then the rifle and the body, about $\qty{80}{kg}$ in all, recoil together at only $\qty{0.1}{m/s}$. The model leaves out the powder gas. The gas leaves the barrel faster than the bullet and also carries momentum, so a real rifle recoils somewhat faster.
:::

::: example ex:ice-throw (A throw on ice)
A person of mass $\qty{60}{kg}$ stands at rest on smooth ice and throws a ball of $\qty{5.0}{kg}$ forward at $\qty{8.0}{m/s}$. The ice gives almost no horizontal force, so the horizontal momentum stays zero: $(\qty{60}{kg})\,v + (\qty{5.0}{kg})(\qty{8.0}{m/s}) = 0$. The person slides back at $v = -\qty{0.67}{m/s}$.
:::

Now return to your prediction for the person on the skateboard. The person moves backward. The two momenta are equal and opposite, so the speeds are in the inverse ratio of the masses. A person of $\qty{60}{kg}$ who throws a ball of $\qty{10}{kg}$ moves at one sixth of the speed of the ball. A heavier ball at the same speed sends the person back faster, as @fig:skater-throws-ball shows. The person and the ball together keep a total momentum of zero. The point between them that @sec:centre-of-mass calls the centre of mass does not move.

::: figure fig:skater-throws-ball {fig=m1-05-skater-throws-ball interactive=skater-throws-ball width=1}
A person of $\qty{60}{kg}$ on a skateboard throws a ball at $\qty{3}{m/s}$, for three masses of the ball: $\qty{2}{kg}$, $\qty{10}{kg}$ and $\qty{30}{kg}$. The drawing shows the positions one second after the throw. The person rolls back at $\qty{0.1}{m/s}$, $\qty{0.5}{m/s}$ and $\qty{1.5}{m/s}$. The dashed line, at the centre of mass of the person and the ball, does not move. On the site you set the two masses and the speed of the throw.
:::

The conservation of momentum is one of the best tested laws of physics. It holds in the collisions of cars, of atoms and of elementary particles. Two limits matter later in this course. At speeds near the speed of light the momentum is not $m\mathbf{v}$, and relativity gives the right form. Between moving charges the forces are not always equal and opposite, because the electromagnetic field carries momentum too. The law then holds for the charges and the field together.

::: check chk:momentum-conservation
1. A cart of $\qty{2.0}{kg}$ at $\qty{3.0}{m/s}$ hits a cart of $\qty{1.0}{kg}$ at rest, and the two stick. How fast do they move after the collision?
2. You stand on a frozen pond with no friction, $\qty{10}{m}$ from the shore. How can you reach the shore?
3. A stone falls toward the ground. Is the momentum of the stone conserved? Is the momentum of the stone and the Earth together conserved?
:::
