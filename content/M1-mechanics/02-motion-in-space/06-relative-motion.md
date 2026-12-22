---
title: Relative motion
---

You walk forward along the aisle of a train at $\qty{1.5}{m/s}$, and the train moves along a straight track at $\qty{25}{m/s}$. A friend on the platform sees you pass at $\qty{26.5}{m/s}$. Both numbers are right, because each one is a velocity relative to something: the first relative to the train, the second relative to the ground. Each velocity in the sections before this one was relative to the ground. This section changes from one frame to another frame that moves at constant velocity. It shows which quantities change and which do not.

## Two frames {#sec:two-frames}

A frame of reference is a body with an origin, a set of axes and a clock fixed to it. We use two frames. The frame S is fixed to the ground. The frame S' is fixed to the train, and it moves at the constant velocity $\mathbf{v}_0$ relative to S. At $t = 0$ the two origins are at the same point, and the axes of S' stay parallel to those of S. A prime marks a quantity that S' measures.

At the time $t$ the origin $O'$ of S' has moved through the displacement $\mathbf{v}_0 t$ from $O$. A body at the point $P$ has the position vector $\mathbf{r}$ from $O$ and $\mathbf{r}'$ from $O'$. The arrows add tip to tail, as in @sec:vectors-for-motion, so $\mathbf{r} = \mathbf{v}_0 t + \mathbf{r}'$.

::: definition def:galilean-transformation (Galilean transformation)
Let the frame S' move at the constant velocity $\mathbf{v}_0$ relative to the frame S, with parallel axes and with origins that agree at $t = 0$. The **Galilean transformation** gives the position and the time of an event in S' from its position and time in S:

$$ \mathbf{r}' = \mathbf{r} - \mathbf{v}_0 t, \qquad t' = t. $$ {#eq:galilean-transformation}
:::

The second equation says that the two frames share one time: a clock in the train and a clock on the platform agree. Newton took this as given. At the speeds of this book the error is far too small for a phone or a stopwatch to see. The [theory of relativity]{.idx key="relativity"} replaces @eq:galilean-transformation when speeds come near the speed of light.

## Velocities add {#sec:velocities-add}

Differentiate @eq:galilean-transformation with respect to $t$. The velocity $\mathbf{v}_0$ is constant, so the velocity of the body in S' is

$$ \mathbf{v}' = \mathbf{v} - \mathbf{v}_0. $$ {#eq:velocity-transformation}

Each frame measures its own velocity of the body, and both are correct. So a velocity is always the velocity relative to some frame. In this book, a velocity with no frame named is the velocity relative to the ground.

::: definition def:relative-velocity (Relative velocity)
The **relative velocity** of a body B with respect to a body A is the velocity of B in a frame that moves with A. If one frame measures the velocities $\mathbf{v}_\mathrm{A}$ and $\mathbf{v}_\mathrm{B}$, then

$$ \mathbf{v}_\mathrm{BA} = \mathbf{v}_\mathrm{B} - \mathbf{v}_\mathrm{A}. $$ {#eq:relative-velocity}
:::

Read $\mathbf{v}_\mathrm{BA}$ as "B relative to A". @eq:relative-velocity is @eq:velocity-transformation with $\mathbf{v}_0 = \mathbf{v}_\mathrm{A}$. Write it as $\mathbf{v}_\mathrm{B} = \mathbf{v}_\mathrm{BA} + \mathbf{v}_\mathrm{A}$: the velocity relative to the ground is the velocity relative to the train plus the velocity of the train. For the walk in the train, $1.5 + 25 = 26.5$, in metres per second. The rule holds for any directions, because velocities add as arrows, tip to tail, as displacements do. Two rules follow. First, $\mathbf{v}_\mathrm{AB} = -\mathbf{v}_\mathrm{BA}$: if you move forward relative to the train, the train moves backward relative to you. Second, for three bodies, $\mathbf{v}_\mathrm{CA} = \mathbf{v}_\mathrm{CB} + \mathbf{v}_\mathrm{BA}$. On the right, the inner letters are the same, and they drop out on the left.

## A boat across a river {#sec:boat-river}

Point a boat straight at the far bank and row, and you land downstream of the place you aimed at. The boat moves relative to the water, and the water moves relative to the ground. The velocity of the boat relative to the ground is the sum of the two.

::: example ex:boat-river (The heading of a boat across a river)
A river is $d = \qty{60}{m}$ wide, and its water flows at $u = \qty{1.5}{m/s}$, the same at all points. A boat moves at $v' = \qty{2.5}{m/s}$ relative to the water. In which direction must the boat head to cross the river at right angles to the banks, and how long does it take?

*Estimate.* The boat must head a little upstream, so its speed across is a little less than $\qty{2.5}{m/s}$. The crossing takes a little more than $d/v' = \qty{24}{s}$.

*Solution.* Take $\hat{\mathbf{x}}$ downstream along the bank and $\hat{\mathbf{y}}$ across the river. The water has the velocity $\mathbf{u}$, of size $u$ along $\hat{\mathbf{x}}$. The boat heads at the angle $\phi$ upstream from the line across, so its velocity $\mathbf{v}'$ relative to the water has the components $-v'\sin\phi$ along $\hat{\mathbf{x}}$ and $v'\cos\phi$ along $\hat{\mathbf{y}}$. Its velocity $\mathbf{v}$ relative to the ground is the sum of $\mathbf{v}'$ and $\mathbf{u}$, as @fig:boat-river shows. For a path straight across, the $x$ component of $\mathbf{v}$ is zero: $u - v'\sin\phi = 0$. So $\sin\phi = u/v' = 0.6$, and

$$ \phi = \arcsin(u/v') = 36.9^\circ. $$

The speed across is

$$ v_y = \sqrt{v'^2 - u^2} = \qty{2.0}{m/s}, $$

and the crossing takes $t = d/v_y = \qty{30}{s}$.

*Check.* If the boat heads straight across, its speed across is $v'$, and the crossing takes the shortest time, $t = d/v' = \qty{24}{s}$. But the water carries it downstream by $x = u d/v' = \qty{36}{m}$. If $u > v'$, $\sin\phi$ would have to be larger than 1: a boat slower than the current cannot cross straight. @exr:river-least-drift asks where it lands at best.
:::

::: figure fig:boat-river {fig=m1-02-boat-river width=0.75}
The boat of @ex:boat-river. Its velocity $\mathbf{v}'$ relative to the water points $36.9^\circ$ upstream. The velocity $\mathbf{u}$ of the water carries it downstream. The sum $\mathbf{v} = \mathbf{v}' + \mathbf{u}$ points straight across the river, at $\qty{2.0}{m/s}$. The arrows are to scale.
:::

## Rain on a moving car {#sec:rain-on-car}

When a car stops in the rain, the drops fall straight down past the side windows. When it moves, they hit the windscreen and leave slanting streaks on the side windows. The rain does not change. The frame does.

::: example ex:rain-on-car (Rain seen from a moving car)
In still air, a raindrop of diameter $\qty{2.0}{mm}$ falls at a steady $\qty{6.49}{m/s}$ [@gunn1949]; Chapter 4 explains why it has a steady speed. Take $v_\mathrm{R} = \qty{6.5}{m/s}$ straight down and no wind. A car drives on a level road at $v_\mathrm{C} = \qty{25}{m/s}$, which is $\qty{90}{km/h}$. Find the velocity of the drops relative to the car.

*Solution.* Take $\hat{\mathbf{x}}$ in the direction of the car and $\hat{\mathbf{y}}$ up. Relative to the ground, the drop has the velocity $\mathbf{v}_\mathrm{R}$, of size $v_\mathrm{R}$ along $-\hat{\mathbf{y}}$, and the car has the velocity $\mathbf{v}_\mathrm{C}$, of size $v_\mathrm{C}$ along $\hat{\mathbf{x}}$. By @eq:relative-velocity, the drop moves relative to the car at

$$ \mathbf{v}_\mathrm{RC} = \mathbf{v}_\mathrm{R} - \mathbf{v}_\mathrm{C} = -v_\mathrm{C}\,\hat{\mathbf{x}} - v_\mathrm{R}\,\hat{\mathbf{y}}, $$

backward and down, as @fig:rain-on-car shows. Its size is

$$ v_\mathrm{RC} = \sqrt{v_\mathrm{C}^2 + v_\mathrm{R}^2} = \qty{25.8}{m/s}, $$

and it makes the angle $\beta = \arctan(v_\mathrm{C}/v_\mathrm{R}) = 75.4^\circ$ with the vertical. In the frame of the car the rain comes from the front at only $14.6^\circ$ above the horizontal. So the drops hit the windscreen, and the streaks on a side window slant back at about $75^\circ$ from the vertical.

*Check.* At $v_\mathrm{C} = 0$ the angle is zero and the rain falls straight down. As $v_\mathrm{C}$ grows, $\beta$ goes toward $90^\circ$. The air that flows round the car also pushes on the drops near the glass, so a real streak need not have exactly this angle.
:::

::: figure fig:rain-on-car {fig=m1-02-rain-on-car width=0.9}
Left: in the frame of the ground the drops fall straight down at $\qty{6.5}{m/s}$, and the car moves at $\qty{25}{m/s}$. Right: in the frame of the car the drops move at $\mathbf{v}_\mathrm{RC} = \mathbf{v}_\mathrm{R} - \mathbf{v}_\mathrm{C}$, at $75.4^\circ$ from the vertical, and hit the windscreen. The arrows are to scale.
:::

## The same acceleration {#sec:same-acceleration}

The two frames measure different positions and different velocities. They measure the same acceleration.

::: proposition prop:same-acceleration (Frames in uniform motion measure the same acceleration)
If the frame S' moves at a constant velocity relative to the frame S, then a body has the same acceleration in both frames: $\mathbf{a}' = \mathbf{a}$.
:::

::: proof
The two frames share one time, by @eq:galilean-transformation. Differentiate @eq:velocity-transformation with respect to it. The derivative of the constant $\mathbf{v}_0$ is zero, so $\mathbf{a}' = \dot{\mathbf{v}}' = \dot{\mathbf{v}} = \mathbf{a}$.
:::

A passenger in a train that moves at a constant velocity holds a ball at rest and lets it go. In the frame of the train the ball starts at rest and falls straight down with the acceleration $\mathbf{g}$. It lands on the floor under the hand. In the frame of the ground the ball starts with the velocity of the train, horizontal. It is a projectile launched horizontally, as in @sec:projectiles, and its path is a parabola. @fig:galilean-frames shows the two views. The two observers do not agree on the velocity or on the path. They agree on the acceleration $\mathbf{g}$ and on the point of the floor where the ball lands. They also agree on the time of the fall, $\sqrt{2h/g}$ for a fall through the height $h$. This is also the secret of @fig:opening-two-balls: the thrown ball and the dropped ball are the same experiment seen from two frames.

::: figure fig:galilean-frames {fig=m1-02-galilean-frames interactive=galilean-frames width=1}
A ball dropped from a height of $\qty{1.25}{m}$ in a train that moves at $\qty{3.0}{m/s}$, with its position every $\qty{0.1}{s}$. Left: in the frame of the train it falls straight down. Right: in the frame of the ground it moves on a parabola, and the train moves with it. In both frames the ball lands under the hand, after $\qty{0.50}{s}$. In the moving figure you set the speed of the train.
:::

@prop:same-acceleration needs a constant $\mathbf{v}_0$. If the train speeds up or brakes, with the acceleration $\mathbf{a}_0$, the same steps give $\mathbf{a}' = \mathbf{a} - \mathbf{a}_0$. A ball dropped in a braking train lands ahead of the point under the hand. Chapter 3 uses @prop:same-acceleration: the laws of motion speak of accelerations, so they take the same form in all frames that move at constant velocity relative to each other. Chapter 13 treats frames that accelerate or turn.

::: check chk:relative-motion
1. Car A drives east at $\qty{20}{m/s}$ and car B drives west at $\qty{15}{m/s}$ on the same road. Find the velocity of B relative to A, and of A relative to B.
2. The frame S' moves at $\qty{3.0}{m/s}$ along $\hat{\mathbf{x}}$ relative to S. A body has the velocity $(5.0, 4.0)\ \mathrm{m/s}$ and the acceleration $(0, -9.8)\ \mathrm{m/s^2}$ in S. Find its velocity and its acceleration in S'.
3. In a train that moves at a constant velocity, you throw a ball straight up. Where does it come down? Describe its path in the frame of the ground.
:::
