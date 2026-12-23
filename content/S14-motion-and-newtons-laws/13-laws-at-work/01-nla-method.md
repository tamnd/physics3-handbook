---
title: A method for any problem
---

A bucket on a rope, a train of toy carts and two bottles over a pulley look like three new problems. Under the surface they are one problem: some bodies, the forces on each, and the second law for each body. This section turns the five steps of @sec:snd-method into one method for any number of bodies. It also gives two ways to test an answer before you trust it.

## Seven steps

The method of @sec:snd-method works on one body. In this chapter the bodies come in twos and threes, tied by strings, so the method needs two more steps. One step links the bodies, and the last step checks the answer. @fig:nla-method shows the seven steps as a flow chart, with the bucket of @ex:nla-bucket at each step.

1. *The bodies.* Say which bodies you study. Each body that has its own acceleration gets its own diagram.
2. *The diagrams.* Draw the free-body diagram of each body, as in @sec:trd-fbd. Name each force by the body that exerts it: the string, the Earth (the weight) or the table.
3. *The axes.* Give each body an axis along its own motion. Point it the way you expect the body to move.
4. *The second law.* For each body, add the signed forces along its axis and write $F_\text{net} = ma$ (@eq:snd-second-law). Forces at right angles to the axis balance, because the body does not speed up that way.
5. *The link.* Write down what the bodies share. A string that does not stretch and stays tight gives them the same size of acceleration. A light string over a light smooth pulley has the same tension at both ends (@sec:spr-tension).
6. *Solve.* You now have as many equations as unknowns. Solve them for the acceleration first, then for the forces.
7. *Check.* Test the answer with its units and with the limiting cases below.

Step 3 saves work later: two bottles over a pulley move in opposite directions, one up and one down. Give the rising bottle an axis up and the falling bottle an axis down. Then both have the same positive $a$, and step 5 is one short line. If $a$ comes out negative, the bodies move the other way.

::: figure fig:nla-method {fig=s14-13-method width=1 interactive=nla-method}
The seven steps of the method as a flow chart, for the bucket of @ex:nla-bucket. Under each step is what that step gives for the bucket. Follow the arrows: the check comes after the answer, not before it.
:::

In the moving version of the figure, you go through the steps one at a time and change the pull on the rope.

## A bucket on a rope

::: example ex:nla-bucket (A bucket pulled up on a rope)
The bucket of @fig:spr-pulley has a mass $m = \qty{5.0}{kg}$. It hangs from a light rope over a light smooth pulley, and the person now pulls the free end down with \qty{60}{N}, @fig:nla-bucket. Find the acceleration of the bucket, and the time it takes to rise \qty{2.0}{m} from rest.

Inputs: $m = \qty{5.0}{kg}$, the pull of the hand $F = \qty{60}{N}$, the rise $\Delta x = \qty{2.0}{m}$, $g = \const{g}$. The rope and the pulley are light, the pulley is smooth, and the air drag is too small to count.

Estimate: the weight is about \qty{50}{N}, so the net force is about \qty{10}{N} up, and on a mass of \qty{5}{kg} this gives about \qty{2}{m/s^2}.

*The bodies:* the bucket. *The diagrams:* two forces act on it, the pull of the rope $F_T$ up and the weight $mg = \qty{49.05}{N}$ down. *The axes:* up is positive, the way the bucket will move. *The second law:* $F_T - mg = ma$. *The link:* the rope passes on the pull of the hand, so $F_T = F = \qty{60}{N}$. *Solve:*
$$ a = \frac{F_T - mg}{m} = \frac{\qty{60}{N} - \qty{49.05}{N}}{\qty{5.0}{kg}} = \qty{2.19}{m/s^2} \approx \qty{2.2}{m/s^2} , $$
up. The bucket starts from rest, so @eq:acc-x gives $\Delta x = \frac{1}{2} a t^2$, and
$$ t = \sqrt{\frac{2\,\Delta x}{a}} = \qty{1.351}{s} \approx \qty{1.4}{s} . $$

Units: $\mathrm{N/kg} = \mathrm{m/s^2}$, and $\sqrt{\mathrm{m}/(\mathrm{m/s^2})} = \sqrt{\mathrm{s^2}} = \mathrm{s}$.

Check: put two limiting cases into the formula for $a$. A pull of \qty{49.05}{N}, equal to the weight, gives $a = 0$, and the bucket stays at rest, as in @sec:spr-tension. No pull at all gives $a = -g$, and the bucket falls freely. Both answers are right.
:::

::: figure fig:nla-bucket {fig=s14-13-bucket width=1}
The bucket of @ex:nla-bucket. (a) A person pulls down on the rope, and the bucket speeds up as it rises. (b) The free-body diagram of the bucket, with the forces to one scale. (c) Three pulls on the rope, each with its diagram: compare the pull of the rope with the weight in each.
:::

## Limiting cases

A formula can have the right units and still be wrong, so you need a second test. How can you test a formula without a lab? The best test costs no more than a line of arithmetic. A **limiting case** is a value of an input at which you know the answer without the formula. Often it is an input of zero, two inputs that are equal, or one input much larger than another. Put that value into the formula, and if it does not give the answer that you know, the formula is wrong.

Three limiting cases come back again and again in this chapter. When a force goes to zero, the body moves as if that force were not there; with only its weight, it falls with $a = g$ down. When two pulls on a body are equal and opposite, its acceleration is zero. When one mass is much larger than the others, the small masses hardly matter. The large one then moves as if it were on its own.

Here is a limiting case at work: a student forgets the weight of the bucket and writes $a = F_T/m$. With no pull, this formula gives $a = 0$, so a bucket that you let go would float in the air. That is wrong, so the formula is wrong. A formula that passes two or three limiting cases and the test of units is often right, but not always. A formula that fails one of them is always wrong.

## The units as a check

Each term of a sum must have the same unit, and both sides of an equation too. In $F_T - mg = ma$ each term is in newtons. An equation such as $F_T = m_1 + m_2 g$ adds a mass to a force, so it must be wrong, whatever the numbers. At the end, write the unit of each symbol in the result and simplify. The unit must be that of the quantity you want: $\mathrm{m/s^2}$ for an acceleration, $\mathrm{N}$ for a force, $\mathrm{s}$ for a time.

## A checklist

Most wrong answers in this chapter come from a few mistakes, so read your diagrams and equations against this list before you solve them.

- Every arrow on a diagram has a body that exerts it. There is no "force of the motion" and no force $ma$: $ma$ is what the forces cause, not one of them (@sec:snd-law).
- A string pulls along its own line, away from the body. It never pushes.
- The tension in a string equals the weight of the body that hangs from it only when that body has no acceleration (@sec:spr-tension).
- The sign of each force follows the axis of its own body.
- The answer has a unit and a direction, and its size makes sense next to your estimate.

::: check chk:nla-method
1. Name the seven steps of the method in order.
2. Two bottles hang from one string over a pulley. Why do their axes point in opposite directions?
3. A student finds $a = F_T/m$ for the bucket of @ex:nla-bucket. Which limiting case shows that this formula is wrong?
4. Why must the equation $F_T = m_1 + m_2 g$ be wrong?
5. The person pulls the rope of @ex:nla-bucket with \qty{40}{N}. Which way does the bucket accelerate, and how fast?
:::
