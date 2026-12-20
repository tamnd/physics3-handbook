---
title: The ladder and friction
---

The ruler of @fig:opening-ladder-angles and a ladder against a wall have the same physics. Friction now enters the equations of equilibrium, and friction is not a fixed force: it takes any value up to its limit $\mu_s F_N$, as in @mod:dry-friction. So the question changes. You do not ask what the friction is. You ask how much friction the ladder needs to stay at rest, and whether the floor and the wall can give that much.

## The slip angle of a ladder

A uniform ladder of length $\ell$ and mass $m$ leans at the angle $\theta$ to the floor, as @fig:ladder-fbd shows. Five forces act on it. The weight $mg$ acts at the middle. At the foot, the floor gives the normal force $F_N$ up and the friction $F_f$ toward the wall. At the top, the wall gives the normal force $F_w$ away from the wall and the friction $F_{f,w}$ up along the wall. When the ladder starts to slip, its foot moves away from the wall and its top moves down. A rigid ladder cannot slip at one end only. Both frictions oppose these motions, and both reach their limits at the same instant: $F_f = \mu_f F_N$ and $F_{f,w} = \mu_w F_w$. Here $\mu_f$ and $\mu_w$ are the coefficients of static friction at the floor and at the wall.

::: figure fig:ladder-fbd {fig=m1-10-ladder-fbd width=1}
(a) A uniform ladder of length $\ell$ at the angle $\theta$ to a floor, against a wall. (b) Its free-body diagram. The weight $mg$ acts at the middle. The floor gives the normal force $F_N$ and the friction $F_f$ at the foot, and the wall gives the normal force $F_w$ and the friction $F_{f,w}$ at the top. The point for the torques is the foot, marked $O$: three of the five forces act there or pass through it.
:::

::: derivation der:ladder-slip (The slip angle of a uniform ladder)
Take $x$ along the floor toward the wall and $y$ up. At the limit of slip, the three equations of @eq:three-equations are
$$ F_f - F_w = 0 , \qquad F_N + F_{f,w} - mg = 0 , $$
and, for the torques about the foot, where $F_N$ and $F_f$ act,
$$ F_w \ell\sin\theta + F_{f,w} \ell\cos\theta - mg\,\frac{\ell}{2}\cos\theta = 0 . $$
Put in $F_f = \mu_f F_N$ and $F_{f,w} = \mu_w F_w$. The first equation gives $F_w = \mu_f F_N$, and the second gives $F_N = mg/(1 + \mu_w\mu_f)$. Divide the torque equation by $\ell\cos\theta$ and put in $F_w$ and $F_{f,w}$:
$$ \mu_f F_N\,(\tan\theta + \mu_w) = \tfrac12 mg , \qquad \text{so} \qquad \tan\theta + \mu_w = \frac{1 + \mu_w\mu_f}{2\mu_f} . $$
The ladder slips below the angle $\theta_\text{min}$ with
$$ \tan\theta_\text{min} = \frac{1 - \mu_w\mu_f}{2\mu_f} . $$ {#eq:ladder-slip}
Above $\theta_\text{min}$ the ladder needs less friction than the limits allow, and it stays at rest. If $\mu_w\mu_f \geq 1$, the ladder does not slip at any angle.
:::

Above the [slip angle]{.idx key="ladder!slip angle"} a ladder with friction at both ends has four unknown forces and three equations, so it is statically indeterminate (@def:statically-indeterminate). The two frictions can share the load in many ways, and the rigid model cannot say which. At the instant of slip both reach their limits, and these two conditions fix the forces. That is why the derivation can take both at their limits.

The mass $m$ and the length $\ell$ cancel. A heavy ladder and a light one, a ruler and a long ladder, all slip at the same angle when the friction is the same. The equation does not need a uniform ladder either: it needs only the centre of gravity at the middle. @fig:ladder-slip-angle-vs-mu shows @eq:ladder-slip. Friction at the floor matters most. A smooth wall, $\mu_w = 0$, gives $\tan\theta_\text{min} = 1/(2\mu_f)$. Friction at the wall lowers the slip angle by a few degrees when $\mu_f$ is small, and by more when $\mu_f$ is large. For the ruler, with $\mu_f = 0.35$, the wall with $\mu_w = 0.30$ lowers it from $55^\circ$ to $52^\circ$.

::: figure fig:ladder-slip-angle-vs-mu {fig=m1-10-ladder-slip-angle-vs-mu width=1}
The slip angle $\theta_\text{min}$ of a uniform ladder against the coefficient $\mu_f$ of the floor, from @eq:ladder-slip, for three values of the coefficient $\mu_w$ of the wall. A ladder at an angle above its curve stays at rest. The dot marks the ruler of @fig:opening-ladder-angles, $\mu_f = 0.35$ and $\mu_w = 0.30$, at $52^\circ$. The dashed line is the angle of the rule of four to one, $76^\circ$.
:::

::: example ex:ladder-slip (A ladder on a tiled floor)
A ladder stands on a tiled floor with $\mu_f = 0.40$ and leans on a smooth painted wall. Below what angle does it slip? Safety rules tell you to put the foot one unit out from the wall for each four units up. What friction does the ladder need at that angle?

*Solution.* With $\mu_w = 0$, @eq:ladder-slip gives $\tan\theta_\text{min} = 1/(2 \times 0.40) = 1.25$, so $\theta_\text{min} = 51^\circ$ ($51.3^\circ$). The rule of four to one puts the ladder at $\tan\theta = 4$, so $\theta = 76^\circ$. There the ladder needs only $\mu_f = 1/(2 \times 4) = 0.125$, less than a third of what the floor can give. The rule leaves a large margin, and the next part of this section shows why a ladder needs it.
:::

## A person on the ladder

Now a person of mass $M$ stands on the ladder at the distance $s\ell$ from the foot, so that $s = 0$ is the foot and $s = 1$ is the top. Take the wall smooth, $F_{f,w} = 0$. The forces of the floor still carry all the weight, $F_N = (m + M)g$. The torques about the foot now have the weight of the person with the lever arm $s\ell\cos\theta$:
$$ F_w \ell\sin\theta = mg\,\frac{\ell}{2}\cos\theta + Mg\,s\ell\cos\theta . $$
The floor must give the friction $F_f = F_w$, and the ladder stays only if $F_f \leq \mu_f F_N$. So the ladder needs at least the coefficient
$$ \mu_\text{need}(s) = \frac{F_f}{F_N} = \frac{\tfrac12 m + sM}{m + M}\,\cot\theta . $$ {#eq:ladder-climber}
This grows linearly with $s$. A person on the bottom rung adds weight on the floor, which helps, and almost no torque, so the ladder needs less friction than with no person. The same person near the top adds the same weight and a large torque, which pushes the top against the wall and the foot out. This answers the Predict question of the chapter: the ladder is more likely to slip with the person near the top. For a heavy person, $M \gg m$, the need at the top is close to $\cot\theta$, and the mass of the person cancels.

::: example ex:ladder-climber (How high can a painter climb?)
A ladder of $\qty{12}{kg}$ and $\qty{4.0}{m}$ stands at $70^\circ$ on a floor with $\mu_f = 0.30$ against a smooth wall. A painter of $\qty{80}{kg}$ climbs it. How far up can the painter go?

*Solution.* By @eq:ladder-climber with $\cot 70^\circ = 0.364$, the ladder needs $\mu_\text{need} = (6 + 80\,s) \times 0.364/92$. This is $0.024$ at the foot and $0.340$ at the top. The floor gives at most $0.30$, so the painter can climb to $6 + 80\,s = 0.30 \times 92/0.364 = 75.8$, that is $s = 0.87$, or $\qty{3.5}{m}$ along the ladder. Past that point the foot slides out. At $76^\circ$, by the rule of four to one, the need at the top is $86 \times 0.25/92 = 0.23$, and the painter can reach the top. @fig:ladder-climber (b) shows the need along the ladder at both angles.
:::

::: figure fig:ladder-climber {fig=m1-10-ladder-climber width=1 interactive=ladder-climber}
The ladder and the painter of @ex:ladder-climber. (a) The painter at three heights on the ladder at $70^\circ$. (b) The coefficient of friction that the ladder needs, @eq:ladder-climber, against the place $s$ of the painter along the ladder, at $70^\circ$ and at $76^\circ$. The dashed line is the coefficient of the floor, $\mu_f = 0.30$. At $70^\circ$ the need passes it at $s = 0.87$, and the ladder slips. In the moving version the reader moves the painter up the ladder.
:::

## A metre stick on two fingers

Hold a [metre stick]{.idx key="metre stick on two fingers"} level on your two index fingers, one near each end, and move the fingers slowly toward each other. The fingers do not meet anywhere you like. One finger slides while the other stays, then they change roles, and they always meet under the centre of gravity of the stick, at the $\qty{50}{cm}$ mark.

The torque equation explains this. Let the fingers be at the distances $d_A$ and $d_B$ from the centre of gravity. The torques about the centre of gravity give $F_A d_A = F_B d_B$, so the finger closer to the middle carries more of the weight, $F_A = W d_B/(d_A + d_B)$. At the start the stick does not move, so the two frictions on it are equal and opposite. The finger with the smaller normal force reaches its limit of static friction first. So the finger farther from the middle slides. Its kinetic friction $\mu_k F_A$ grows as it moves in, because $F_A$ grows. The other finger holds the stick with static friction, which must balance $\mu_k F_A$, and it holds until $\mu_k F_A = \mu_s F_B$. That is when $d_A = (\mu_k/\mu_s)\,d_B$. Then the sliding finger stops and the other one starts to slide. Each change multiplies the distance by $\mu_k/\mu_s < 1$, so the fingers close in on the middle from both sides. @fig:meter-stick-fingers shows the steps for $\mu_s = 0.50$ and $\mu_k = 0.40$.

::: figure fig:meter-stick-fingers {fig=m1-10-meter-stick-fingers width=1}
A metre stick on two fingers that move toward each other, for $\mu_s = 0.50$ and $\mu_k = 0.40$. The fingers start at the $\qty{10}{cm}$ and $\qty{70}{cm}$ marks. Each row is one step: the finger farther from the centre of gravity slides (arrow) until its distance is $\mu_k/\mu_s = 0.8$ times the distance of the other finger, at $34$, $62.8$, $39.8$ and $\qty{58.2}{cm}$. The two fingers close in on the $\qty{50}{cm}$ mark.
:::

::: check chk:ladder
1. A ladder stands on a floor with $\mu_f = 0.50$ against a smooth wall. What is its slip angle?
2. Why does the mass of a uniform ladder not appear in @eq:ladder-slip?
3. In @ex:ladder-climber, a child of $\qty{20}{kg}$ climbs the ladder at $70^\circ$ instead of the painter. Can the child reach the top?
4. You do the experiment of the metre stick with a hammer taped to one end. Where do your fingers meet?
:::
