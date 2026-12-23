---
title: "A block on a slope and a hanging mass"
---

Put the block of @sec:nla-table-pulley on a ramp, with the pulley at the top. The string now runs up the slope, over the pulley, and down to the hanging mass. Two pulls work against each other: the slope pulls the block down along it, and the hanging mass pulls it up. Which way will the block go? The answer depends on the two masses, on the slope and on friction, and there are three cases.

## Up, down or at rest

@fig:nla-slope-pulley shows the three cases for a block of mass $m_1$ on a slope of rise $h$, base $d$ and length $L$. The same conditions as in @sec:nla-table-pulley hold: a light string that does not stretch and stays tight, a light smooth pulley, and no air drag. The string runs parallel to the slope, so its pull lies along the slope too.

As in @sec:frc-slope-parts, the weight of the block has a part $F_\parallel = m_1 g h / L$ down the slope and a part $F_\perp = m_1 g d / L$ into it (@eq:frc-parts). The normal force balances $F_\perp$, so $F_N = F_\perp$, and the limit of static friction is $\mu_s F_\perp$. Along the slope, the string pulls the block up with the weight $m_2 g$ of the hanging mass while both rest.

Compare $m_2 g$ with $F_\parallel$. If $m_2 g$ is larger by more than $\mu_s F_\perp$, the hanging mass pulls the block up the slope, @fig:nla-slope-pulley (a). If $F_\parallel$ is larger by more than $\mu_s F_\perp$, the block slides down and lifts the hanging mass, (b). In between, static friction holds both bodies at rest, (c). Divide by $g$, and the case of rest becomes a band of hanging masses:
$$ \frac{m_1 (h - \mu_s d)}{L} \le m_2 \le \frac{m_1 (h + \mu_s d)}{L} . $$ {#eq:nla-slope-rest}

Friction always acts against the motion, or against the start of motion. So it points down the slope in case (a) and up the slope in case (b). In case (c) it points whichever way holds the block. When $h/d$ is less than $\mu_s$, the left side of @eq:nla-slope-rest is negative: the block rests on the slope by itself, as in @eq:frc-slip, and it can never slide down.

::: figure fig:nla-slope-pulley {fig=s14-13-slope-pulley width=1 interactive=nla-slope-pulley}
The same block on the same slope, with three different hanging masses. (a) A heavy hanging mass pulls the block up the slope. (b) A light one is pulled up as the block slides down. (c) Between the two, static friction holds both at rest. The open arrows show the motion. Look at the direction of the friction on the block in each case.
:::

## The acceleration

Take case (a). Give the block an axis up the slope and the hanging mass an axis down, so that a positive $a$ means the same motion for both. While the block slides, the friction is $\mu_k F_\perp$, down the slope. The second law for each body gives
$$ F_T - F_\parallel - \mu_k F_\perp = m_1 a , \qquad m_2 g - F_T = m_2 a . $$

Add the two equations. The tension drops out again, and
$$ a = \frac{m_2 g - F_\parallel - \mu_k F_\perp}{m_1 + m_2} , \qquad F_T = m_2 (g - a) . $$ {#eq:nla-slope}

In case (b) friction points up the slope, so $+\mu_k F_\perp$ takes the place of $-\mu_k F_\perp$, and $a$ comes out negative: the block slides down. In case (c), $a = 0$ and $F_T = m_2 g$.

Two limiting cases test @eq:nla-slope. Lay the slope flat, so that $h = 0$ and $d = L$: then $F_\parallel = 0$, $F_\perp = m_1 g$, and @eq:nla-table comes back. Stand the slope upright, so that $h = L$ and $d = 0$: then $F_\parallel = m_1 g$ and $F_\perp = 0$, so there is no friction, and $a = (m_2 - m_1) g / (m_1 + m_2)$, the Atwood machine of @sec:nla-atwood.

::: example ex:nla-slope (A block pulled up a slope)
The block of \qty{2.0}{kg} lies on a ramp of rise $h = \qty{0.30}{m}$, base $d = \qty{0.40}{m}$ and length $L = \qty{0.50}{m}$. A light string runs from it up the slope, over a light smooth pulley at the top, to a hanging mass of \qty{1.8}{kg}. Find the acceleration and the tension, first with no friction, then with $\mu_k = 0.20$.

Inputs: $m_1 = \qty{2.0}{kg}$, $m_2 = \qty{1.8}{kg}$, $h/L = 0.60$, $d/L = 0.80$, $g = \const{g}$. With friction, $\mu_s = 0.30$ as well.

Estimate: the hanging mass pulls with about \qty{18}{N}, and the slope pulls back with about \qty{12}{N}. A net force near \qty{6}{N} on almost \qty{4}{kg} gives about \qty{1.5}{m/s^2}. Friction of about \qty{3}{N} takes away half of that.

*The forces.* The weight of the block is $m_1 g = \qty{19.62}{N}$, so $F_\parallel = m_1 g h / L = \qty{11.772}{N}$ and $F_\perp = m_1 g d / L = \qty{15.696}{N}$. The weight of the hanging mass is $m_2 g = \qty{17.658}{N}$.

*No friction.* By @eq:nla-slope with $\mu_k = 0$,
$$ a = \frac{m_2 g - F_\parallel}{m_1 + m_2} = \frac{\qty{17.658}{N} - \qty{11.772}{N}}{\qty{3.8}{kg}} = \qty{1.549}{m/s^2} \approx \qty{1.55}{m/s^2} , $$
and $F_T = m_2 (g - a) = \qty{14.87}{N}$.

*With friction.* First, does the block start? By @eq:nla-slope-rest it rests for hanging masses from \qty{0.72}{kg} to \qty{1.68}{kg}, so \qty{1.8}{kg} pulls it up. The friction is $\mu_k F_\perp = \qty{3.1392}{N}$, down the slope, and
$$ a = \frac{m_2 g - F_\parallel - \mu_k F_\perp}{m_1 + m_2} = \frac{\qty{17.658}{N} - \qty{11.772}{N} - \qty{3.1392}{N}}{\qty{3.8}{kg}} = \qty{0.7228}{m/s^2} \approx \qty{0.72}{m/s^2} . $$
Then $F_T = m_2 (g - a) = \qty{1.8}{kg} \times (\qty{9.81}{m/s^2} - \qty{0.7228}{m/s^2}) = \qty{16.36}{N}$.

Units: each force over a mass gives $\mathrm{N/kg} = \mathrm{m/s^2}$; the ratios $h/L$ and $d/L$ have no unit.

Check: on the block, $F_T - F_\parallel - \mu_k F_\perp = \qty{1.446}{N}$, and $m_1 a = \qty{2.0}{kg} \times \qty{0.7228}{m/s^2} = \qty{1.446}{N}$. The hanging mass is lighter than the block, but it wins, because the slope holds up part of the weight of the block. Friction lowers $a$ and raises $F_T$: the hanging mass falls more slowly, so the string holds up more of its weight.
:::

::: figure fig:nla-slope-example {fig=s14-13-slope-example width=1}
The free-body diagrams of @ex:nla-slope with friction, to one scale. (a) The block on the slope. (b) The forces on the block along the slope, on one line and to a larger scale. (c) The hanging mass. Compare the pull of the string with the two forces that hold the block back.
:::

@fig:nla-slope-band shows all three cases on one graph, for the block of @ex:nla-slope with $\mu_s = 0.30$ and $\mu_k = 0.20$. Below \qty{0.72}{kg} the block slides down, and $a$ is negative. With no hanging mass at all it slides down by itself with $a = \qty{-4.316}{m/s^2}$, as @sec:frc-on-a-slope finds for a parcel on a chute. From \qty{0.72}{kg} to \qty{1.68}{kg} nothing moves. Above \qty{1.68}{kg} the block goes up the slope. With no friction, the band of rest shrinks to one point, $m_2 = m_1 h / L = \qty{1.2}{kg}$.

::: figure fig:nla-slope-band {fig=s14-13-slope-band width=1}
The acceleration of the block of @ex:nla-slope up the slope, against the hanging mass, with $\mu_s = 0.30$ and $\mu_k = 0.20$. The dashed curve is for a slope with no friction. Look at the band of masses where both bodies stay at rest.
:::

In the moving version of @fig:nla-slope-pulley you set the slope, the two masses and the coefficients of friction, and you see whether the block goes up, goes down or stays at rest.

::: check chk:nla-slope-pulley
1. With no friction, which hanging mass keeps the block of @ex:nla-slope at rest?
2. A block of \qty{3.0}{kg} lies on a smooth slope of rise 3, base 4 and length 5. A string over a pulley at the top joins it to a hanging mass of \qty{2.0}{kg}. Find the acceleration.
3. Why does the friction on the block point down the slope in @ex:nla-slope, but up the slope in @fig:nla-slope-pulley (b)?
4. Turn the slope of @ex:nla-slope until it stands upright. Which machine do you get, and which way does it move?
5. Read @fig:nla-slope-band: for which hanging masses do both bodies stay at rest?
:::
