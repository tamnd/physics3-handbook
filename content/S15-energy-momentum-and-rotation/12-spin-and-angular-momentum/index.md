---
title: Angular momentum
---

::: figure fig:amo-opening {fig=s15-12-opening width=0.9}
A skater in a spin on one skate, with the arms out and with the arms in. Look at the arrows over the head: the same body turns about the same axis at two different rates.
:::

A figure skater starts a spin on the point of one skate, with the arms stretched out to the sides, @fig:amo-opening. The turn is slow until the skater pulls the arms in to the chest, and then the spin becomes much faster. When the arms go out again, the spin slows down. Nobody pushes the skater, and the ice gives almost no grip. Many people expect a spin to need a push to keep going, and a push to go faster. A diver in the air and a cat that falls upside down use the same trick, with nothing to push on. Why does a skater spin faster with the arms in?

Chapters 6 and 7 used momentum, a quantity that a closed system keeps. Chapters 9 to 11 described a turn, its cause and the resistance of a body to it. This chapter joins these ideas. @sec:amo-angular-momentum defines the angular momentum of a turning body and of a small body, and shows how a torque changes it. @sec:amo-conservation shows that the angular momentum stays the same when no outside torque acts, even when the body changes its shape. @sec:amo-spin-energy finds the kinetic energy of a spin. @sec:amo-earth uses the same law for the length of the day and for the orbit of the Earth. @sec:amo-chair-lab measures the effect at home with a swivel chair, two bottles and a phone, and @sec:amo-misconceptions takes up four wrong ideas.

::: note {for=teachers}
Goal: angular momentum is conserved when no outside torque acts, even when the body changes its shape. Many learners think that a spin needs a push to keep going, and that a faster spin needs a push from somewhere. How to help: show the effect before any equation. A volunteer sits on a swivel chair that turns freely, with a full bottle of water in each hand and the arms out. Start a slow turn, then ask the volunteer to pull the bottles in to the chest. The chair speeds up with no push, and it slows again when the arms go out. Keep the turn slow and let the volunteer stop the chair with the feet. Let learners explain the result in their own words, and then give the equations. Run the Predict below as an interactive lecture demonstration [@sokoloff1997].
:::

## Goals

After this chapter you can:

- find the angular momentum of a body that turns about a fixed axis, and of a small body about an axis;
- state the conservation of angular momentum with its condition, and use it for a skater, a diver, a falling cat and a swivel chair;
- explain why the kinetic energy of a skater grows when the arms are pulled in;
- use angular momentum to explain the slow lengthening of the day and the second law of Kepler.

## Are you ready?

Each question names the place where you met its idea.

::: check chk:amo-ready
1. A force of \qty{20}{N} acts on a door at right angles, \qty{0.40}{m} from the hinge. Find its torque about the hinge. (@sec:trq-turning-effect)
2. A wheel turns at 60 rpm. Find its angular velocity in rad/s. (@sec:rot-angular-velocity)
3. A solid disc of \qty{4.0}{kg} and radius \qty{0.10}{m} turns about its axle at \qty{10}{rad/s}. Find its moment of inertia and its rotational kinetic energy. (@sec:moi-shapes, @sec:moi-rolling)
4. A cart of \qty{0.50}{kg} moves at \qty{2.0}{m/s}. Find its momentum. It hits a cart of \qty{0.50}{kg} at rest, and the two stick together. Find their speed right after the hit. (@sec:imp-momentum, @sec:mom-sticky)
5. A steady force of \qty{30}{N} pulls a box \qty{0.40}{m} along the line of the force. Find the work that the force does. (@sec:wrk-force-and-distance)
:::

## Predict

Look again at @fig:amo-opening. The skater pulls the arms in and spins faster, with no push from outside. Does the skater gain kinetic energy in this change, lose it, or keep the same amount? If the energy changes, say where it comes from or where it goes. Write down your answer and your reason before you read on; @sec:amo-spin-energy gives the answer.
