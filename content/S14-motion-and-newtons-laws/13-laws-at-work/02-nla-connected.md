---
title: Connected bodies
---

A toy train, a car with a trailer and two bottles on one string have something in common. A link between the bodies makes them move together. This section shows how to treat such bodies with the method of @sec:nla-method, one body at a time or all of them as one.

## Bodies that move together

Bodies are **connected bodies** when a link makes them move together, with the same size of acceleration. The link can be a string that stays tight, a rigid bar or a push between two faces that stay in contact. The link exerts forces on the bodies, and these forces are often what you want to know.

You can choose the system in two ways, as in @sec:trd-systems. Take all the bodies as one system, and the forces between them are internal, so they cancel. The second law for the whole system then gives the acceleration in one line (@eq:trd-system). Take each body on its own, and the force of the link on that body becomes external. The second law for that body then gives the force of the link. A good plan uses both: the whole system for the acceleration, and one body for each force of a link.

## A train of three carts

::: example ex:nla-train (A train of three carts)
Three carts stand in a row on a smooth level track, @fig:nla-train. From the front, their masses are $m_1 = \qty{1.0}{kg}$, $m_2 = \qty{1.5}{kg}$ and $m_3 = \qty{1.5}{kg}$. Light strings that do not stretch link the carts. A string on the front cart pulls forward with $F = \qty{12}{N}$. Find the acceleration and the pull of each string between the carts.

Inputs: $m_1$, $m_2$, $m_3$ and $F$ as above. The track is smooth and level, the strings are light, and the air drag is too small to count. Call the pull of the string between the front and the middle cart $F_{T1}$, and the pull of the string between the middle and the rear cart $F_{T2}$.

Estimate: \qty{12}{N} pulls \qty{4}{kg} in all, so the acceleration is about \qty{3}{m/s^2}. Each string pulls less than \qty{12}{N}, because it speeds up only the carts behind it.

*The bodies:* the whole train first, then each cart. *The diagrams:* @fig:nla-train shows the three carts. On each cart the weight and the push of the track balance, so only the forces along the track count. *The axes:* forward is positive for all three carts. *The link:* the strings stay tight, so all three carts have the same acceleration $a$.

*Solve.* For the whole train, the pulls of the strings between the carts are internal. The only external force along the track is $F$, so
$$ a = \frac{F}{m_1 + m_2 + m_3} = \frac{\qty{12}{N}}{\qty{1.0}{kg} + \qty{1.5}{kg} + \qty{1.5}{kg}} = \qty{3.0}{m/s^2} . $$
On the rear cart the only force along the track is $F_{T2}$, so
$$ F_{T2} = m_3\, a = \qty{1.5}{kg} \times \qty{3.0}{m/s^2} = \qty{4.5}{N} . $$
The middle cart has $F_{T1}$ forward and $F_{T2}$ backward, so $F_{T1} - F_{T2} = m_2\, a$, and
$$ F_{T1} = F_{T2} + m_2\, a = \qty{4.5}{N} + \qty{1.5}{kg} \times \qty{3.0}{m/s^2} = \qty{9.0}{N} . $$

Units: $\mathrm{N/kg} = \mathrm{m/s^2}$, and $\mathrm{kg \cdot m/s^2} = \mathrm{N}$.

Check: the front cart has not been used yet, so it gives a free test. Its net force is $F - F_{T1} = \qty{12}{N} - \qty{9.0}{N} = \qty{3.0}{N}$, and $m_1\, a = \qty{1.0}{kg} \times \qty{3.0}{m/s^2} = \qty{3.0}{N}$. The two agree. For a limiting case, make the rear cart very light. Then $F_{T2} = m_3\, a$ goes to zero, as it must for a string that pulls on nothing.
:::

::: figure fig:nla-train {fig=s14-13-train width=1}
The train of @ex:nla-train. Top: three carts, linked by strings, pulled forward with \qty{12}{N}. Below: the free-body diagram of each cart, with the forces to one scale. The weight and the push of the track balance on each cart. Along the track, the net force is \qty{3.0}{N} on the front cart and \qty{4.5}{N} on each of the other two.
:::

The pulls fall from \qty{12}{N} at the front to \qty{9.0}{N} and then \qty{4.5}{N} toward the rear. Each string pulls with the mass of the carts behind it times the acceleration. The string at the front speeds up the whole train, and the string at the rear speeds up one cart. For this reason, in a long freight train, the coupling behind the engine carries the largest pull.

## Which end you pull

Does it matter at which end you pull a pair of connected bodies? @ex:trd-blocks answered this for two blocks that push on each other. @fig:nla-two-blocks gives the same test for a string. Blocks of \qty{3.0}{kg} and \qty{1.0}{kg} stand on a smooth table, linked by a light string, and a hand pulls with \qty{6.0}{N}.

The acceleration does not change: $a = \qty{6.0}{N} / \qty{4.0}{kg} = \qty{1.5}{m/s^2}$ either way. The pull of the string changes. Pull the large block, and the string speeds up the small block only, so it pulls with $\qty{1.0}{kg} \times \qty{1.5}{m/s^2} = \qty{1.5}{N}$. Pull the small block, and the string speeds up the large block, so it pulls with $\qty{3.0}{kg} \times \qty{1.5}{m/s^2} = \qty{4.5}{N}$. A weak string can hold in the first case and break in the second.

::: figure fig:nla-two-blocks {fig=s14-13-two-blocks width=0.9}
Two blocks linked by a string on a smooth table, pulled with \qty{6.0}{N} at one end. (a) Pulled at the large block, the string pulls each block with \qty{1.5}{N}. (b) Pulled at the small block, it pulls with \qty{4.5}{N}. The acceleration is \qty{1.5}{m/s^2} in both cases.
:::

## A string can only pull

A string pulls along its own line, toward its middle. It cannot push. Push the rear cart of the train forward, and the strings go slack. The rear cart then speeds up on its own, until it runs into the middle cart. The link of step 5 holds only while each string stays tight. A bar or a push between two faces can push, so a bar can also slow a trailer down.

The method of this section uses three more conditions. The strings are light, so the pull is the same at both ends of each string. A heavy chain needs a net force to speed up its own mass, so its pull falls along its length. The track is smooth, so the only forces along it are the pulls of the strings. With friction, each cart has one more force on its diagram (@sec:frc-friction). The track is level, so the weights have no part along it. On a slope, part of each weight acts along the track (@sec:frc-slope-parts).

::: check chk:nla-connected
1. What makes two bodies connected bodies? Give two kinds of link.
2. Why do the pulls of the strings between the carts not appear in the second law for the whole train?
3. Take away the rear cart of @ex:nla-train and pull with the same \qty{12}{N}. Find the acceleration and the pull of the one string between the carts.
4. In @fig:nla-two-blocks, why does the string pull harder when the hand pulls the small block?
5. A hand pushes the rear cart of @ex:nla-train forward with \qty{12}{N}. What do the strings do, and what is the acceleration of the rear cart at first?
:::
