---
title: The ladder
---

Now we can answer the question of this chapter. A ladder that stands still is in static equilibrium, so both conditions of @sec:trq-balance hold for it. They tell us how hard the floor must grip the foot. A floor can grip only so hard, and that limit decides when the ladder slips.

## The forces on a ladder

Take a uniform ladder of length $L$ and weight $F_g$, with its foot on a rough floor and its top against a wall, @fig:trq-ladder. In this section $\theta$ is the angle between the ladder and the floor, not the angle of @sec:trq-angle. Four forces act on the ladder:

- its weight $F_g$, straight down at its middle, which is the centre of gravity of a uniform ladder (@sec:cmo-balance);
- the normal force $F_N$ of the floor, straight up at the foot;
- the static friction $F_{f,s}$ of the floor, along the floor at the foot, toward the wall;
- the push $F_W$ of the wall, at the top, out from the wall at right angles to it.

Our model has a smooth wall, with no friction at the top. Ladder rails slide easily on a painted wall, so the model is close to the truth. Friction at the wall would help to hold the top up, so a real ladder is a little safer. Why must the friction at the foot point toward the wall? The wall pushes the top away from it, and without friction this push would drive the foot out along the floor.

::: figure fig:trq-ladder {fig=s15-09-ladder width=0.45 interactive=trq-ladder}
The ladder by itself, with its four forces, each drawn at its point, and the axis at the foot. Look at the two lever arms about the foot: a level one for the weight and an upright one for the push of the wall.
:::

## The least friction

Put the axis at the foot, where two unknown forces act, as @sec:trq-balance advised. They then have no torque, and one equation gives the push of the wall.

::: derivation der:trq-ladder (The least friction for a ladder)
A uniform ladder of length $L > 0$ and weight $F_g > 0$ stands on a level floor at the angle $\theta$ to it, with $0 < \theta < 90^\circ$. Its top rests on a smooth vertical wall, and the ladder is at rest.

By @eq:trq-force-balance, first up and down, and then along the floor,
$$ F_N = F_g , \qquad F_{f,s} = F_W . $$
Take the torques about the foot, seen from the side with the wall on the right, as in @fig:trq-ladder. The weight acts at the middle, and its vertical line passes the foot at the level distance $(L/2)\cos\theta$. It turns the ladder clockwise. The push of the wall is level, and its line passes the foot at the height $L\sin\theta$ of the top. It turns the ladder counterclockwise. By @eq:trq-torque-balance,
$$ F_W L\sin\theta - F_g \frac{L}{2}\cos\theta = 0 . $$
Divide by $L\sin\theta$, which is not zero, and use $\tan\theta = \sin\theta/\cos\theta$ (@sec:fan-sine-cosine):
$$ F_W = \frac{F_g}{2\tan\theta} . $$
The floor must give the friction $F_{f,s} = F_W$. By @eq:frc-static it can give at most $\mu_s F_N = \mu_s F_g$. So the ladder stays at rest when $F_g/(2\tan\theta) \le \mu_s F_g$. Divide by $F_g$:
$$ \mu_s \ge \frac{1}{2\tan\theta} . $$ {#eq:trq-ladder}
:::

The right side of @eq:trq-ladder is the least coefficient of static friction that holds the ladder at the angle $\theta$. Neither the length nor the weight of the ladder appears in it. A steeper ladder has a larger $\tan\theta$, so it needs less friction, @fig:trq-ladder-mu. In the moving version of @fig:trq-ladder, sliders set the angle and $\mu_s$, and the ladder slips below the angle of @eq:trq-ladder.

::: figure fig:trq-ladder-mu {fig=s15-09-ladder-mu width=0.75}
The least coefficient of static friction for a uniform ladder against a smooth wall, against its angle to the floor. Look at how fast the curve rises as the ladder gets shallower.
:::

::: example ex:trq-ladder (A ladder at 70 degrees)
A uniform ladder \qty{3.0}{m} long, of mass \qty{12}{kg}, leans on a smooth wall at \qty{70}{°} to the floor. Find the push of the wall and the least coefficient of static friction at the foot.

Inputs: $L = \qty{3.0}{m}$; $m = \qty{12}{kg}$; $\theta = \qty{70}{°}$; $g = \const{g}$.

Estimate: $\tan\qty{70}{°}$ is a little under 3, so $\mu_s$ must be a little over 1/6, about 0.17.

*The push of the wall.* The weight is $F_g = m g = \qty{117.7}{N}$, and $\tan\qty{70}{°} = 2.747$, so
$$ F_W = \frac{F_g}{2\tan\theta} = \frac{\qty{117.7}{N}}{2 \times 2.747} = \qty{21.4}{N} . $$

*The friction.* The floor must push toward the wall with $F_{f,s} = F_W = \qty{21.4}{N}$, while $F_N = F_g = \qty{117.7}{N}$. By @eq:trq-ladder,
$$ \mu_s \ge \frac{1}{2 \times 2.747} = 0.182 , $$
so the floor needs a coefficient of at least 0.18.

Units: $F_W$ is in newtons, and $\mu_s$, a ratio of two forces, has no unit.

Check: an upright ladder, at \qty{90}{°}, needs no friction, since its weight has no lever arm about the foot. A ladder near \qty{0}{°} would need a coefficient larger than any floor gives.
:::

Now back to the Predict at the start of the chapter. Each painter stands at the middle of the uniform ladder. So the centre of gravity of ladder and painter together stays at the middle, and @eq:trq-ladder holds with $F_g$ the weight of both. At \qty{75}{°} the ladder needs $\mu_s \ge 1/(2\tan\qty{75}{°}) = 0.134$, and at \qty{55}{°} it needs $\mu_s \ge 0.350$. The shallow ladder needs 2.6 times as much friction, so it slips first. A steep ladder is safer, but an upright one has its own danger: a climber who leans back can tip it away from the wall.

## A person on the ladder

A ladder that stands safely by itself may still slip when someone climbs it, because the weight of the climber moves up the ladder.

::: example ex:trq-ladder-climber (A climber on a ladder)
A uniform ladder \qty{4.0}{m} long, of mass \qty{15}{kg}, leans on a smooth wall at \qty{75}{°} to the floor. A person of \qty{75}{kg} climbs it. Find the least coefficient of static friction when the person stands \qty{1.0}{m} and then \qty{3.0}{m} up the ladder, measured along it from the foot.

Inputs: $L = \qty{4.0}{m}$; the ladder $m = \qty{15}{kg}$; the person $M = \qty{75}{kg}$ at the distance $d$ along the ladder; $\theta = \qty{75}{°}$.

Estimate: halfway up, at \qty{2.0}{m}, the answer is the 0.134 of the Predict. Expect less below the middle and more above it.

*The torques about the foot.* The weight of the person has the lever arm $d\cos\theta$, so
$$ F_W L\sin\theta = m g \frac{L}{2}\cos\theta + M g\, d\cos\theta . $$
The floor pushes up with $F_N = (m + M) g$. Divide $F_W$ by $F_N$; the $g$ cancels:
$$ \mu_s \ge \frac{m L/2 + M d}{(m + M) L\tan\theta} . $$
The bottom line is $\qty{90}{kg} \times \qty{4.0}{m} \times 3.732 = \qty{1344}{kg m}$.

*At \qty{1.0}{m}.* The top line is $\qty{30}{kg m} + \qty{75}{kg m} = \qty{105}{kg m}$, so $\mu_s \ge 0.078$.

*At \qty{3.0}{m}.* The top line is $\qty{30}{kg m} + \qty{225}{kg m} = \qty{255}{kg m}$, so $\mu_s \ge 0.190$.

Units: $\mathrm{kg\,m} \div \mathrm{kg\,m}$ has no unit.

Check: at \qty{2.0}{m} the formula gives 0.134, the value of the uniform ladder. At the top, \qty{4.0}{m} up, it gives 0.246.
:::

The need for friction grows as the person climbs, so a ladder slips near the top of the climb, not at the start. This is why a helper stands on the bottom rung of a long ladder. The weight of the helper adds to $F_N$, and so to the most friction the floor can give. It acts almost at the foot, so it adds almost no torque.

## The 75 degree rule

Safety rules turn @eq:trq-ladder into a habit. On US building sites, the foot of a ladder must stand out from the wall by about a quarter of its length [@osha1990, paragraph (b)(5)(i)]. Then $\cos\theta = 1/4$ and $\theta = \qty{75.5}{°}$, which gives the 75 degree rule its name. Seen the other way, $\tan\theta$ is about 3.7 at \qty{75}{°}, so the ladder rises 3.7 units for each unit that its foot stands out, close to four up for one out.

At \qty{75.5}{°} a uniform ladder needs $\mu_s \ge 0.13$, and with the climber of @ex:trq-ladder-climber at the top, 0.24. Rubber feet on dry concrete give about 1.0 (@sec:frc-friction), a wide margin. Water, dust or ice can take that margin away.

::: check chk:trq-ladder
1. Find the least coefficient of static friction for a uniform ladder against a smooth wall at \qty{60}{°} to the floor.
2. Why do the normal force and the friction of the floor not appear in the torque balance about the foot?
3. A floor gives $\mu_s = 0.40$. Find the smallest angle to the floor at which a uniform ladder stays at rest on it.
4. A second ladder at the same angle is twice as long and twice as heavy. How does its least coefficient of static friction change?
5. A ladder stands safely with nobody on it. Explain why it can slip when a person climbs near the top.
:::
