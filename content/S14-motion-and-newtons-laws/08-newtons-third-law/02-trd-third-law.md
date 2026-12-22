---
title: The third law
---

How large are the two forces of an interaction? Hook two spring scales together and pull them apart, one in each hand, @fig:trd-scales (a). Each scale shows the pull on its own hook. So scale 1 shows the pull of scale 2 on scale 1, and scale 2 shows the pull of scale 1 on scale 2. Both scales show the same reading. Pull harder, or hook one scale to a wall: the two readings change together, and they stay equal. You can measure this yourself in @lab:trd-two-scales.

::: figure fig:trd-scales {fig=s14-08-scales width=1}
Two spring scales hooked together. (a) Two hands pull the free ends apart. (b) A wall holds one end and a hand pulls the other. (c) The hand pulls harder. In each row the two pointers stand at the same tick. No values are given: @sec:trd-scales-lab measures them.
:::

## Newton's third law

Measurements like these, with scales, force plates and colliding carts, all give the same result. It is the third law of motion.

::: law law:trd-third-law (Newton's third law) {evidence=lab:trd-two-scales lean="none: an empirical law; the evidence is the two scales of the lab, force plates, colliding carts and every pair of forces that has been measured"}
When body A exerts a force on body B, body B exerts a force on body A. The two forces have the same size and opposite directions. They are of the same type, and they act on different bodies.
:::

**Newton's third law** says that forces come only in interaction pairs. With the names of @sec:trd-interactions, it is one equation:

$$ \mathbf{F}_\text{AB} = -\mathbf{F}_\text{BA} $$ {#eq:trd-third-law}

The minus sign gives the opposite direction. The size of the two forces is the same, $F_\text{AB} = F_\text{BA}$. On a line, with one axis, the two forces have the same size and opposite signs.

Note what the law does not need. It holds at every instant, while the forces grow or shrink, as the skaters push apart. It holds for bodies at rest and for bodies in motion, fast or slow, light or heavy. It holds for pushes of contact and for pulls at a distance, such as the pull of gravity. You never need to know which body "started" the interaction.

Two of the examples of Newton are these [@newton1999, p. 417]. If you press a stone with your finger, the stone presses your finger. If a horse pulls a stone with a rope, the rope also pulls the horse back toward the stone. It pulls the horse back as much as it pulls the stone forward.

## The truck and the fly

Now answer the Predict, @fig:trd-predict. The push of the truck on the fly and the push of the fly on the truck are an interaction pair. By the third law they have the same size, at every instant of the hit. Many people expect the truck to push harder because it is larger and faster. The third law says no.

Why then does the fly suffer, while the driver feels nothing? The answer is the second law, $a = F_\text{net}/m$ (@law:snd-second-law). The same force acts on two masses that differ by a huge factor, @fig:trd-truck-fly. Take a fly of \qty{20}{mg}, or \qty{2.0e-5}{kg}, and a truck of \qty{1.0e4}{kg} at \qty{25}{m/s}. Say that the fly reaches the speed of the truck in about \qty{1.0}{ms}.

The acceleration of the fly is then about $\qty{25}{m/s} / \qty{0.0010}{s} = \qty{2.5e4}{m/s^2}$. The force on it is $\qty{2.0e-5}{kg} \times \qty{2.5e4}{m/s^2} = \qty{0.50}{N}$. The truck gets the same \qty{0.50}{N}, backward. Its acceleration is $\qty{0.50}{N} / \qty{1.0e4}{kg} = \qty{5.0e-5}{m/s^2}$. In \qty{1.0}{ms} the truck loses only \qty{5.0e-8}{m/s} of its speed.

::: figure fig:trd-truck-fly {fig=s14-08-truck-fly width=1}
The truck and the fly of the Predict, during the hit. The fly is drawn a little in front of the windscreen so that each arrow sits on its own body. The two pushes have the same size. Not to scale.
:::

The forces are equal, but the accelerations are not. The ratio of the accelerations is the inverse ratio of the masses, $5 \times 10^{8}$. The same is true of the skaters of @fig:trd-skaters. The two pushes on them are equal, so the lighter skater gets the larger acceleration and slides away faster.

::: example ex:trd-apple (The Earth falls toward the apple)
An apple of \qty{0.20}{kg} falls from a branch \qty{1.5}{m} above the ground. The pull of the Earth on the apple is \qty{1.96}{N} (Chapter 9 shows how to find it). The mass of the Earth is \qty{5.97e24}{kg}. Find the acceleration of the Earth while the apple falls. How far does the Earth move toward the apple?

*The force on the Earth.* The pull of the Earth on the apple and the pull of the apple on the Earth are an interaction pair. By @eq:trd-third-law the apple pulls the Earth with \qty{1.96}{N}, up toward the apple, @fig:trd-apple-earth (a).

*The acceleration.* By the second law, the acceleration of the Earth is
$$ a_\text{E} = \frac{F}{m_\text{E}} = \frac{\qty{1.96}{N}}{\qty{5.97e24}{kg}} = \qty{3.3e-25}{m/s^2}. $$
Only two digits are given, as in the mass of the apple. Other bodies pull on the Earth too, but here we look only at the pull of the apple.

*The distance.* The apple and the Earth start from rest and move for the same time. So the distances that they move are in the ratio of their accelerations, which is the inverse ratio of their masses. The Earth moves
$$ d_\text{E} = \qty{1.5}{m} \times \frac{\qty{0.20}{kg}}{\qty{5.97e24}{kg}} = \qty{5.0e-26}{m}. $$
This is far smaller than a proton, about \qty{2e-15}{m} across. No instrument can see it, @fig:trd-apple-earth (b).

Check: the acceleration of the apple is $\qty{1.96}{N} / \qty{0.20}{kg} = \qty{9.8}{m/s^2}$. The ratio of the two accelerations, $9.8 / (3.3 \times 10^{-25})$, is about $3 \times 10^{25}$, the same as the ratio of the masses.
:::

::: figure fig:trd-apple-earth {fig=s14-08-apple-earth width=1}
The apple and the Earth of @ex:trd-apple; the Earth is not to scale. (a) The two pulls of gravity have the same size. (b) Only the apple has an acceleration that can be drawn.
:::

## Why the two forces do not cancel

If the two forces of a pair are equal and opposite, why does anything move? Because the two forces act on different bodies. Forces cancel only when they act on the same body: the net force (@sec:inr-force) adds the forces on one body. The two forces of a pair never appear in one sum.

A person pushes a box across a floor from rest, @fig:trd-push-box. Her hands push the box with \qty{60}{N}, and the box pushes her hands back with \qty{60}{N}. These two forces, $\mathbf{F}_\text{HB}$ and $\mathbf{F}_\text{BH}$, are a pair (H for the hands, B for the box). To find the motion of the box, add only the forces on the box. The friction of the floor on the box is \qty{50}{N} backward (Chapter 10). The net force on the box is \qty{10}{N} forward, and the box of \qty{20}{kg} gets $\qty{10}{N} / \qty{20}{kg} = \qty{0.50}{m/s^2}$.

The person of \qty{60}{kg} moves with the box, at \qty{0.50}{m/s^2}. So the net force on her is $\qty{60}{kg} \times \qty{0.50}{m/s^2} = \qty{30}{N}$ forward. The box pushes her back with \qty{60}{N}, so a forward force of \qty{90}{N} must act on her. It is the push of the floor on her feet. @sec:trd-walking shows where it comes from.

::: figure fig:trd-push-box {fig=s14-08-push-box width=1}
A person pushes a box from rest. (a) The two forces of the pair at the hands, each on its own body. (b) The forces on the box. (c) The forces on the person. The forces in (b) and (c) are drawn to one scale. The pair of (a) appears once in (b) and once in (c), never twice in one panel.
:::

So the third law tells you the size and the direction of a force on a second body. The second law tells you how each body moves. To use the second law, you must first choose one body and list only the forces on it. @sec:trd-fbd turns this into a drawing.

::: check chk:trd-third-law
1. State Newton's third law in words. Then write it as an equation for a force of body P on body Q.
2. A small car hits a heavy truck head on. Compare the force of the truck on the car with the force of the car on the truck. Then compare the accelerations of the two.
3. A ball of \qty{0.50}{kg} is kicked with a force of \qty{200}{N}. What force does the ball exert on the foot, and in which direction?
4. A student says: "A horse pulls a cart, and the cart pulls the horse back with the same force. So the two forces cancel and the cart cannot move." What is wrong with this?
5. A ball of \qty{2.0}{kg} falls freely, and the pull of the Earth on it is \qty{19.6}{N}. Find the acceleration of the Earth because of the ball. Use \qty{5.97e24}{kg} for the mass of the Earth.
:::
