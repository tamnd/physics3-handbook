---
title: Free-body diagrams
---

Which forces go into the sum of the second law? Only the forces on one body (@sec:snd-method). But the third law gives each of these forces a partner, and the partner acts on another body. So each force that you need comes with one that you do not need, and the two are easy to mix up. A drawing of one body with its forces keeps them apart.

## Drawing a free-body diagram

A **free-body diagram** is a drawing of one body, cut free from everything around it, with every force on that body as an arrow. It shows the forces on the body and nothing else: no force that the body exerts, no velocity and no other body.

@fig:trd-fbd-steps shows the steps for a book that a hand pushes along a table. The book speeds up to the right.

1. *Choose the body.* Draw a line around it in the sketch, as the dashed oval in (a). The line cuts each body that touches it.
2. *Find the forces.* Start with the weight: the Earth pulls every body near it. Then follow the line around the body. Each body that touches it can push or pull on it: a surface, a rope, a hand. Apart from the weight, and the pull of a magnet if there is one, each force needs contact. In (a) the line cuts the hand and the table.
3. *Draw the dot.* Draw the body as a dot, and draw each force as an arrow from the dot, in the direction of the force. Give the arrows lengths in proportion to the sizes of the forces, when you know them.
4. *Name each force.* Write the name of each arrow with the body that exerts it, as "push of the hand" or "weight".
5. *Add the acceleration beside it.* If you know its direction, draw it as a thin arrow beside the diagram, not from the dot. It is not a force.

::: figure fig:trd-fbd-steps {fig=s14-08-fbd-steps width=1 interactive=trd-fbd-builder}
The free-body diagram of a book that a hand pushes along a table. (a) The dashed line marks the one body. It cuts the hand and the table, the two bodies that touch the book. (b) The book as a dot, with its four forces. The acceleration is drawn beside the dot, because it is not a force.
:::

The book has four forces. The Earth pulls it down, and the table touches it, so the table pushes it up and rubs on it. The hand pushes it to the right. The book does not move up or down, so the push of the table and the weight have the same length (@sec:inr-equilibrium). The book speeds up to the right, so the push of the hand is longer than the friction of the table.

The push of the table and the friction of the table both come from the table. They are two parts of one force of contact, but we draw them as two arrows. Chapter 9 names the first part, and Chapter 10 studies the second. The diagram is now step 2 of the method of @sec:snd-method, ready for an axis and a sum.

## Common errors

@fig:trd-fbd-errors shows three arrows that do not belong in a free-body diagram.

- *A force of motion.* A puck slides on smooth ice (a). The stick has left it, and nothing pushes it forward. By the first law it keeps its velocity with no net force (@law:inr-first-law). A velocity is not a force.
- *A force that the body exerts.* A book rests on a table (b). The book pushes down on the table, but this push acts on the table. It belongs in the free-body diagram of the table. The two forces of a pair never appear in one free-body diagram.
- *A force from a body that has left.* A ball flies through the air after a throw (c). The hand no longer touches it, so the hand cannot push it. Leave out the air: the weight is then the only force, even while the ball still rises.

A fourth error is to draw $m\mathbf{a}$ as an arrow. The product $m\mathbf{a}$ is not a force. By the second law it is equal to the net force, the sum of the forces of the diagram. Ask of each arrow: which body exerts this force? If no body does, the arrow does not belong.

::: figure fig:trd-fbd-errors {fig=s14-08-fbd-errors width=1}
Three wrong arrows, each drawn dashed and crossed out. (a) A puck that slides to the right has no "force of motion". (b) The push of the book on the table acts on the table, not on the book. (c) A ball in flight has no push of the hand. The air is left out.
:::

::: example ex:trd-lamp (A lamp on a cord)
A lamp with a weight of \qty{12}{N} hangs at rest from a ceiling on a light cord. Draw the free-body diagram of the lamp and of the cord. Find each force, and name the partner of each one.

*The lamp.* A line around the lamp cuts only the cord. The lamp has two forces: its weight, \qty{12}{N} down, and the pull of the cord on the lamp, up. The lamp is at rest, so the net force on it is zero (@sec:inr-equilibrium). So the pull of the cord on the lamp is \qty{12}{N} up, @fig:trd-lamp (b).

*The cord.* The cord is light, so we leave out its weight. A line around the cord cuts the lamp at the bottom and the ceiling at the top. The pull of the lamp on the cord is the partner of the pull of the cord on the lamp. By the third law it is \qty{12}{N}, down. The cord is at rest, so the pull of the ceiling on the cord is \qty{12}{N} up (c).

*The partners.* Swap the two names of each force.

- The pull of the cord on the lamp and the pull of the lamp on the cord are a pair, \qty{12}{N} each.
- The partner of the pull of the ceiling on the cord is the pull of the cord on the ceiling, \qty{12}{N} down. It acts on the ceiling.
- The partner of the weight of the lamp is the pull of the lamp on the Earth, \qty{12}{N} up. It acts on the Earth.

The weight of the lamp and the pull of the cord on the lamp are equal, but they are not a pair. They are equal because the lamp is at rest. Cut the cord: the pull of the cord is gone, but the weight stays, and the lamp falls.

Check: each arrow in (b) acts on the lamp, and each arrow in (c) acts on the cord. No pair appears in one diagram. Chapter 12 studies the pull of ropes and cords.
:::

::: figure fig:trd-lamp {fig=s14-08-lamp width=1}
The lamp of @ex:trd-lamp. (a) The lamp hangs from the ceiling on a light cord. (b) The free-body diagram of the lamp. (c) The free-body diagram of the cord. The arrows are to one scale. The two arrows with one stroke are an interaction pair, and they appear in two different diagrams.
:::

::: check chk:trd-fbd
1. What does a free-body diagram show? Name two things that it never shows.
2. A ball rolls at a steady speed along a level floor. Leave out the air. Draw its free-body diagram, and name each force by the body that exerts it.
3. A book rests on a table. A student draws its free-body diagram with three arrows: the weight, the push of the table and the push of the book on the table. Which arrow is wrong? In which free-body diagram does it belong?
4. A ball is thrown straight up, and it is still on its way up. Leave out the air. Draw its free-body diagram. Is there an upward force on the ball?
5. A picture with a weight of \qty{20}{N} hangs at rest on one vertical wire. Draw the free-body diagram of the picture. Find the pull of the wire on the picture and the pull of the picture on the wire, each with its direction.
:::
