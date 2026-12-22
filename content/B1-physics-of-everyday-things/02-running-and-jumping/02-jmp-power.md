---
title: The power of a jump
---

The height of a jump depends on the energy that the push gives to the centre of mass. The time of the push does not enter @eq:jmp-push-height. But the time matters to the muscles. A muscle can give only so much energy in each second, and a push of a quarter of a second must give its energy fast. In sport and in medicine the power of a jump is a standard measure of the strength of the legs. In this section we find the power from a force plate record, and then from a jump height and a body mass only.

## The power of the ground force

The floor does no work on the feet, since the feet do not move. So which power do we mean? We mean the rate at which the centre of mass gains mechanical energy. The muscles supply this energy, and the ground reaction force is the force that passes it to the centre of mass.

::: derivation der:jmp-power (The power that the centre of mass receives)
Let $v$ be the vertical velocity of the centre of mass and $y$ its height. Newton's second law in the vertical direction is $m\,\mathrm{d}v/\mathrm{d}t = F_\mathrm{N} - mg$. Multiply both sides by $v = \mathrm{d}y/\mathrm{d}t$:
$$ m v \frac{\mathrm{d}v}{\mathrm{d}t} + mg\frac{\mathrm{d}y}{\mathrm{d}t} = F_\mathrm{N} v . $$
The left side is the rate of change of $\tfrac12 m v^2 + mgy$. So
$$ P = F_\mathrm{N}\, v = \frac{\mathrm{d}}{\mathrm{d}t}\left(\tfrac12 m v^2 + mgy\right) . $$ {#eq:jmp-power-cm}
:::

@eq:jmp-power-cm has the form $P = \mathbf{F}\cdot\mathbf{v}$ of @eq:power-force-velocity, with the velocity of the centre of mass in place of the velocity of the point where the force acts. It holds for a vertical jump with no air. When the body moves down, $v < 0$ and $P < 0$: the legs take energy out of the centre of mass, as a brake does. When the body moves up, $P > 0$.

A force plate gives $F_\mathrm{N}$, and the integral of $(F_\mathrm{N} - mg)/m$ over the time gives $v$, from rest at the still start. The product is the power. @fig:jmp-power-time shows it for the model record of @fig:jmp-opening.

::: figure fig:jmp-power-time {fig=b1-02-power-time width=0.9}
The power $P = F_\mathrm{N} v$ that the centre of mass receives, for the model record of @fig:jmp-opening, from the start of the dip to take-off. The power is negative while the body moves down and positive from the bottom of the dip, at $\qty{0.865}{s}$, to take-off, at $\qty{1.10}{s}$. The dashed line is the mean power over the push, from the bottom to take-off.
:::

The curve has three parts. In the dip and in the braking the power is negative, with a minimum of $\qty{-1.31}{kW}$ at $\qty{0.80}{s}$. At the bottom of the dip the velocity is zero, and so is the power. Then the power rises to a peak of $\qty{4.49}{kW}$ at $\qty{1.05}{s}$, $\qty{0.048}{s}$ before take-off, and falls to zero at take-off, where the force is zero.

The peak comes late in the push. The force is largest early in the push, but the speed is small then. Near take-off the speed is large, but the force falls. The product is largest between the two.

## Mean power and peak power

The mean power over the push is the energy that the push gives, divided by the push time. From the bottom of the dip, at rest, to take-off, the centre of mass gains the kinetic energy $\tfrac12 m v_0^2$ and the potential energy $mgd$. With $\tfrac12 m v_0^2 = mgh$, the energy of the push is $mg(d + h)$. For the model record, $d = \qty{0.401}{m}$ and $h = \qty{0.401}{m}$, so the energy is $\qty{551.1}{J}$. The push time is $t_\mathrm{p} = \qty{0.2355}{s}$, and the mean power is $\qty{2.34}{kW}$. The peak power is nearly twice the mean.

::: example ex:jmp-push-power (The power of a constant push)
Take the squat jump of @ex:jmp-impulse: a person of $m = \qty{70}{kg}$, a constant force $\bar F = 2.0\,mg$ for $t_\mathrm{p} = \qty{0.30}{s}$ from rest. It gave a take-off speed of $v_0 = \qty{2.943}{m/s}$ and a push distance of $d = \qty{0.44145}{m}$. Find the energy of the push, the mean power and the peak power.

The force is $\bar F = 2.0 \times \qty{70}{kg} \times \const{g} = \qty{1373.4}{N}$. The energy of the push is $\bar F d = \qty{1373.4}{N} \times \qty{0.44145}{m} = \qty{606.3}{J}$. Check: $\tfrac12 m v_0^2 = \qty{303.14}{J}$ and $mgd = \qty{303.14}{J}$, and the sum is the same $\qty{606.3}{J}$. The mean power is
$$ \bar P = \frac{\qty{606.3}{J}}{\qty{0.30}{s}} = \qty{2.02}{kW} . $$
By @eq:jmp-power-cm the power at each instant is $\bar F v$. The speed grows evenly to $v_0$, so the power is largest at take-off:
$$ P_\mathrm{peak} = \bar F v_0 = \qty{1373.4}{N} \times \qty{2.943}{m/s} = \qty{4.04}{kW} . $$
For a constant force the peak power is exactly twice the mean power, since the mean speed is $v_0/2$. Per kilogram of body mass the peak power is $\qty{57.7}{W/kg}$.
:::

A real force falls to zero at take-off, so the peak of a real push comes before take-off, as in @fig:jmp-power-time. The ratio of the peak to the mean is near 2 for the model record too: $4.49/2.34 = 1.92$.

The power and the height measure different things. Two people with the same jump height can have different powers: the heavier one lifts more mass, and the one with the shorter push gives the same energy in less time. A coach who wants to know the power of the legs needs the mass and the time as well as the height.

## Power from the height and the mass

A force plate is expensive, and a jump test in a gym or a school has only a wall and a tape. Sayers and his colleagues measured the peak power of 108 young adults on a force plate [@sayers1999]. The group had 59 men and 49 women, college athletes and students of physical education. At the same time each person did the jump-and-reach test of @sec:jmp-standing-jump. The authors fitted a straight line in two variables to their squat jumps. With the jump-and-reach score $h$ in centimetres and the body mass $m$ in kilograms, the peak power in watts is
$$ P_\mathrm{peak} = \left(60.7\,\frac{h}{\mathrm{cm}} + 45.3\,\frac{m}{\mathrm{kg}} - 2055\right)\mathrm{W} . $$ {#eq:jmp-sayers}
The standard error of the estimate was $\qty{355}{W}$. One equation served for the men and the women.

@eq:jmp-sayers is a fit, not a law of physics. It has these conditions.

- The height is the jump-and-reach score, not the rise of the centre of mass after take-off. For the model record of @sec:jmp-standing-jump the score is about a quarter larger than the rise after take-off.
- The jump is a squat jump. For countermovement jumps the authors found a poorer fit, because people dip in different ways.
- The people are like those of the sample: young adults with a body mass from about $\qty{45}{kg}$ to $\qty{109}{kg}$. These limits are the mean mass of the women less two standard deviations and the mean mass of the men plus two standard deviations.
- The power has an uncertainty of about $\qty{355}{W}$ for one person.

Outside its range the fit fails. For a child of $\qty{20}{kg}$ who jumps $\qty{10}{cm}$ it gives $\qty{-542}{W}$, which has no meaning: a push that lifts the body cannot have a negative peak power. A straight line that fits the data in one range need not fit outside it.

::: example ex:jmp-sayers (The peak power from a jump test)
A student of $\qty{70}{kg}$ scores $\qty{45}{cm}$ in the jump-and-reach test with a squat jump. Estimate the peak power of the legs.

By @eq:jmp-sayers,
$$ P_\mathrm{peak} = (60.7 \times 45 + 45.3 \times 70 - 2055)\,\mathrm{W} = (2731.5 + 3171 - 2055)\,\mathrm{W} = \qty{3.85}{kW} . $$
With the standard error, the true peak power of this student is likely between about $\qty{3.49}{kW}$ and $\qty{4.20}{kW}$. Per kilogram of body mass the estimate is $\qty{55.0}{W/kg}$. The student and the mass are inside the range of the sample, so the fit applies.
:::

@fig:jmp-sayers shows @eq:jmp-sayers for three scores, with the range of mass of the sample.

::: figure fig:jmp-sayers {fig=b1-02-sayers width=0.8}
The peak power of a squat jump from the relation of Sayers and others (@eq:jmp-sayers), against the body mass, for jump-and-reach scores of $\qty{30}{cm}$, $\qty{45}{cm}$ and $\qty{60}{cm}$. The shaded band is the range of body mass of the sample, from about $\qty{45}{kg}$ to $\qty{109}{kg}$; outside the band the lines are extrapolations. The dot is @ex:jmp-sayers.
:::

We can test the fit on the model record, with care. If the hand keeps its height above the centre of mass, the model jump has a reach score of about $\qty{51.1}{cm}$, from @sec:jmp-standing-jump. For $\qty{70}{kg}$, @eq:jmp-sayers gives $\qty{4.22}{kW}$. The peak of @fig:jmp-power-time is $\qty{4.49}{kW}$. The difference is 6 percent, less than one standard error. The fit comes from squat jumps, but the model is a countermovement jump, and its reach score is an estimate. So this agreement is a rough check, not a test.

## Power per kilogram of muscle

Not all of the body pushes. The power comes from the muscles that straighten the hip, the knee and the ankle. Let $\phi$ be the fraction of the body mass in these muscles. As a model value we take $\phi = 0.20$; the true fraction differs from person to person, and this value is an assumption, not a measurement. For the student of @ex:jmp-sayers the muscles are $0.20 \times \qty{70}{kg} = \qty{14}{kg}$, and the peak power per kilogram of muscle is
$$ \frac{\qty{3848}{W}}{\qty{14}{kg}} = \qty{275}{W/kg} . $$
For the peak of the model record it is $\qty{4491}{W}/\qty{14}{kg} = \qty{321}{W/kg}$. These values are near the largest power per kilogram measured for any muscle. In a take-off flight, the flight muscle of a quail gives on average $\qty{390}{W/kg}$, and bundles of muscle fibres in the laboratory give at most $\qty{433}{W/kg}$ [@askew2001]. A person who jumps from a stand uses the leg muscles near their limit.

This number is the start of the argument of @sec:jmp-scaling. A small animal has short legs, so its push distance is short and its push time is short. To give the same energy per kilogram in a much shorter time, it needs a much larger power per kilogram of muscle. No muscle can give it. Fleas and locusts solve the problem in another way, as that section shows.

::: check chk:jmp-power
1. Why is the power of @eq:jmp-power-cm negative in the dip? Where does the energy go?
2. A student of $\qty{80}{kg}$ scores $\qty{50}{cm}$ in a squat jump-and-reach test. Estimate the peak power with @eq:jmp-sayers. Is the student inside the range of the fit?
3. A person of $\qty{60}{kg}$ pushes with a constant force of $2.5\,mg$ over $\qty{0.35}{m}$ from rest. Find the height of the jump, the energy of the push and the peak power.
4. Why does @eq:jmp-sayers not apply to a child of $\qty{25}{kg}$? What would you measure in place of it?
5. In @fig:jmp-power-time, why is the power zero at the bottom of the dip, although the force there is more than twice the weight?
:::
