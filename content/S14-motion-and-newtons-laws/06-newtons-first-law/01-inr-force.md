---
title: Forces and net force
---

You push a door, pull a drawer and kick a ball. What do the three have in common? Each time, you act on another body. This section calls these actions forces, and it measures them, draws them as arrows and adds them.

## A force needs two bodies

A **force** is a push or a pull of one body on another body. So every force has two bodies: the body that pushes or pulls, and the body that it acts on. Name a force by both: "the push of the hand on the box", "the pull of the Earth on the apple". If you cannot name the body that pushes or pulls, there is no force.

Some forces need contact: a hand touches the box that it pushes, and a floor touches the box that stands on it. Other forces act across a gap: the Earth pulls an apple that falls, and a magnet pulls a nail before it touches the nail.

In @fig:inr-box-forces a person pushes a box along a floor. Three bodies act on the box: the hand, the Earth and the floor. The floor acts in two ways: it pushes the box up, and it rubs on the bottom of the box against the motion. Chapter 10 calls this second force friction. Panel (b) draws the four forces on the box and names each one by the body that exerts it.

::: figure fig:inr-box-forces {fig=s14-06-box-forces width=1}
(a) A person pushes a box along a floor. (b) The forces on the box. Each arrow starts at the middle of the box, and its name says which body pushes or pulls.
:::

## Size, unit and arrow

A force has a size and a direction, so it is a vector. Its unit is the newton, N. How large is a newton? To hold a small apple of \qty{100}{g} in your hand, you push up on it with about \qty{1}{N}. To hold a full bag of \qty{5}{kg}, you pull up with about \qty{50}{N}. Chapter 7 defines the newton exactly, from the second law. Until then, a spring scale measures a force. Its spring stretches more for a larger pull, and a scale beside the spring reads the force in newtons.

We draw a force as an arrow that starts on the body that the force acts on, often at its middle. It points in the direction of the push or the pull. Its length shows the size of the force to a scale, as for a velocity in Chapter 5. In print a force is $\mathbf{F}$, in bold, and its size is $F$. In the drawings of this chapter a force is a solid arrow, and a velocity is an open arrow.

## The net force on one line

Most bodies have several forces on them at the same time. The **net force** $\mathbf{F}_\text{net}$ on a body is the vector sum of all the forces on that body. Only forces on the one body go into the sum; a force that the body exerts on something else does not.

When all the forces lie on one line, choose a positive direction, as for a velocity in Chapter 2. A force in the positive direction gets a plus sign, and a force the other way gets a minus sign. Then the net force is the sum of the signed forces:
$$ F_\text{net} = F_1 + F_2 + F_3 + \dots $$ {#eq:inr-net-line}
A positive $F_\text{net}$ points in the positive direction, and a negative one points the other way.

@fig:inr-one-line shows three cases, with the positive direction to the right. Two pushes of \qty{30}{N} and \qty{20}{N} to the right give a net force of \qty{50}{N} to the right. The same two pushes in opposite directions give $30 - 20 = \qty{10}{N}$, in the direction of the larger push. Two pushes of \qty{30}{N} in opposite directions give a net force of zero.

::: figure fig:inr-one-line {fig=s14-06-one-line width=0.9}
Two forces on a box, on one line, with the positive direction to the right. (a) Both forces point to the right. (b) The forces point in opposite directions. (c) Two equal forces in opposite directions. Beside each box the same forces are drawn head to tail, and the net force is the arrow in colour.
:::

Forces whose net force is zero are **balanced forces**. A rope in a tug of war that does not move has balanced forces on it: the two teams pull equally hard in opposite directions. Balanced forces are not the same as no forces: in @fig:inr-one-line (c) two forces of \qty{30}{N} act on the box, but they cancel.

::: example ex:inr-sled (Three forces on one line)
Three children pull a sled on ice with ropes (made up). Two pull to the right with \qty{60}{N} and \qty{45}{N}, and one pulls to the left with \qty{80}{N}, @fig:inr-sled. Find the net force on the sled along the ice. Leave out the friction of the ice; it is small.

Choose the positive direction to the right. The pulls of the ropes are $F_1 = \qty{60}{N}$, $F_2 = \qty{45}{N}$ and $F_3 = \qty{-80}{N}$. By @eq:inr-net-line,
$$ F_\text{net} = F_1 + F_2 + F_3 = \qty{25}{N}. $$
The net force is \qty{25}{N} to the right.

Check: the two children on the right pull with \qty{105}{N} together, more than the \qty{80}{N} to the left. So the net force must point to the right. The pull of the Earth and the push of the ice on the sled act up and down, across this line. They do not enter this sum.
:::

::: figure fig:inr-sled {fig=s14-06-sled width=1}
(a) The sled of @ex:inr-sled seen from above, with the pull of each rope. (b) The three pulls drawn head to tail on one line. The net force in colour goes from the tail of the first arrow to the head of the last.
:::

## Forces at an angle

When the forces do not lie on one line, add them as vectors, head to tail, as the displacements of @sec:tdm-vectors. An experiment shows that forces add in this way. Tie three spring scales to a small ring on a smooth table, and pull them out at equal angles, @fig:inr-ring. When the three scales read the same, the ring stays where it is, so the three pulls balance. The sizes add to $2.0 + 2.0 + 2.0 = \qty{6.0}{N}$, not to zero, but drawn head to tail the three arrows close a triangle, and their vector sum is zero. Pull with other forces at other angles: whenever the ring stays at rest, the arrows close.

::: figure fig:inr-ring {fig=s14-06-ring width=1}
(a) Three spring scales pull a ring on a table, seen from above. The angles between them are equal. (b) The three pulls drawn head to tail close a triangle, so their vector sum is zero.
:::

For two forces at a right angle, Pythagoras' theorem (@eq:tdm-pythagoras) gives the size of the net force without a drawing:
$$ F_\text{net} = \sqrt{F_1^2 + F_2^2}. $$ {#eq:inr-net-right}
The direction comes from the ratio of the two forces, or from a protractor on a scale drawing.

::: example ex:inr-right-angle (Two forces at a right angle)
Two ropes pull a box across a smooth floor (made up). One pulls with \qty{30}{N} to the east and the other with \qty{40}{N} to the north, @fig:inr-right-angle. Find the net force on the box along the floor.

With a drawing: choose one square for \qty{10}{N}. Draw an arrow 3 squares long to the east, and from its head an arrow 4 squares long to the north. The net force is the arrow from the tail of the first arrow to the head of the second. A ruler gives 5 squares, so the net force is \qty{50}{N}.

With Pythagoras: the forces are $F_1 = \qty{30}{N}$ and $F_2 = \qty{40}{N}$, at a right angle. By @eq:inr-net-right,
$$ F_\text{net} = \sqrt{F_1^2 + F_2^2} = \qty{50}{N}. $$
Its direction is 4 north for 3 east, and a protractor on the drawing reads about $53^\circ$ from east toward north.

Check: the net force is larger than each force and smaller than their sum, \qty{70}{N}.
:::

::: figure fig:inr-right-angle {fig=s14-06-right-angle width=1}
(a) The box of @ex:inr-right-angle seen from above, with the pulls of the two ropes. (b) The scale drawing on squared paper, one square for \qty{10}{N}. The net force in colour is the long side of the right triangle.
:::

## What a net force does

What does a net force do to the motion of a body? @sec:inr-inertia gives the law, but @fig:inr-net-force shows the answer first. A box slides on a floor with no friction, and two hands push it along its line of motion. The pictures of the box are taken at equal times, and the open arrow on each picture is the velocity of the box.

In (a) the forces balance, so the box moves the same distance in each time and its velocity stays the same. In (b) the net force points forward, and the distances and the velocity grow. In (c) the net force points backward, and the distances and the velocity shrink. In the moving figure you add your own forces and watch the box. The velocity changes only when the net force is not zero.

::: figure fig:inr-net-force {fig=s14-06-net-force width=1 interactive=inr-net-force}
A box on a smooth floor, drawn at equal times, with two forces on it. (a) Balanced forces: the velocity stays the same. (b) The net force points forward: the velocity grows. (c) The net force points backward: the velocity shrinks.
:::

::: check chk:inr-force
1. For each force, name the body that exerts it and the body that it acts on. (a) A magnet holds a note on a fridge door. (b) A chair holds you up. (c) A stone falls toward the ground.
2. Forces of \qty{12}{N} to the left and \qty{20}{N} to the right act on a cart. Find the net force, with its sign, when the positive direction is to the right.
3. A force of \qty{50}{N} to the east acts on a box. Which second force makes the two forces balanced?
4. Two forces of \qty{6}{N} and \qty{8}{N} act on one body. Find the largest net force they can give, the smallest one, and the net force when they are at a right angle.
5. A friend says: "A ball in flight carries the force of the throw with it." Once the ball has left the hand, which body exerts this force?
:::
