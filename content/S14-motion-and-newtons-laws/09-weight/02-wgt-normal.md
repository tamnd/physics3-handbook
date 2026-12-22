---
title: The normal force
---

A book lies on a table. The Earth pulls it down with its weight, but the book does not move. So some force pushes it up. The table does not look like a spring, and it does not move. How can it push? This section answers with a chain of three supports.

## A spring, a board and a table

Put a book on a soft spring that stands on the table. The spring gets shorter until its push up on the book equals the weight of the book. Here you can see that the support pushes: the spring is pressed, and a pressed spring pushes back.

Now put the book on a thin board that lies across two bricks. The board bends down under the book. A bent board pushes back, as a spring does. A thicker board bends less, but it still pushes up with the same force, because the book is still at rest. Last, put the book on the table. The table also bends, but by an amount too small to see. @fig:wgt-bridge shows the three supports side by side.

::: figure fig:wgt-bridge {fig=s14-09-bridge width=1 interactive=wgt-bridge}
A book of the same mass on three supports. (a) A soft spring. (b) A thin board across two bricks. (c) A table. The dent is drawn much larger than it is, and the dashed lines mark the top of each support without the book. Look at the push of each support: it is the same in all three, and it equals the weight of the book.
:::

The push of a surface that is pressed is the **normal force**. Its symbol is $F_N$. In mathematics the word "normal" means perpendicular. A surface pushes perpendicular to itself, so the name fits. A stiff surface needs a small dent for a large push, and a soft surface needs a large dent. The size of the dent depends on the support, but the push does not: the book is at rest, so the push always equals the weight.

You can see the dent of a table with a small mirror and a laser pointer. Lay the mirror flat on the table and shine the laser onto it so that the spot falls on a far wall. Press on the table near the mirror. The spot on the wall moves, because the top of the table bends a little and tilts the mirror. Never point the laser at an eye.

## Atoms as springs

Why does a solid push back when it is pressed? A solid is made of atoms. Forces between neighbouring atoms hold each atom near its place. These forces act like small, stiff springs, @fig:wgt-atoms. The book presses the top layer of atoms closer to the layer under it. The bonds push back, and the layers under them push too.

::: figure fig:wgt-atoms {fig=s14-09-atoms width=0.9}
A model of the top of a table: atoms joined by springs. Under the book the top layers are pressed closer together, and the springs push up on the book. The shifts of the atoms are drawn much larger than they are.
:::

The springs between atoms are stiff, so a tiny dent gives a large push. The table presses up harder and harder as the book sinks in. The book stops sinking when the push up equals the weight. All of this happens in a small fraction of a second when you put the book down.

This is the third law at work (@law:trd-third-law). The book pushes down on the table, and the table pushes up on the book with a force of equal size. The weight of the book and the normal force on it are not a pair: they act on the same body, and the weight comes from the Earth (@mis:trd-weight-normal-pair).

## The direction of the normal force

The normal force is always perpendicular to the surface, and it points away from the surface, into the body. On a level table it points straight up. Press your hand flat on a wall, and the wall pushes your hand sideways, back toward you. On a slope it points up and away from the slope, at a tilt, @fig:wgt-perp.

::: figure fig:wgt-perp {fig=s14-09-perp width=1}
The normal force is perpendicular to the surface. (a) A box on a level table: the normal force of the table points up. (b) A hand pressed on a wall: the normal force of the wall points sideways. (c) A box on a slope: the normal force of the slope is tilted. The small squares mark the right angles.
:::

A surface can only push. It cannot pull a body toward itself. Lift the book a little off the table, and the contact ends. The normal force is then zero.

## Not always equal to the weight

When a book rests on a level table and nothing else touches it, two forces act on it: the weight down and the normal force up. The book is at rest, so the net force is zero, and $F_N = F_g$. But this is only one case. If a third force acts on the book, or if the book speeds up or slows down, the normal force is different.

Press down on the book with your hand. The table must now hold up the weight and your push too. The book sinks a little further into the table, and the table pushes harder. Pull the book up with a cord, and the table has less to hold. The normal force gets smaller. @fig:wgt-push-pull shows both cases.

::: example ex:wgt-book-push (A book pushed and pulled)
A book of mass \qty{2.0}{kg} lies on a level table. (a) A hand pushes straight down on it with \qty{5.0}{N}. (b) A cord pulls straight up on it with \qty{5.0}{N}. In each case the book stays at rest. Find the normal force of the table on the book.

Inputs: $m = \qty{2.0}{kg}$; $g = \const{g}$; the push or the pull, \qty{5.0}{N}. Take up as positive.

Estimate: the weight is about \qty{20}{N}. The push adds about \qty{5}{N} to the load on the table, and the pull takes away about \qty{5}{N}. So the normal force is about \qty{25}{N} in (a) and about \qty{15}{N} in (b).

The weight of the book is
$$ F_g = m g = \qty{19.6}{N} . $$

(a) Three forces act on the book: the normal force of the table up, the weight down, and the push of the hand down. The book is at rest, so the net force is zero (@law:inr-first-law):
$$ F_N - F_g - \qty{5.0}{N} = 0 , \qquad F_N = \qty{19.6}{N} + \qty{5.0}{N} = \qty{24.6}{N} . $$

(b) The pull of the cord now points up:
$$ F_N + \qty{5.0}{N} - F_g = 0 , \qquad F_N = \qty{19.6}{N} - \qty{5.0}{N} = \qty{14.6}{N} . $$

Units: every term is a force, in newtons.

Check: both results lie close to the estimates. In (b) the normal force is still positive, so the book stays on the table. A pull of more than \qty{19.6}{N} would lift the book, and the normal force would be zero.
:::

::: figure fig:wgt-push-pull {fig=s14-09-push-pull width=1 interactive=wgt-push-pull}
The book of @ex:wgt-book-push with its free-body diagram, all arrows to one scale. (a) A hand pushes down on it: the normal force of the table is larger than the weight. (b) A cord pulls up on it: the normal force is smaller than the weight. The weight is the same in both panels.
:::

The method is the same in every problem with a normal force. Draw the free-body diagram (@sec:trd-fbd). Choose up as positive. Write the second law for the vertical forces, with the acceleration of the body (@sec:snd-method). Then solve it for $F_N$. Never write $F_N = F_g$ before you have checked the other forces and the acceleration. @sec:wgt-lifts uses this method for a body in a lift that speeds up.

On a slope, the normal force is tilted, and the weight points straight down. So the two forces cannot balance each other. Friction holds the box in place on the slope. The normal force there is smaller than the weight, and it gets smaller as the slope gets steeper. Chapter 10 finds how much smaller.

::: check chk:wgt-normal
1. What is the normal force? In which direction does it point?
2. A box of \qty{1.5}{kg} rests on a level floor. Find the normal force of the floor on the box.
3. You push straight down on the box of question 2 with \qty{10}{N}. Find the normal force now.
4. A bag of \qty{3.0}{kg} lies on the floor. You pull it straight up with \qty{20}{N}, and it does not move. Find the normal force of the floor. What happens if you pull with \qty{30}{N}?
5. A table does not seem to change shape under a book. Explain how it can push up on the book.
:::
