---
title: A block on a slope
---

This section puts the two tools of the chapter together: the friction model of @sec:frc-friction and the parts of the weight of @sec:frc-slope-parts. With them we find the forces on a body at rest on a slope and the tilt at which it starts to slide. Then we find its motion once it slides. Each problem follows the method in five steps of @sec:snd-method, with an axis along the slope.

## A book at rest on a board

Take the book of @ex:frc-book-parts again, at rest on the board. Three bodies act on it. The Earth pulls it down with its weight. The board pushes on it in two ways: the normal force, at right angles to the board, and the friction of the board, along it. Which way does the friction point? Without friction the book would slide down the board. Static friction opposes this sliding, so it points up the slope, @fig:frc-rest-fbd.

::: figure fig:frc-rest-fbd {fig=s14-10-rest-fbd width=1}
The book of @ex:frc-book-rest at rest on the board. (a) The three forces on the book, each named by the body that exerts it, all to one scale. (b) The free-body diagram, to a larger scale, with the weight split into its two parts. Look at how the normal force matches the part across the slope, and the friction matches the part along it.
:::

The weight is neither along the slope nor across it, so we replace it by its two parts. Now each force lies along the slope or across it. The book does not move, so the forces along the slope balance, and so do the forces across it. Across the slope, the normal force balances the part of the weight across the slope: $F_N = F_\perp$. Along the slope, the friction balances the part of the weight along the slope: $F_{f,s} = F_\parallel$.

::: example ex:frc-book-rest (The friction on a book at rest)
The book of @ex:frc-book-parts, of mass \qty{2.0}{kg}, lies at rest on the board \qty{1.0}{m} long whose top is \qty{0.60}{m} high. Find the friction and the normal force on the book. How large must $\mu_s$ be at least?

Inputs: $m = \qty{2.0}{kg}$; $g = \const{g}$; $L = \qty{1.0}{m}$; $h = \qty{0.60}{m}$.

Estimate: the parts of the weight were about \qty{12}{N} and \qty{16}{N}, so the friction and the normal force are about the same.

*One body:* the book. *Its forces:* the weight, the normal force of the board and the friction of the board, @fig:frc-rest-fbd. *An axis:* along the slope, positive up the slope; a second axis across the slope. The base is
$$ d = \sqrt{L^2 - h^2} = \qty{0.80}{m} , $$
and the weight is $F_g = m g = \qty{19.62}{N}$.

*The sum and solve:* the book is at rest, so the net force is zero along each axis. Along the slope the friction balances the part of the weight along the slope:
$$ F_{f,s} = F_g \frac{h}{L} = \qty{11.772}{N} \approx \qty{12}{N} , $$
up the slope. Across the slope the normal force balances the other part:
$$ F_N = F_g \frac{d}{L} = \qty{15.696}{N} \approx \qty{16}{N} . $$
Static friction can be this large only if $F_{f,s} \le \mu_s F_N$, by @eq:frc-static. So $\mu_s$ must be at least
$$ \frac{F_{f,s}}{F_N} = \frac{h}{d} = 0.75 . $$

Units: the forces are in newtons, and the ratio of two forces has no unit, as a coefficient of friction must.

Check: the normal force, \qty{15.7}{N}, is less than the weight, \qty{19.6}{N}. The board carries only a part of the weight as a push at right angles to it.
:::

The normal force on a slope is less than the weight. This answers a question that Chapter 9 left open, about the scale on a slope of @fig:wgt-scale-slope. A bathroom scale on a slope pushes on you at right angles to its top, so it reads $F_\perp$ and not $F_g$. Take a slope that rises \qty{7}{m} over \qty{25}{m} of its length. Its base is \qty{24}{m}, so $d/L = 0.96$. For a person of \qty{70}{kg} the scale then reads \qty{67.2}{kg}. Friction on the shoes holds the person against the part along the slope.

## The tilt at which it slips

Now lift the top of the board slowly. The part of the weight along the slope grows, so the friction that holds the book must grow too. At the same time the part across the slope shrinks. So the normal force shrinks, and the limit of static friction, $\mu_s F_N$, shrinks with it. The friction needed and its limit meet at one tilt, @fig:frc-slip. Past this tilt the board cannot hold the book, and it slides.

::: figure fig:frc-slip {fig=s14-10-slip width=0.9}
The book of @ex:frc-book-rest, now on a board \qty{1.0}{m} long with $\mu_s = 0.50$, as the top of the board is lifted. The straight line is the friction needed to hold the book, $F_\parallel$. The curve is the limit of static friction, $\mu_s F_N$. Look at the point where they cross: the book slips there.
:::

At the slip the friction needed equals the limit: $F_g h/L = \mu_s F_g d/L$. Divide both sides by $F_g/L$:

$$ \mu_s = \frac{h}{d} . $$ {#eq:frc-slip}

This holds when the body starts at rest and the slope tilts slowly. The static friction must grow up to its limit, as in the model of @sec:frc-friction, and the body must slide and not tip over. For the book of @fig:frc-slip, with $\mu_s = 0.50$, the slip comes at $h/d = 0.50$. On a board \qty{1.0}{m} long this is a height of \qty{0.447}{m}, where both forces are \qty{8.77}{N}.

Does the tilt of the slip depend on the book? The weight and the length of the board cancel out of @eq:frc-slip. Only the tilt $h/d$ and the two surfaces matter. This answers the Predict of the chapter opening. Two books on top of each other have twice the weight. So they need twice the friction, but they also press twice as hard on the board. They slide at the same tilt as a single book of the same kind.

The slip condition is also a way to measure $\mu_s$. Tilt a board slowly until a body slides, and measure $h$ and $d$ with a ruler. @sec:frc-tilt-lab does this for three surfaces. Once the body slides, the friction drops to $\mu_k F_N$, which is less than the limit. So the body speeds up as it slides away. On a gentler slope a body that you start with a tap slides at a steady speed when $h/d = \mu_k$.

## Sliding down

A body that slides down a slope feels kinetic friction. It opposes the sliding, so it points up the slope. The net force along the slope is then the part of the weight along the slope minus the friction.

::: example ex:frc-slide-down (A parcel on a chute)
A parcel of mass \qty{4.0}{kg} slides down a straight chute \qty{2.5}{m} long that drops \qty{1.5}{m}, @fig:frc-slide-down. The coefficient of kinetic friction is $\mu_k = 0.30$. Find the acceleration of the parcel.

Inputs: $m = \qty{4.0}{kg}$; $g = \const{g}$; $L = \qty{2.5}{m}$; $h = \qty{1.5}{m}$; $\mu_k = 0.30$.

Estimate: without friction the acceleration would be $g h/L$, about \qty{6}{m/s^2}. Friction takes away a part of this.

*One body:* the parcel. *Its forces:* the weight, the normal force of the chute and the kinetic friction of the chute, up the slope. *An axis:* along the slope, positive down the slope. The base is
$$ d = \sqrt{L^2 - h^2} = \qty{2.0}{m} , $$
and the weight is $F_g = m g = \qty{39.24}{N}$. The part of the weight along the slope is
$$ F_\parallel = F_g \frac{h}{L} = \qty{23.544}{N} . $$
The parcel does not move across the chute, so the normal force balances the part across it:
$$ F_N = F_g \frac{d}{L} = \qty{31.392}{N} . $$
By @eq:frc-kinetic the friction is
$$ F_{f,k} = \mu_k F_N = \qty{9.4176}{N} . $$

*The sum:* $F_\text{net} = F_\parallel - F_{f,k} = \qty{14.1264}{N}$, down the slope.

*Solve:*
$$ a = \frac{F_\text{net}}{m} = \qty{3.5316}{m/s^2} \approx \qty{3.5}{m/s^2} , $$
down the slope.

Units: newtons divided by kilograms give $\mathrm{m/s^2}$.

Check: the answer is positive, so the parcel speeds up down the slope. It is less than the \qty{5.9}{m/s^2} that the parcel would have without friction.
:::

::: figure fig:frc-slide-down {fig=s14-10-slide-down width=1}
The parcel of @ex:frc-slide-down. (a) The three forces on the parcel as it slides down. The friction of the chute points up the slope, against the sliding. (b) The forces along the slope, laid flat. The part of the weight along the slope and the friction, head to tail, give the net force.
:::

The mass cancels here too. Write each force in terms of $m g$, and you find $a = g\,(h - \mu_k d)/L$. A heavy parcel and a light parcel of the same kind slide down with the same acceleration. This needs a parcel that starts to slide by itself. With $\mu_s$ above $h/d = 0.75$, the parcel would stay at rest on the chute.

## Pushing up a slope

To push a crate up a ramp, you push along the ramp. Now the crate slides up over the ramp. So the kinetic friction points down the slope, the same way as the part of the weight along the slope. Friction always opposes the sliding of the two surfaces over each other, not the push, @fig:frc-push-up.

::: example ex:frc-push-up (A crate pushed up a ramp)
A worker pushes a crate of mass \qty{30}{kg} up a ramp \qty{2.6}{m} long and \qty{1.0}{m} high, with a push $F$ along the ramp. The crate moves at a steady speed, and $\mu_k = 0.40$. Find the push.

Inputs: $m = \qty{30}{kg}$; $g = \const{g}$; $L = \qty{2.6}{m}$; $h = \qty{1.0}{m}$; $\mu_k = 0.40$.

Estimate: the weight is about \qty{300}{N}. The ramp rises about 0.4 of its length, so the part along the slope is a bit over \qty{100}{N}. Friction adds about as much again.

*One body:* the crate. *Its forces:* the weight, the normal force of the ramp, the friction of the ramp, down the slope, and the push, up the slope. *An axis:* along the slope, positive up the slope. The base is
$$ d = \sqrt{L^2 - h^2} = \qty{2.4}{m} , $$
and the weight is $F_g = m g = \qty{294.3}{N}$. The two parts of the weight are
$$ F_\parallel = F_g \frac{h}{L} = \qty{113.19}{N} , \qquad F_\perp = F_g \frac{d}{L} = \qty{271.66}{N} . $$
Across the slope the normal force balances $F_\perp$, so $F_N = \qty{271.66}{N}$. The friction is
$$ F_{f,k} = \mu_k F_N = \qty{108.66}{N} . $$

*The sum and solve:* the speed is steady, so the net force is zero (@law:inr-first-law). Along the slope the push balances the two forces down the slope:
$$ F = F_\parallel + F_{f,k} = \qty{221.86}{N} \approx \qty{220}{N} . $$

Units: each term is in newtons.

Check: the push is less than the weight, \qty{294}{N}, which you would need to lift the crate straight up. It is more than the \qty{113}{N} that a ramp without friction would need.
:::

::: figure fig:frc-push-up {fig=s14-10-push-up width=1}
The crate of @ex:frc-push-up. (a) A hand pushes the crate up the ramp, along its surface. (b) The four forces on the crate, to one scale. The friction of the ramp now points down the slope. (c) The forces along the slope, laid flat. The part of the weight along the slope and the friction, head to tail, are as long as the push.
:::

A ramp lets you raise a load with a force smaller than its weight, even with friction. The price is a longer path, which S15 turns into the idea of work. S15 also writes the parts of the weight with the angle of the slope. Chapter 13 joins two blocks by a rope over a pulley, with one block on a slope.

::: check chk:frc-on-a-slope
1. A box of weight \qty{10}{N} rests on a board with $h/L = 0.60$ and $d/L = 0.80$. Find the friction on it and the normal force.
2. A coin starts to slide when a board is \qty{0.30}{m} high over a base of \qty{0.60}{m}. Find $\mu_s$ between the coin and the board.
3. A coin of the same kind with twice the mass lies on the same board. At what tilt $h/d$ does it slide?
4. A box slides down a slope at a steady speed, and the slope has $h/d = 0.25$. Find $\mu_k$.
5. Which way does the friction of the ramp point when a crate is pushed up the ramp? Which way, when it slides down?
:::
