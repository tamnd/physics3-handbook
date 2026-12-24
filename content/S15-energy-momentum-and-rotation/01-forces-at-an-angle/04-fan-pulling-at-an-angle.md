---
title: Pulling at an angle
---

Why do people pull a sledge with the rope tilted up, and not along the snow? A tilted rope gives less forward pull, as @ex:fan-pull showed. But its upward component carries part of the weight, so the snow pushes up less, and friction falls too. This section finds which effect wins, with the components of @sec:fan-components and the friction of @sec:frc-friction.

## The forces on a pulled sledge

A child sits on a sledge, and a friend pulls it over level snow with a rope at the angle $\theta$ above the snow, @fig:fan-sledge-fbd. Take the sledge and the child together as one body. Four forces act on it. The weight $F_g$ acts down, and the normal force $F_N$ of the snow acts up. The kinetic friction $F_{f,k}$ acts backwards along the snow, and the tension $F_T$ of the rope acts along the rope.

::: figure fig:fan-sledge-fbd {fig=s15-01-sledge-fbd width=1}
(a) A sledge pulled over level snow by a rope at \qty{30}{°}. (b) The free-body diagram of the sledge and the child, with the forces to scale for @ex:fan-sledge. The dashed arrows are the components of the tension: they replace the tension in the sums, and they are not two more forces. Look at the normal force: it is shorter than the weight.
:::

Take $x$ forward along the snow and $y$ up. Only the tension is at an angle, so only the tension needs components. By @eq:fan-components, the rope pulls forward with $F_T\cos\theta$ and up with $F_T\sin\theta$. The sledge does not rise or sink into the snow, so the forces up and down balance, as in @eq:fan-balance:
$$ F_N + F_T\sin\theta - F_g = 0 , \qquad F_N = F_g - F_T\sin\theta . $$ {#eq:fan-pull-normal}

The rope carries part of the weight, so the snow pushes up with less than the weight. The friction is $F_{f,k} = \mu_k F_N$ (@eq:frc-kinetic), so it falls too. The net forward force is
$$ F_\text{net} = F_T\cos\theta - \mu_k\,(F_g - F_T\sin\theta) . $$ {#eq:fan-pull-net}

The rule holds while the sledge slides forward and stays on the snow, that is while $F_T\sin\theta$ is less than $F_g$. A larger angle makes the first term smaller and the friction smaller, so the two effects work against each other.

::: example ex:fan-sledge (The best angle for a sledge rope)
A sledge and a child have a mass of \qty{25}{kg} together. The rope pulls with \qty{120}{N}, and $\mu_k = 0.10$ between the runners and the snow. (a) Find the net forward force and the acceleration with the rope at \qty{30}{°}. (b) Compare the angles \qty{0}{°}, \qty{15}{°}, \qty{30}{°} and \qty{45}{°}, and find the best angle.

Inputs: $m = \qty{25}{kg}$; $F_T = \qty{120}{N}$; $\mu_k = 0.10$; $\theta = \qty{30}{°}$; $g = \const{g}$.

Estimate: the weight is about \qty{250}{N}, so the friction with a flat rope is about \qty{25}{N}. The net force is then near \qty{95}{N}, and a tilt of \qty{30}{°} should change it by some newtons.

*One body:* the sledge and the child.

*Its forces:* the weight, the normal force, the kinetic friction and the tension, @fig:fan-sledge-fbd.

*The sum and solve:* the weight is
$$ F_g = m g = \qty{245.25}{N} . $$
By @eq:fan-pull-normal, the snow pushes up with
$$ F_N = F_g - F_T\sin\theta = \qty{185.25}{N} , $$
so the friction is
$$ F_{f,k} = \mu_k F_N = \qty{18.5}{N} . $$
The net forward force and the acceleration are
$$ F_\text{net} = F_T\cos\theta - F_{f,k} = \qty{85.40}{N} \approx \qty{85.4}{N} , \qquad a = \frac{F_\text{net}}{m} = \qty{3.416}{m/s^2} \approx \qty{3.42}{m/s^2} . $$

(b) The same steps at each angle give the table. The forces are in newtons.

| $\theta$ | $F_T\cos\theta$ | $F_T\sin\theta$ | $F_N$ | $F_{f,k}$ | $F_\text{net}$ |
| --- | --- | --- | --- | --- | --- |
| \qty{0}{°} | 120.0 | 0.0 | 245.3 | 24.5 | 95.5 |
| \qty{15}{°} | 115.9 | 31.1 | 214.2 | 21.4 | 94.5 |
| \qty{30}{°} | 103.9 | 60.0 | 185.3 | 18.5 | 85.4 |
| \qty{45}{°} | 84.9 | 84.9 | 160.4 | 16.0 | 68.8 |

The net force is largest at a small angle, between \qty{0}{°} and \qty{15}{°}. A finer table from \qty{0}{°} to \qty{12}{°}, in steps of \qty{2}{°}, gives 95.5, 95.8, 96.0, 96.1, 96.0, 95.7 and 95.3 newtons, @fig:fan-sledge-net. The best angle lies near \qty{6}{°}, and the net force there is \qty{96.1}{N}.

Units: $\mu_k$ has no unit, so each term of @eq:fan-pull-net is in newtons.

Check: at \qty{0}{°} the rope carries none of the weight, and @eq:fan-pull-net gives $\qty{120}{N} - 0.10 \times \qty{245.25}{N} = \qty{95.5}{N}$, the first row of the table. At \qty{30}{°} the forward pull falls by \qty{16.1}{N}, but the friction falls by only \qty{6.0}{N}.
:::

::: figure fig:fan-sledge-net {fig=s15-01-sledge-net width=1}
The net forward force on the sledge of @ex:fan-sledge against the angle of the rope. (a) From \qty{0}{°} to \qty{60}{°}, with the four angles of the table as dots. (b) The top of the curve from \qty{0}{°} to \qty{12}{°}, with the dots of the finer table. Look at the scale of (b): the best angle gains less than \qty{1}{N}.
:::

## What the best angle depends on

A search in steps of a tenth of a degree puts the best angle at \qty{5.7}{°}. This is the angle whose tangent is 0.10, the value of $\mu_k$. The best angle always has $\tan\theta = \mu_k$, a fact that needs more mathematics than this chapter uses. On snow, with a small $\mu_k$, the gain is small: \qty{0.6}{N}, less than 1 % of the net force. On a rough floor the gain is larger. With $\mu_k = 0.5$, the same \qty{120}{N} along the floor cannot keep the sledge sliding, since the friction would be \qty{123}{N}. Tilted at about \qty{27}{°}, where $\tan\theta = 0.5$, the same pull gives a net forward force of about \qty{11.5}{N}.

A steep rope wastes the pull. At \qty{45}{°} the forward pull has fallen to \qty{84.9}{N}, and at \qty{90}{°} it is zero. The upward pull can never lift this sledge, since $F_T\sin\theta$ is at most \qty{120}{N}, less than the weight. A steep pull larger than the weight would lift the sledge off the snow, and @eq:fan-pull-normal would then fail.

::: check chk:fan-pulling-at-an-angle
1. A rope pulls a box with \qty{50}{N} at \qty{20}{°} above a level floor. Find the forward and the upward components of the pull.
2. The box of question 1 has a weight of \qty{200}{N}. Find the normal force of the floor.
3. Why does a tilted rope reduce the friction on a sliding sledge?
4. With $\mu_k = 0.10$, a rope at \qty{45}{°} gives less net force than a rope at \qty{15}{°}. Which term of @eq:fan-pull-net causes this?
5. For which value of $\mu_k$ is the best angle of the rope \qty{45}{°}?
:::
