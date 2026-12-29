---
title: Moment of inertia
---

::: figure fig:moi-opening {fig=s15-11-opening width=0.9}
Four bodies at the top of a board, each in its own lane: a full can, an empty can, a solid ball and a ring. Look at where the mass of each body sits.
:::

Lean a board on a pile of books and set four bodies at its top, @fig:moi-opening. They are a full can of drink, an empty can of the same size, a solid rubber ball and a ring. The ring can be a roll of tape. Let go of all four at the same moment, and they roll down side by side. The full can holds about \qty{330}{g} of drink in a can of about \qty{15}{g}. So it is more than twenty times as heavy as the empty can. Many people expect the heaviest body to win every race of this kind. The masses of the four bodies do not settle the order, though. Why does a full can win a race against an empty one?

In Chapter 9, a torque was the cause of a turn, and Chapter 10 described the turn itself. This chapter joins the two. @sec:moi-mass-and-place shows that a body is hard to turn when its mass is far from the axis, and names this property. @sec:moi-shapes gives its value for a ring, a disc, a ball and a rod. @sec:moi-second-law links the torque to the angular acceleration, as Newton's second law links a force to an acceleration. @sec:moi-rolling finds the speed of a body that rolls down a slope, and answers the question of the race.

::: note {for=teachers}
Goal: the place of the mass, not only its amount, decides how hard a body is to turn. Many learners expect the heavier body to win a rolling race. Even students who have studied rotation often recall that the spread of the mass matters, but not how it matters [@rimoldini2005]. How to help: let the class vote before any theory. Then race two solid cylinders of the same size, one of wood and one of steel. After that, race a full can against an empty one, and let learners explain each result in their own words. Run the Predict below as an interactive lecture demonstration [@sokoloff1997].
:::

## Goals

After this chapter you can:

- say how the moment of inertia depends on the mass and on where the mass is, and use the table of moments of inertia;
- use $\tau_\text{net} = I\alpha$ for a wheel with a hanging mass on a string;
- find the rotational kinetic energy, and the speed of a body that rolls without slipping;
- predict the order of a rolling race from $I/(m r^2)$, and explain why the mass does not decide it.

## Are you ready?

Each question names the place where you met its idea.

::: check chk:moi-ready
1. A force of \qty{12}{N} acts on a spanner at right angles, \qty{0.25}{m} from the bolt. Find its torque about the bolt. (@sec:trq-turning-effect)
2. A wheel of radius \qty{0.30}{m} turns at \qty{4.0}{rad/s} and speeds up at \qty{2.0}{rad/s^2}. Find the speed of a point on its rim, and the tangential acceleration of that point. (@sec:rot-angular-velocity, @sec:rot-angular-acceleration)
3. A stone of \qty{0.50}{kg} falls \qty{0.80}{m} from rest, with no air resistance. Find its kinetic energy and its speed at the end of the fall. (@sec:kpe-kinetic-energy, @sec:cen-mechanical-energy)
4. A net force of \qty{6.0}{N} acts on a body of \qty{2.0}{kg}. Find its acceleration. (@sec:snd-law)
5. Find the positive $x$ for which $x^2 = 0.36$, and the positive $x$ for which $3x^2 = 12$. (math3:S15, Chapter 2)
:::

## Predict

Look again at the four bodies of @fig:moi-opening. All four start from rest at the same height, and each one rolls and does not slide. Put them in the order in which they reach the bottom of the board. Write down your order and your reason before you read on; @sec:moi-rolling gives the answer.
