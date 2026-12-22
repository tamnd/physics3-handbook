---
title: "Lab: a jump with a phone"
---

A force plate gives the height of a jump in two ways (@sec:jmp-standing-jump). The flight time gives it by @eq:jmp-height-flight, and the impulse of the ground force gives the take-off speed by @eq:jmp-impulse. A phone can do both. Its accelerometer does not measure the acceleration of the phone. It measures the force that holds the phone, divided by the mass of the phone, as in @lab:lift-height. A phone that moves with the centre of mass of the body therefore reads $F_\mathrm{N}/m$, the ground force per kilogram of the body. It is a force plate that you carry with you. In this lab you find the height of five jumps in both ways and compare the two.

## The lab

::: lab lab:jmp-phone-jump (The height of a jump from a phone) {kind=home kit=phone}
*Goal.* Record five standing jumps with a phone at the waist. Find the height of each jump from its flight time and from its take-off speed, and compare the two heights with the uncertainty of the five jumps.

*Kit.* A phone with the free app phyphox [@staacks2018]. A belt pouch or a running belt that holds the phone tightly and upright at the waist. A computer with a spreadsheet. A tape measure. A flat floor that does not slip, with a clear space of at least $\qty{1}{m}$ round you and nothing above your head.

*Set-up.* Open the phyphox experiment "Acceleration with g". It shows the reading of the sensor along the three axes of the phone: $x$ to the right of the screen, $y$ up along the screen and $z$ out of the screen. The app also has "Acceleration without g", which subtracts an estimate of gravity that the phone makes from its other sensors. This lab uses the first one, so that you know what each number means.

Check the sensor first. Stand the phone upright on a table, top up: the $y$ reading is close to $\qty{9.8}{m/s^2}$, and $x$ and $z$ are close to zero. Then hold the phone over a cushion and let it fall $\qty{20}{cm}$. During the fall all three readings are close to zero. In free fall nothing pushes on the phone, so it reads zero, although it accelerates at $\const{g}$.

Put the phone in the pouch upright, top up, so that its $y$ axis points up (@fig:jmp-lab-setup). Wear the pouch at the front of the waist, below the navel. The centre of mass of a standing person is a little below the navel, inside the body. Tighten the belt so that the phone cannot bounce or turn in the pouch.

::: figure fig:jmp-lab-setup {fig=b1-02-lab-setup width=0.6}
The set-up seen from the side. The phone is upright in a pouch at the waist, with its $y$ axis up. At the top of a jump the phone has risen with the body by the height $h$. Nothing stands within $\qty{1}{m}$ of the jumper.
:::

*Method.*

1. Before you start, write down two predictions. What will the $y$ reading be while you are in the air? Which method will give the larger height, the flight time or the take-off speed?
2. Start the recording in phyphox and put the phone in the pouch. Stand still and upright, with your hands on your hips, for $\qty{3}{s}$.
3. Make a countermovement jump. Bend the knees quickly, then push straight up as hard as you can. Keep your hands on your hips, so that the arms do not swing.
4. In the air, keep the legs straight. Land on the balls of the feet with the legs nearly straight, as they were at take-off, and then let the knees bend to soften the landing.
5. Stand still again for $\qty{2}{s}$, then stop the recording.
6. Rest for a minute and repeat until you have five good jumps. A jump in which the hands leave the hips, or the feet land in a different place, does not count.
7. Export each record as a CSV file to your computer. The first column is the time. Find the time step $\Delta t$ between two readings: the sample rate $1/\Delta t$ differs from phone to phone.

*Analysis.* For each jump, plot the $y$ reading $R$ against the time, as in @fig:jmp-lab-record. Take the still reading $R_0$ as the mean of $\qty{0.8}{s}$ of readings while you stand still before the dip. It should be close to $\const{g}$, and the difference is an error of the sensor.

The flight is the stretch of readings below $\qty{1}{m/s^2}$ in the middle of the record. Count them. With $n$ readings, the flight time is $t_\mathrm{f} = n\,\Delta t$, and @eq:jmp-height-flight gives $h = g t_\mathrm{f}^2/8$.

For the take-off speed, use the reading itself. While the phone moves with the body, $R = F_\mathrm{N}/m$, so $R - R_0$ is the vertical acceleration of the body. Find the first reading below $R_0 - \qty{1.5}{m/s^2}$, where the dip starts. Begin the sum at the reading $\qty{0.1}{s}$ before it, while the body is still at rest, and add up
$$ v_k = \sum_{i \le k} (R_i - R_0)\,\Delta t . $$ {#eq:jmp-lab-speed}
This is the impulse law of @eq:jmp-impulse, per kilogram of the body. The take-off speed $v_0$ is $v_k$ at the first reading of the flight, and the height is $h = v_0^2/(2g)$. After the landing you stand still again, so $v_k$ must come back to zero. If it ends far from zero, $R_0$ is wrong or the phone moved in the pouch.

For each jump, find the difference of the two heights. Give the mean of the five differences and its standard uncertainty, the standard deviation divided by $\sqrt 5$. Compare the two heights of the same jump, not only the two means. A strong jump raises both heights, and this part of the scatter cancels in the difference.

*A sample record.* The readings below are simulated. A computer made them from a model of a jump, to show what the lab gives, and your own readings will differ. The model reads the phone 200 times a second, so $\Delta t = \qty{5}{ms}$. The jumper stands still for $\qty{1}{s}$, then dips for $\qty{0.25}{s}$, with the reading falling to $0.4\,g$ and back on a half sine. The push lasts $\qty{0.40}{s}$, and the reading falls to zero at take-off. In the flight the reading is zero. The landing lasts $\qty{0.30}{s}$, and the centre of mass lands $\qty{2}{cm}$ lower than it was at take-off. The take-off speeds of the five jumps are 2.68, 2.77, 2.63, 2.74 and $\qty{2.80}{m/s}$. The phone reads $\qty{0.05}{m/s^2}$ too high, and each reading has a random error of $\qty{0.25}{m/s^2}$.

| jump | $t_\mathrm{f}$ (s) | $h$ from $t_\mathrm{f}$ (cm) | $v_0$ (m/s) | $h$ from $v_0$ (cm) |
|---|---|---|---|---|
| 1 | 0.560 | 38.5 | 2.646 | 35.7 |
| 2 | 0.580 | 41.3 | 2.802 | 40.0 |
| 3 | 0.555 | 37.8 | 2.619 | 35.0 |
| 4 | 0.570 | 39.8 | 2.746 | 38.4 |
| 5 | 0.585 | 42.0 | 2.789 | 39.6 |

*Your record.* Write down the sample rate of your phone and the still reading $R_0$ of each jump. For each jump, write down $n$, $t_\mathrm{f}$, $v_0$ and the two heights, in a table like the one above.

::: safety
Jump only on a flat, dry floor that does not slip, in shoes with a good grip. Keep at least $\qty{1}{m}$ from walls, furniture, doors and stairs, and check that nothing hangs above your head. Close the pouch, so that the phone cannot fall out, and never jump with the phone in your hand. Land softly, and bend the knees after the feet touch the floor. Stop if a jump hurts your knees, ankles or back, and do not do this lab with an injury of the legs.
:::
:::

## Results

The readings in this section are simulated, as the sample record says. @fig:jmp-lab-record shows the record of jump 1.

::: figure fig:jmp-lab-record {fig=b1-02-lab-record width=1}
The sample record of jump 1 (simulated readings). (a) The $y$ reading of the phone against the time. It is near the still reading (dashed) while the jumper stands still, falls in the dip, rises far above the still reading in the push and is near zero in the flight. (b) The vertical velocity from the sum of @eq:jmp-lab-speed. The dot marks the take-off speed $v_0$.
:::

Take jump 1. The still reading is $R_0 = \qty{9.87}{m/s^2}$, a little above $\const{g}$, because the simulated phone reads high. The flight has 112 readings below $\qty{1}{m/s^2}$, so $t_\mathrm{f} = 112 \times \qty{5}{ms} = \qty{0.560}{s}$. Then $h = \const{g} \times (\qty{0.560}{s})^2/8 = \qty{38.5}{cm}$. The sum of @eq:jmp-lab-speed starts at $t = \qty{0.925}{s}$ and gives $v_0 = \qty{2.646}{m/s}$ at the first reading of the flight. So $h = (\qty{2.646}{m/s})^2/(2\const{g}) = \qty{35.7}{cm}$. At the end of the record the sum is back to $\qty{-0.03}{m/s}$, close to zero, so $R_0$ is good.

In the push the reading is about $\qty{19}{m/s^2}$ on average, close to twice $\const{g}$. In panel (b) of @fig:jmp-lab-record the velocity is highest, $\qty{2.93}{m/s}$, before take-off. At the end of the push the legs are nearly straight and $F_\mathrm{N}$ falls below the weight, so the body slows a little before the feet leave the floor. The take-off speed is the speed at take-off, not the highest speed.

@fig:jmp-lab-heights shows the heights of the five jumps. From the flight time the mean is $h = \qty{39.9}{cm}$, with a standard deviation of $\qty{1.8}{cm}$ and a standard uncertainty of $\qty{0.8}{cm}$. From the take-off speed the mean is $h = \qty{37.7}{cm}$, with $\qty{2.3}{cm}$ and $\qty{1.0}{cm}$. The five differences have a mean of $\qty{2.1}{cm}$ and a standard deviation of $\qty{0.7}{cm}$. So the flight time gives the larger height, by $\qty{2.1}{cm} \pm \qty{0.3}{cm}$. The difference is more than six times its uncertainty, so it is not chance. The scatter of each method is mostly the real scatter of the five jumps, and it cancels in the difference.

::: figure fig:jmp-lab-heights {fig=b1-02-lab-heights width=0.8}
The heights of the five jumps of the sample record (simulated readings), from the flight time and from the take-off speed. The lines are the two means. In every jump the flight time gives the larger height.
:::

The model knows the true heights. The five take-off speeds give a mean of $\qty{37.8}{cm}$, and the sum finds it within its uncertainty. The flight time is about $\qty{2}{cm}$ high, and in jump 1 two causes give about $\qty{1}{cm}$ each. First, the centre of mass lands $\qty{2}{cm}$ lower than at take-off. The flight then lasts $\qty{0.5537}{s}$ instead of $2v_0/g = \qty{0.5464}{s}$, and the height from it grows from 36.6 to $\qty{37.6}{cm}$. Second, the reading falls below $\qty{1}{m/s^2}$ a little before take-off and rises above it a little after the landing. The count adds $\qty{6}{ms}$ and gives $\qty{0.560}{s}$ and $\qty{38.5}{cm}$.

## What the lab shows

In the air the phone reads close to zero, as in the fall onto the cushion. In the flight nothing pushes on the body, so $F_\mathrm{N} = 0$. The reading is not $-\const{g}$, although the body accelerates down at $\const{g}$.

The two methods do not agree exactly, and each has its own condition. @eq:jmp-height-flight holds only if the centre of mass is at the same height at take-off and at landing. A jumper who lands with bent knees, or on the heels, makes the flight longer and the height too large. The count also has a step: one reading more or less changes $t_\mathrm{f}$ by $\qty{5}{ms}$ and $h$ by $\qty{0.7}{cm}$.

The sum of @eq:jmp-lab-speed needs no condition on the landing, but it needs a good still reading. An error $\delta R$ in $R_0$ adds $\delta R$ times the time of the sum to $v_0$. For this reason you subtract $R_0$ and not $\const{g}$. In jump 1, the offset of $\qty{0.05}{m/s^2}$ over the $\qty{0.725}{s}$ of the sum would add $\qty{0.036}{m/s}$ to $v_0$ and about $\qty{1}{cm}$ to the height.

The phone at the waist is not the centre of mass. In the dip the hips bend and the trunk leans forward, so the phone moves a little differently from the centre of mass, and it can tilt. A steady tilt makes every $y$ reading smaller than the vertical force per kilogram, $R_0$ too, and the sum then gives too small a speed. In the flight all three axes read close to zero at any tilt, so the flight time does not depend on it.

For your own report, give your table, the two mean heights with their uncertainties, and the mean difference with its uncertainty. Add one sentence on the cause of the difference in your jumps.
