---
title: Mass and where it is
---

Hold a broom by the end of its handle and swing it from side to side. Then hold it at its middle and do the same. The broom has the same mass both times, but it is much harder to swing about the end. The heavy brush is then far from your hand. Why does the place of the mass matter, and by how much?

## One small body

Take one small body of mass $m$ on a light rod, @fig:moi-point. The rod turns about an axle with no friction, at a distance $r$ from the body. A light rod has so little mass that we leave it out. Push the body with a force $F$ along its circular path, at right angles to the rod. The rod also pulls on the body, but this pull is along the rod, at right angles to the path. So only $F$ changes the speed of the body along its path.

::: figure fig:moi-point {fig=s15-11-point width=0.45}
One small body of mass $m$ on a light rod that turns about an axle, at a distance $r$ from it. The push $F$ acts along the path of the body, at right angles to the rod. Look at the two places where $r$ comes in: the lever and the path.
:::

Three results of earlier chapters now fit together. Newton's second law, @eq:snd-second-law, gives the tangential acceleration of the body:
$$ a_t = \frac{F}{m} . $$
The angular acceleration of the rod follows from $a_t = \alpha r$, @eq:rot-tangential, with the angle in radians (math3:S19, Chapter 6). The torque of the push about the axle is $\tau = F r$, @eq:trq-torque, because the push is at right angles to the rod. Put the three together:
$$ \alpha = \frac{a_t}{r} = \frac{F}{m r} = \frac{F r}{m r^2} = \frac{\tau}{m r^2} . $$

The torque on the top of the fraction causes the turn. The product $m r^2$ on the bottom resists it, as the mass resists a push in $a = F/m$. One factor of $r$ comes from the lever: a given torque gives a smaller force on a body far from the axis. The other factor comes from the path: the same $\alpha$ needs a larger tangential acceleration $a_t = \alpha r$ far from the axis. Both effects make a body far out harder to turn.

The product $m r^2$ is the **moment of inertia** of the body about the axis [@urone2022, Section 10.3]:
$$ I = m r^2 . $$ {#eq:moi-point}
Its unit is the kilogram metre squared, $\mathrm{kg\,m^2}$. The moment of inertia measures how hard a body is to turn, as the mass measures how hard it is to push. With it, the result above reads $\alpha = \tau/I$. @sec:moi-second-law makes this a general law for a whole body, with the net torque.

## Several bodies

Now put several small bodies on the same light rod, or in the same rigid frame. All of them turn together, with the same $\alpha$. Each body needs its own torque $m r^2 \alpha$, so the torques add up. The moments of inertia then add up too [@ling2016, Section 10.4]:
$$ I = m_1 r_1^2 + m_2 r_2^2 + \dots $$ {#eq:moi-sum}

Each term uses the distance of one body from the axis. A body on the axis has $r = 0$, so it adds nothing: it turns on the spot and does not move along a path. A body twice as far out adds four times as much. So the same body has a different moment of inertia about a different axis. A moment of inertia always belongs to a body and an axis together.

::: example ex:moi-dumbbell (A dumbbell about two axes)
Two small masses sit at the ends of a light rod. Find the moment of inertia about an axis through the middle of the rod, and about an axis through one end. Both axes are at right angles to the rod.

Inputs: two masses of \qty{1.0}{kg}; a rod \qty{0.60}{m} long.

Estimate: about the middle, each mass is \qty{0.3}{m} from the axis, and $0.3^2$ is about 0.1. Two masses give about \qty{0.2}{kg m^2}.

*About the middle.* Each mass is at $r = \qty{0.30}{m}$. By @eq:moi-sum,
$$ I = \qty{1.0}{kg} \times (\qty{0.30}{m})^2 + \qty{1.0}{kg} \times (\qty{0.30}{m})^2 = \qty{0.18}{kg m^2} . $$

*About one end.* One mass is on the axis, at $r = 0$. The other is at $r = \qty{0.60}{m}$:
$$ I = \qty{1.0}{kg} \times 0^2 + \qty{1.0}{kg} \times (\qty{0.60}{m})^2 = \qty{0.36}{kg m^2} . $$

Units: a mass times a length squared gives $\mathrm{kg\,m^2}$.

Check: the masses and the rod are the same both times, but $I$ about one end is twice as large. The mass on the axis adds nothing, and the other mass is twice as far out, so its share is four times as large. If both masses sat on the axis, $I$ would fall to zero.
:::

In the moving version of @fig:moi-dumbbell, you can slide the masses along the rod. A fixed torque turns the dumbbell, and you can watch $I$ and the time of a quarter turn change.

::: figure fig:moi-dumbbell {fig=s15-11-dumbbell width=0.85 interactive=moi-dumbbell}
The dumbbell of @ex:moi-dumbbell: two masses of \qty{1.0}{kg} on a light rod \qty{0.60}{m} long. (a) About the middle, each mass is \qty{0.30}{m} from the axis, and $I = \qty{0.18}{kg m^2}$. (b) About one end, one mass is on the axis, and $I = \qty{0.36}{kg m^2}$. Look at the distance of each mass from the axis.
:::

## The tightrope walker

A walker on a high wire often carries a long pole, @fig:moi-walker. Think of the wire as an axis. When the walker leans a little to one side, gravity gives a torque about the wire, and the walker starts to tip. The pole is long, so much of its mass is far from the wire. The walker and the pole together then have a large moment of inertia about the wire. The same small torque gives only a small angular acceleration. The tip grows slowly, and the walker has time to correct it with a small move of the arms.

::: figure fig:moi-walker {fig=s15-11-walker width=0.7}
A walker on a wire seen from the front, with the wire end on as the axis. The walker holds a long pole across the body. Look at how far the ends of the pole are from the wire, compared with the body.
:::

A rough estimate shows the size of the effect. The numbers here are round values, not data. Treat the walker as \qty{70}{kg} at about \qty{1.0}{m} above the wire, which gives $I \approx \qty{70}{kg m^2}$. Take a pole of \qty{10}{kg} and \qty{10}{m} long, held at its middle. Its mass is spread from the middle out to \qty{5}{m}, and the far parts count more. So each half, of \qty{5}{kg}, counts as if it were about \qty{3}{m} from the wire. The pole then adds about $2 \times \qty{5}{kg} \times (\qty{3}{m})^2 = \qty{90}{kg m^2}$. This leaves out the height of the pole above the wire, which would add a little more. The pole has a seventh of the mass of the walker, but it more than doubles the moment of inertia. The same torque now gives less than half the angular acceleration.

The moment of inertia grows with the mass, and faster with the distance from the axis. Twice the mass doubles it, but twice the distance makes it four times as large. Real bodies are not a few small masses, though. @sec:moi-shapes gives the moment of inertia of a ring, a disc, a ball and a rod, in which the mass is spread out.

::: check chk:moi-mass-and-place
1. A small body of \qty{0.20}{kg} sits on a light rod, \qty{0.50}{m} from the axis. Find its moment of inertia about the axis.
2. The body of question 1 moves out to \qty{1.0}{m} from the axis. Find the factor by which its moment of inertia changes.
3. A light frame holds three small bodies: \qty{2.0}{kg} at \qty{0.10}{m} from the axis, \qty{1.0}{kg} at \qty{0.20}{m}, and \qty{0.50}{kg} on the axis. Find the moment of inertia of the frame about the axis.
4. A torque of \qty{0.090}{N m} acts on the dumbbell of @ex:moi-dumbbell. Find its angular acceleration about the middle and about one end.
5. A walker can carry a long light pole or a short heavy bar of the same mass. Say which one helps more with the balance, and why.
:::
