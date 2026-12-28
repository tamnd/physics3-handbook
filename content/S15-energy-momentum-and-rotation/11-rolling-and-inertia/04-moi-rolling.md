---
title: Rolling
---

Let a ball roll down a board, and let a block slide down a smooth board of the same height beside it. The block reaches the bottom first, though both lose the same height. The ball moves forward and turns at the same time, and its turning takes a share of the energy. This section finds that share, and the winner of the race.

## Rolling without slipping

A wheel that rolls along the ground has two motions at once. Its centre moves forward with the speed $v$, and the wheel turns about its centre with the angular velocity $\omega$. A wheel **rolls without slipping** when the point that touches the ground is at rest for an instant [@ling2016, Section 11.1]. A tyre that grips the road rolls in this way.

Each point of the wheel adds the two motions. Seen from the centre, the turn moves each point of the rim at the speed $\omega r$, along the rim, by @eq:rot-speed. At the bottom point, the turn moves the rim backward while the centre moves forward. This point is at rest only when the two speeds are equal:
$$ v = \omega r . $$ {#eq:moi-rolling}

At the top, both motions point forward, so the top moves at $v + \omega r = 2v$, @fig:moi-rolling-wheel. In one turn, the wheel moves forward by its circumference $2\pi r$. The formula looks like @eq:rot-speed, but here $v$ is the speed of the centre over the ground. As in Chapter 10, $\omega$ is in rad/s (math3:S19, Chapter 6).

::: figure fig:moi-rolling-wheel {fig=s15-11-rolling-wheel width=0.9}
A wheel that rolls to the right without slipping, seen from the ground. (a) The motion of the centre moves every point at $v$. (b) The turn about the centre moves the top forward and the bottom back, each at $\omega r$. (c) Their sum, with $v = \omega r$: the top moves at $2v$, and the bottom point is at rest for an instant.
:::

On a slope, static friction at the bottom point keeps the wheel from skidding. Its torque about the centre makes the wheel turn faster as it rolls down. In the ground frame, this friction does no work, because the point where it acts does not move while it acts. So the mechanical energy is conserved, as in @sec:cen-mechanical-energy, if the body does not slip and air drag is small.

## The energy of a turning body

A turning body has kinetic energy, even when its centre stays still. Each small piece of mass $m$ at the distance $r$ from the axis moves at $\omega r$, by @eq:rot-speed. By @eq:kpe-kinetic, its kinetic energy is $\frac{1}{2} m (\omega r)^2 = \frac{1}{2} m r^2 \omega^2$. All the pieces share one $\omega$, so the sum over the pieces is $\frac{1}{2}\omega^2$ times the sum of their $m r^2$. That sum is $I$, by @eq:moi-sum. So a body that turns about a fixed axis has the **rotational kinetic energy** [@urone2022, Section 10.4]
$$ K_\text{rot} = \frac{1}{2} I\omega^2 . $$ {#eq:moi-krot}

This has the form of $\frac{1}{2} m v^2$, with $I$ for $m$ and $\omega$ for $v$, as in @tbl:moi-twins. The disc of @ex:moi-pulley, with $I = \qty{0.0050}{kg m^2}$, has \qty{4.0}{J} when it turns at \qty{40}{rad/s}.

A rolling body has both kinds. Its kinetic energy is the kinetic energy of the motion of the centre plus the rotational kinetic energy about the centre:
$$ K = \frac{1}{2} m v^2 + \frac{1}{2} I\omega^2 . $$
Here the sum is taken as given; at university level, M1 shows why the two parts add. For rolling without slipping, $\omega = v/r$, so $\frac{1}{2} I\omega^2 = \frac{1}{2} m v^2 \times I/(m r^2)$. Then
$$ K = \frac{1}{2} m v^2 \left(1 + \frac{I}{m r^2}\right) . $$
The number $I/(m r^2)$ is one number for each shape, from @tbl:moi-shapes. It is also the ratio of the rotational part to the part of the centre. A ring, with $I/(m r^2) = 1$, puts half of its kinetic energy into turning. A solid ball, with 0.4, puts in less.

## Rolling down a slope

::: derivation der:moi-rolling-speed (The speed of a body that rolls down a slope)
A body of mass $m > 0$ and radius $r > 0$, with the moment of inertia $I \ge 0$ about its axis, starts from rest and rolls without slipping down a height $h > 0$. Air drag and the squash of the body and the board are small, so the mechanical energy is conserved, @eq:cen-conservation.

Take the level of zero at the bottom. At the top, $K = 0$ and $U_g = m g h$, by @eq:kpe-gravity. At the bottom, $U_g = 0$, and $K$ is the rolling kinetic energy above. So
$$ m g h = \frac{1}{2} m v^2 \left(1 + \frac{I}{m r^2}\right) . $$
Divide both sides by $m$, which is not zero, and then by $\frac{1}{2}(1 + I/(m r^2))$, which is positive:
$$ v^2 = \frac{2 g h}{1 + I/(m r^2)} . $$
The speed is the positive square root (math3:S15, Chapter 2):
$$ v = \sqrt{\frac{2 g h}{1 + I/(m r^2)}} . $$ {#eq:moi-rolling-speed}
:::

The mass and the radius do not appear on their own; only the number $I/(m r^2)$ does. So all bodies of one shape reach the same speed, whatever their mass and size. A block that slides with no friction does not turn, and $I = 0$ gives $v = \sqrt{2 g h}$, as in Chapter 4. A larger $I/(m r^2)$ gives a smaller speed, because more of the energy goes into turning.

On a board of length $L$ at the angle $\theta$, a body that has rolled a distance $d$ along it has lost the height $d\sin\theta$. By @eq:moi-rolling-speed, $v^2$ then grows in proportion to $d$. By S14's @eq:acc-v2, $v^2 = 2 a d$ from rest, so the acceleration is constant [@ling2016, Section 11.1]:
$$ a = \frac{g\sin\theta}{1 + I/(m r^2)} . $$ {#eq:moi-slope-a}

With $I = 0$, this is @eq:fan-smooth for a smooth slope. From rest, @eq:acc-x gives $L = \frac{1}{2} a t^2$, so the time to roll the whole board is $t = \sqrt{2L/a}$.

::: example ex:moi-ball (A ball rolls down)
A solid ball starts from rest and rolls without slipping down a board, and it loses \qty{0.50}{m} of height. Find its speed at the bottom, and compare a block that slides down the same height with no friction.

Inputs: $h = \qty{0.50}{m}$; $I/(m r^2) = 0.4$ for a solid ball, by @tbl:moi-shapes.

Estimate: $2 g h$ is about 10, and 10 divided by 1.4 is about 7. Its square root is a little under 3, so $v$ is about \qty{2.6}{m/s}.

*The ball.* By @eq:moi-rolling-speed,
$$ v = \sqrt{\frac{2 g h}{1 + I/(m r^2)}} = \sqrt{\frac{2 \times \qty{9.81}{m/s^2} \times \qty{0.50}{m}}{1.4}} = \qty{2.65}{m/s} . $$

*The block.* With $I = 0$, $v = \sqrt{2 \times \qty{9.81}{m/s^2} \times \qty{0.50}{m}} = \qty{3.13}{m/s}$.

*The share of turning.* The rotational part is $0.4/1.4 = 0.286$ of the kinetic energy. So about 29 % of $m g h$ goes into turning.

Units: $\sqrt{(\mathrm{m/s^2}) \times \mathrm{m}} = \sqrt{\mathrm{m^2/s^2}} = \mathrm{m/s}$; the number $I/(m r^2)$ has no unit.

Check: $\qty{2.65}{m/s} / \qty{3.13}{m/s} = 0.845$, and $\sqrt{1/1.4} = 0.845$ too. The ball is slower, since part of its energy is in turning.
:::

::: example ex:moi-board (A ring and a disc on a board)
A ring and a solid disc start from rest at the top of a board \qty{1.5}{m} long at 10° to the level, and roll without slipping. Find the height of the board and the time each body takes to reach the bottom.

Inputs: $L = \qty{1.5}{m}$; $\theta = 10^\circ$; $I/(m r^2) = 1$ for the ring and 0.5 for the disc, by @tbl:moi-shapes.

Estimate: $\sin 10^\circ$ is about 0.17, so $g\sin\theta$ is about \qty{1.7}{m/s^2}. The ring gets half of it, about \qty{0.85}{m/s^2}. Then $t = \sqrt{3/0.85}$, about $\sqrt{3.5}$, or a little under \qty{2}{s}.

*The height.* This angle is in degrees, so set the calculator to degrees for this sine: $\sin 10^\circ = 0.1736$. Then
$$ h = L\sin\theta = \qty{1.5}{m} \times 0.1736 = \qty{0.260}{m} . $$

*The accelerations.* By @eq:moi-slope-a,
$$ a = \frac{\qty{9.81}{m/s^2} \times 0.1736}{1 + 1} = \qty{0.852}{m/s^2} \quad \text{(ring)} , \qquad a = \frac{\qty{9.81}{m/s^2} \times 0.1736}{1 + 0.5} = \qty{1.135}{m/s^2} \quad \text{(disc)} . $$

*The times.* With $t = \sqrt{2L/a}$, the ring takes
$$ t = \sqrt{\frac{2 \times \qty{1.5}{m}}{\qty{0.852}{m/s^2}}} = \qty{1.88}{s} , $$
and the disc takes $\sqrt{2 \times \qty{1.5}{m} / \qty{1.135}{m/s^2}} = \qty{1.63}{s}$.

Units: $\sqrt{\mathrm{m}/(\mathrm{m/s^2})} = \sqrt{\mathrm{s^2}} = \mathrm{s}$.

Check: the ring ends at $v = a t = \qty{0.852}{m/s^2} \times \qty{1.88}{s} = \qty{1.60}{m/s}$. @eq:moi-rolling-speed with $h = \qty{0.260}{m}$ gives $\sqrt{2 \times 9.81 \times 0.260/2} = \qty{1.60}{m/s}$ too. A block that slides with no friction, with $I = 0$, would take \qty{1.33}{s}, less than both.
:::

::: example ex:moi-two-cans (Two cans of soup)
A can of thick soup of \qty{400}{g} and a can of \qty{200}{g} of the same shape roll from rest down the board of @ex:moi-board. Thick soup turns with the can, so both have $I/(m r^2) = 0.5$. Which can wins?

Inputs: $m = \qty{0.400}{kg}$ and \qty{0.200}{kg}; $h = \qty{0.260}{m}$; $I/(m r^2) = 0.5$.

Estimate: the mass cancels in @eq:moi-rolling-speed, so the race is a tie.

*The energy.* The heavy can starts with $m g h = \qty{0.400}{kg} \times \qty{9.81}{m/s^2} \times \qty{0.260}{m} = \qty{1.02}{J}$, and the light can with \qty{0.51}{J}.

*The speed.* For both cans, $v = \sqrt{2 \times \qty{9.81}{m/s^2} \times \qty{0.260}{m} / 1.5} = \qty{1.84}{m/s}$.

Units: $\mathrm{kg} \times (\mathrm{m/s^2}) \times \mathrm{m} = \mathrm{J}$.

Check: the heavy can has twice the energy to share among twice the mass: $\frac{1}{2} \times \qty{0.400}{kg} \times (\qty{1.84}{m/s})^2 \times 1.5 = \qty{1.02}{J}$. The cans tie.
:::

## The race of the four bodies

The opening raced four bodies: a full can of a thin drink, a solid ball, an empty can and a ring. @eq:moi-slope-a puts them in order by $I/(m r^2)$ and nothing else. The empty can is a thin wall with two ends. Its ends hold about a fifth of its metal and are discs, so its $I/(m r^2)$ is a little less than 1, about 0.9. In the full can, the thin drink hardly turns on a short run, so @sec:moi-shapes gave it a rough value of about 0.04. The ball has 0.4, and the ring has 1.

@fig:moi-energy-bars shows where the energy goes at the bottom. Each body starts with the same $m g h$ for each kilogram. The full can puts about 4 % of it into turning, the ball 29 %, the empty can 47 % and the ring 50 %. The rest moves the centre down the board.

::: figure fig:moi-energy-bars {fig=s15-11-energy-bars width=0.85}
The kinetic energy at the bottom of the board for the four bodies, each from the same $m g h$, the dashed line. Each pair of bars shows the kinetic energy of the motion of the centre, $\frac{1}{2} m v^2$, and the rotational kinetic energy $K_\text{rot}$. The number under each pair is $I/(m r^2)$.
:::

So the full can wins, then the ball, and the empty can and the ring come last, close together. On the board of @ex:moi-board, the full can takes about \qty{1.35}{s}. At that moment, the ball has rolled \qty{1.11}{m}, the empty can \qty{0.82}{m} and the ring \qty{0.78}{m}, @fig:moi-race. In the moving version, you can change the angle and the masses, and the order stays the same.

::: figure fig:moi-race {fig=s15-11-race width=0.9 interactive=moi-race}
The race on a board 1.5 m long at 10°, drawn as four lanes, at the moment the full can reaches the bottom. The ball has rolled 1.11 m, the empty can 0.82 m and the ring 0.78 m.
:::

This answers the question of the opening. The full can wins because almost none of its energy goes into turning, not because it is heavy. Two cans of one shape tie, as @ex:moi-two-cans showed. Mass and radius cancel, and only the shape counts. Chapter 12 uses the same moment of inertia for the angular momentum of a turning body. At university level, M1 Chapter 8 finds the moment of inertia of any shape with calculus, as a sum over thin pieces of the body.

::: check chk:moi-rolling
1. A wheel of radius \qty{0.30}{m} rolls without slipping at \qty{6.0}{m/s}. Find its angular velocity and the speed of its top point.
2. A wheel with $I = \qty{0.020}{kg m^2}$ turns at \qty{10}{rad/s}. Find its rotational kinetic energy.
3. A thin hollow sphere rolls from rest down \qty{0.50}{m} of height. Find its speed at the bottom.
4. A solid ball and a solid cylinder race from rest down one board. Which wins? Does the answer change if the cylinder has twice the mass?
5. A ring rolls without slipping. What share of its kinetic energy is rotational?
:::
