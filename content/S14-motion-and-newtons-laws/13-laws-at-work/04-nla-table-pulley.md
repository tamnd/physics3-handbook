---
title: "A block on a table and a hanging mass"
---

Lay a book on a table and tie a string to it. Run the string over a pulley clamped to the edge of the table, and hang a small bag from its end. With a light bag the book stays where it is. Add sugar to the bag a spoon at a time. At some load the book starts to slide, and then it speeds up all the way to the pulley. This section finds that load and the acceleration after the start, with the method of @sec:nla-method.

## Two bodies, two diagrams

@fig:nla-table-pulley (a) shows the set-up, with a block of mass $m_1$ on a level table and a hanging mass $m_2$. Two conditions keep the problem short. The string is light, does not stretch and stays tight, so the two bodies have accelerations of the same size $a$ (@sec:nla-connected). The pulley is light and smooth, so the string pulls on each body with the same tension $F_T$ (@sec:spr-tension). The air drag on both bodies is too small to count.

Draw a free-body diagram for each body (@sec:trd-fbd), as in @fig:nla-table-pulley (b) and (c). Four forces act on the block. Its weight $m_1 g$ pulls down and the table pushes up with $F_N$. The string pulls it toward the pulley with $F_T$, and the friction $F_f$ of the table acts against the motion. Two forces act on the hanging mass: its weight $m_2 g$ down, and the pull $F_T$ of the string up.

Give each body its own axis along its own motion: toward the pulley for the block, and down for the hanging mass. Then a positive $a$ means the same thing for both bodies, and one value of $a$ fits both equations. The block does not move up or down, so $F_N = m_1 g$. While it slides, the friction is $F_f = \mu_k F_N = \mu_k m_1 g$ (@eq:frc-kinetic). The second law, @eq:snd-second-law, for each body gives
$$ F_T - \mu_k m_1 g = m_1 a , \qquad m_2 g - F_T = m_2 a . $$ {#eq:nla-table-pair}

Add the two equations, and the tension drops out, because it pulls one body forward and the other one back. So
$$ a = \frac{(m_2 - \mu_k m_1)\,g}{m_1 + m_2} , \qquad F_T = m_2 (g - a) . $$ {#eq:nla-table}

The first result is the second law for the system of both bodies (@sec:trd-systems). The weight of the hanging mass drives the system, and friction holds it back. The tension acts between the two bodies, so it does not appear. Both masses resist the change of motion, so their sum $m_1 + m_2$ stands at the bottom of the fraction.

::: example ex:nla-table (A block pulled by a hanging mass)
A block of \qty{2.0}{kg} slides on a level table, with $\mu_k = 0.20$ between them. A light string over a light smooth pulley joins it to a hanging mass of \qty{1.0}{kg}, @fig:nla-table-pulley. Find the acceleration and the tension.

Inputs: $m_1 = \qty{2.0}{kg}$, $m_2 = \qty{1.0}{kg}$, $\mu_k = 0.20$, $g = \const{g}$. The block already slides, and the string does not stretch.

Estimate: the hanging mass pulls with about \qty{10}{N}, and friction holds back about \qty{4}{N}. A net force near \qty{6}{N} on \qty{3}{kg} gives about \qty{2}{m/s^2}.

*The forces.* The normal force is $F_N = m_1 g = \qty{19.62}{N}$, so the friction is $F_f = \mu_k F_N = \qty{3.924}{N}$. The weight of the hanging mass is $m_2 g = \qty{9.81}{N}$.

*The acceleration.* By @eq:nla-table,
$$ a = \frac{(m_2 - \mu_k m_1)\,g}{m_1 + m_2} = \frac{(\qty{1.0}{kg} - 0.20 \times \qty{2.0}{kg}) \times \qty{9.81}{m/s^2}}{\qty{3.0}{kg}} = \qty{1.962}{m/s^2} \approx \qty{1.96}{m/s^2} . $$

*The tension.* Also by @eq:nla-table,
$$ F_T = m_2 (g - a) = \qty{1.0}{kg} \times (\qty{9.81}{m/s^2} - \qty{1.962}{m/s^2}) = \qty{7.848}{N} \approx \qty{7.85}{N} . $$

Units: $\mathrm{kg} \times \mathrm{m/s^2} / \mathrm{kg} = \mathrm{m/s^2}$, and $\mathrm{kg} \times \mathrm{m/s^2}$ is the newton.

Check: the block obeys its own equation, since $F_T - F_f = \qty{3.924}{N}$ and $m_1 a = \qty{2.0}{kg} \times \qty{1.962}{m/s^2} = \qty{3.924}{N}$. The tension is less than the weight of the hanging mass, because that mass speeds up downward. Two limiting cases (@sec:nla-method) also fit. With no friction, $a = m_2 g / (m_1 + m_2) = \qty{3.27}{m/s^2}$. With a block of almost no mass, $a$ tends to $g$, and the hanging mass falls freely.
:::

::: figure fig:nla-table-pulley {fig=s14-13-table-pulley width=1 interactive=nla-table-pulley}
(a) A block on a level table, joined by a light string over a light smooth pulley to a hanging mass. (b) The free-body diagram of the block and (c) that of the hanging mass, with the forces of @ex:nla-table to one scale. Compare the pull of the string with the weight of the hanging mass.
:::

## When the block starts

The equations above hold while the block slides. At rest, static friction takes the place of kinetic friction, and it takes any size up to $\mu_s F_N$ (@eq:frc-static). With both bodies at rest, $a = 0$, so the string holds the hanging mass up with $F_T = m_2 g$. Static friction on the block balances this pull, up to the limit $\mu_s m_1 g$. So the block starts when
$$ m_2 > \mu_s m_1 . $$ {#eq:nla-table-start}

Both sides are masses, and $g$ has dropped out, so the rule would hold on the Moon too. Take the block of @ex:nla-table with $\mu_s = 0.30$. It starts when the hanging mass passes $\mu_s m_1 = 0.30 \times \qty{2.0}{kg} = \qty{0.60}{kg}$.

@fig:nla-table-start follows the system as the hanging mass grows from zero. Up to \qty{0.60}{kg} nothing moves, and the tension equals the weight of the hanging mass. Past this load, friction drops from $\mu_s F_N$ to $\mu_k F_N$. So the acceleration jumps from zero to \qty{0.7546}{m/s^2} at once, by @eq:nla-table. At the same moment the tension falls below the weight of the hanging mass, from \qty{5.886}{N} to \qty{5.433}{N}. A hanging mass above \qty{0.40}{kg} and up to \qty{0.60}{kg} cannot start the block. After a small push, though, the block keeps sliding and speeds up, because $m_2 > \mu_k m_1$.

::: figure fig:nla-table-start {fig=s14-13-table-start width=1}
The block of @ex:nla-table, with $\mu_s = 0.30$ and $\mu_k = 0.20$, against the hanging mass. (a) The acceleration, with the dashed curve for a table with no friction. (b) The tension, with the dashed line for the weight of the hanging mass. Look at the jump where the block starts.
:::

In the moving version of @fig:nla-table-pulley you set the two masses and the coefficients of friction. You see whether the block starts and how fast it then speeds up.

::: check chk:nla-table-pulley
1. A block of \qty{3.0}{kg} on a smooth, level table is pulled by a hanging mass of \qty{1.0}{kg}. Find the acceleration and the tension.
2. In @ex:nla-table the tension is less than \qty{9.81}{N}. Why?
3. A block of \qty{4.0}{kg} has $\mu_s = 0.25$ with the table. Which hanging masses start it?
4. The hanging mass of @ex:nla-table starts from rest. How far does it fall in \qty{0.50}{s}?
5. Double both masses of @ex:nla-table. What happens to the acceleration and to the tension?
:::
