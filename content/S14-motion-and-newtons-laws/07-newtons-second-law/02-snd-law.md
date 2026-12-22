---
title: The second law
---

The class experiment of @sec:snd-pull-and-response found one rule: the acceleration of the cart is proportional to the pull divided by the mass. This section states the rule as a law, says when it holds, and uses it to define the unit of force.

## The law

In the class experiment the pull of the string was not the only force on the cart. The pull of the Earth and the push of the track acted on it too, but they were up and down, and they balanced. We left the small friction out. So the pull of the string was the net force on the cart (@sec:inr-force). A body in general has many forces on it, and its acceleration follows their sum. Measurements on carts, cars, balls and planets all agree with one law.

::: law law:snd-second-law (Newton's second law) {evidence=lab:snd-band-cart lean="none: an empirical law; the evidence is the class cart of section 1, the band and cart of the lab, and every body whose forces and acceleration are measured"}
In an inertial frame, the acceleration of a body has the direction of the net force on it. The size of the acceleration is the size of the net force divided by the mass of the body.
:::

For a motion on one line, with the net force and the acceleration both counted positive in the same direction, the law is
$$ F_\text{net} = m a. $$ {#eq:snd-second-law}
This statement is **Newton's second law**. In it $F_\text{net}$ is the net force on the body in newtons, $m$ is its mass in kilograms, and $a$ is its acceleration in $\mathrm{m/s^2}$. Newton gave a law of this kind in words in his *Principia* of 1687 [@newton1999]. The form $F_\text{net} = m a$ came later, but it says the same thing for a body of fixed mass.

Read the conditions of the law with care.

- The force is the net force. It is the sum of all the forces on the body, each with its sign (@eq:inr-net-line), not the largest force or the force that we see. A push of \qty{10}{N} on a box against a friction of \qty{4}{N} gives the box the acceleration of a net force of \qty{6}{N}.
- The forces act on one body, and $m$ is the mass of that body. A force that the body exerts on something else does not count. Chapter 8 shows how to pick out the forces on one body.
- The acceleration is measured in an inertial frame (@sec:inr-frames). In a bus that brakes, a cart on the floor speeds up toward the front with no net force on it. The law does not hold in the frame of the bus.
- The mass stays the same. A cart, a car or a ball keeps its mass while it moves. A rocket that burns its fuel loses mass as it goes, and it needs more care.

## The direction of the acceleration

A force has a direction, and so has an acceleration. In vector form the law is
$$ \mathbf{F}_\text{net} = m\mathbf{a}. $$
A mass is a positive number. So $\mathbf{a}$ points the same way as $\mathbf{F}_\text{net}$, and it is $1/m$ times as long. The acceleration has the direction of the net force, and not the direction of the velocity.

@fig:snd-law-picture shows three cases. In (a) a puck slides across the page, and a net force pushes it toward the right. Its acceleration points to the right, not along its motion, so its path bends to the right. In (b) a cart rolls to the right, and the net force on it points to the left. Its acceleration points to the left too, so the cart slows down, as in @sec:acc-changing-velocity. In (c) the forces on the cart balance. The net force is zero, and so is the acceleration.

::: figure fig:snd-law-picture {fig=s14-07-law-picture width=1}
The second law as a picture. The open arrow is the velocity, the solid arrows are forces, and the thin arrow is the acceleration. (a) A net force across the motion. (b) A net force against the motion. (c) Forces that balance.
:::

## The first law as a special case

Put $F_\text{net} = 0$ into the second law. Then $m a = 0$, and since the mass is not zero, $a = 0$. A body with no net force on it keeps its velocity. This is the first law (@law:inr-first-law), and case (c) of @fig:snd-law-picture shows it. So the second law contains the first. The first law still has its own job: it picks out the frames in which the second law holds, the inertial frames of @sec:inr-frames.

## The newton

The force sensor of the class experiment read its forces in newtons. Where does this unit come from? @sec:inr-force used a spring scale to measure a force, and said that this chapter would define the newton. The second law gives the definition. We choose the unit of force so that the law has no extra number in it. One **newton** (\qty{1}{N}) is the net force that gives a mass of \qty{1}{kg} an acceleration of \qty{1}{m/s^2}.

So $\qty{1}{N} = \qty{1}{kg\,m/s^2}$, as @sec:msr-units said. @fig:snd-newton shows the definition at work. A net force of \qty{1}{N} acts on a body of \qty{1}{kg} that starts from rest. After each second its velocity is \qty{1}{m/s} larger. A spring scale or a force sensor reads in newtons because its scale has been set against forces known in this unit.

::: figure fig:snd-newton {fig=s14-07-newton width=1}
The definition of the newton. A net force of 1 N acts on a body of 1 kg on ice with no friction. The pictures are at equal steps of time, and the open arrows show the velocity.
:::

The newton is a small force. In @sec:inr-force a hand holds a small apple of \qty{100}{g} still with a push of about \qty{1}{N}.

## A check of the units

Each side of @eq:snd-second-law has the same unit: on the right a kilogram times a metre per second squared, which is a newton. So a newton divided by a kilogram is a metre per second squared:
$$ \frac{\qty{1}{N}}{\qty{1}{kg}} = \frac{\qty{1}{kg\,m/s^2}}{\qty{1}{kg}} = \qty{1}{m/s^2}. $$
When you find an acceleration from $a = F_\text{net} / m$, the unit of your answer must come out as $\mathrm{m/s^2}$. If it does not, there is an error in the working.

The units also explain the slopes of @sec:snd-pull-and-response. The slope of the graph of $a$ against $F$ was \qty{1.98}{m/s^2} for each newton, which is $1.98$ for each kilogram. By the second law it should be $1/m = 1/(\qty{0.500}{kg}) = 2.00$ for each kilogram, and the two agree within the errors.

::: example ex:snd-car-acceleration (The acceleration of a car)
A car of mass $m = \qty{1200}{kg}$ starts from rest on a level road. The forward push of the road on its tyres is $F_1 = \qty{3400}{N}$. The drag of the air and the other backward forces add up to $F_2 = \qty{400}{N}$ (made-up values). Find the acceleration of the car, and the time it needs to reach \qty{100}{km/h} if the forces stay the same.

Take the direction of motion as positive, as in @fig:snd-car-forces. The weight of the car and the push of the road up balance, so only the forces along the road count. The net force is
$$ F_\text{net} = F_1 - F_2 = \qty{3000}{N}, $$
forward. By the second law, @eq:snd-second-law,
$$ a = F_\text{net} / m = \qty{2.5}{m/s^2}, $$
forward, the direction of the net force. The final speed is $v = \qty{100}{km/h} = \qty{27.8}{m/s}$. From @eq:acc-v with $v_0 = 0$, the time is
$$ t = v / a = \qty{11.1}{s}. $$

Check: the unit of $F_\text{net}/m$ is N/kg, which is $\mathrm{m/s^2}$. A real car takes a little longer, because the drag of the air grows as the car speeds up (Chapter 11).
:::

::: figure fig:snd-car-forces {fig=s14-07-law-car width=1}
The forces on the car of @ex:snd-car-acceleration, each named by the body that exerts it. The two forces along the road are to scale; the two up and down forces are equal and not to scale. The net force and the acceleration point forward.
:::

::: check chk:snd-law
1. State Newton's second law in words, with its conditions.
2. A net force of \qty{6.0}{N} acts on a box of \qty{3.0}{kg}. Find the acceleration of the box.
3. A cart rolls to the right and slows down. In which direction is the net force on it? Explain with the second law.
4. Show that \qty{1}{N/kg} is the same unit as \qty{1}{m/s^2}.
5. A ball thrown straight up is at rest for an instant at the top of its path. Is the net force on it zero at that instant? Explain.
:::
