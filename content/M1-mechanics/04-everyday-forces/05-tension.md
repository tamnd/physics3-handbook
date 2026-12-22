---
title: Tension, ropes and pulleys
---

A sailor can hold a boat against the wind with one hand, if the rope goes a few times around a post on the quay. Ropes, strings, cables and chains carry a force from one place to another, and around corners, and they can only pull. This section defines the tension of a rope, shows what a pulley does to it, and finds why a few turns around the post are enough.

## The ideal rope

Cut a rope in your mind at some point. The two parts pull on each other there, with equal and opposite forces, as Newton's third law says. The **tension** $F_T$ of the rope at that point is the size of this pull. It is a force in newtons. A rope can only pull, so the tension is never negative. A slack rope has zero tension.

@fig:ideal-rope shows a short piece of rope of mass $\Delta m$, pulled by the rope on each side. Newton's second law along the rope gives $F_{T,2} - F_{T,1} = \Delta m\,a$. The two tensions differ only by the force that is needed to accelerate the piece. An ideal rope has no mass, so for it $F_{T,2} = F_{T,1}$.

::: figure fig:ideal-rope {fig=m1-04-ideal-rope width=0.9}
(a) A short piece of rope with the pulls $F_{T,1}$ and $F_{T,2}$ of the rope on its two sides. For a rope with no mass the two pulls are equal. (b) A heavy rope that hangs from a hook: the tension grows from zero at the free end to the full weight of the rope at the top.
:::

::: model mod:ideal-rope (The ideal rope) {lean="none: a model; a rope with mass is treated in the text"}
An [ideal rope]{.idx} has no mass, it does not stretch, and it bends freely. It pulls along its own length, and the tension is the same at each point of it, also when the rope accelerates.
:::

Real ropes come close to this model when their mass is small compared with the masses they pull. A rope with mass has a tension that changes along it. A rope that hangs from a hook, as in @fig:ideal-rope, carries at each point the weight of the rope below that point. Its tension grows from zero at the free end to the full weight of the rope at the top. A long cable of a lift or a mine has to carry its own weight as well as the load, and this limits how long a steel cable can be.

## Pulleys

An [ideal pulley]{.idx} has no mass and turns with no friction. It changes the direction of a rope and leaves its tension the same. (The proof needs the turning of the wheel, in Chapter 8. A pulley with mass needs a different tension on its two sides to turn it faster.) Chapter 3 uses one pulley in the Atwood machine. Here we use pulleys to lift a heavy load with a small force, as in @fig:pulley-systems.

::: figure fig:pulley-systems {fig=m1-04-pulley-systems width=1.0}
Three ways to lift a load of weight $W$ at a constant speed with an ideal rope. (a) One fixed pulley: the pull is $W$, and only its direction changes. (b) One pulley that moves with the load: two parts of the rope hold the load, so the pull is $W/2$. (c) A block and tackle with four parts of the rope on the moving block: the pull is $W/4$. Below each part: the free-body diagram of the moving block and the load.
:::

Look at the moving block in panel (c) of @fig:pulley-systems. It rises at a constant speed, so the net force on it is zero. Four parts of one ideal rope hold it, and each part has the tension $F_T$ of the rope. So $4F_T = W$, and you pull with $W/4$. With $n$ parts of the rope on the moving block, the pull is $W/n$. A mechanic can lift a car engine of 80 kg, with a weight of 785 N, with a pull of only 196 N.

The [block and tackle]{.idx} does not give something for nothing. To lift the load by 1 m, each of the four parts must get 1 m shorter, so you pull 4 m of rope through your hands. A quarter of the force over four times the distance: Chapter 6 shows that the work is the same.

## A rope around a post

This is how the sailor of the opening holds the boat. His pull on the free end is small, and friction between the rope and the post holds the rest. The effect grows fast with the number of turns.

Take a rope wrapped around a fixed round post, as in @fig:rope-element. The load pulls one end with the tension $F_{T,1}$, and you hold the other end with the smaller tension $F_{T,2}$. Let $\theta$ be the angle of contact, in radians: one full turn is $2\pi$. Look at a short piece of the rope in contact with the post, over the small angle $\mathrm{d}\theta$.

::: figure fig:rope-element {fig=m1-04-rope-element width=0.9}
(a) A rope around a post, with the angle of contact $\theta$, the pull of the load $F_{T,1}$ and the holding pull $F_{T,2}$. (b) The free-body diagram of a short piece of the rope over the angle $\mathrm{d}\theta$. It shows the tensions $F_T$ and $F_T + \mathrm{d}F_T$ at its two ends, the outward normal force $\mathrm{d}F_N$ of the post and the friction $\mathrm{d}F_f$ along the post.
:::

::: derivation der:capstan (The capstan equation)
The piece of rope over $\mathrm{d}\theta$ has the tension $F_T$ at one end and $F_T + \mathrm{d}F_T$ at the other. The two tensions point along the rope, and they are turned by $\mathrm{d}\theta$ from each other. Their parts toward the post add to $F_T\,\mathrm{d}\theta$, to first order, and the normal force of the post balances them: $\mathrm{d}F_N = F_T\,\mathrm{d}\theta$. Along the post, the difference of the tensions $\mathrm{d}F_T$ is balanced by static friction. At the point of slip the friction is at its largest value, $\mu_s\,\mathrm{d}F_N$, so
$$ \mathrm{d}F_T = \mu_s F_T\,\mathrm{d}\theta, \qquad \frac{\mathrm{d}F_T}{F_T} = \mu_s\,\mathrm{d}\theta. $$
Integrate from the holding end, where the tension is $F_{T,2}$ and the angle is 0, to the load end, at the angle $\theta$: $\ln(F_{T,1}/F_{T,2}) = \mu_s\theta$. So
$$ F_{T,1} = F_{T,2}\,e^{\mu_s\theta}. $$ {#eq:capstan}
Both sides have the unit of force, and $\mu_s\theta$ has no unit, as the argument of an exponential must.
:::

@eq:capstan is the **capstan equation**. A capstan is the drum on a ship that the crew turned to pull in a rope or an anchor chain. The equation gives the largest load that a holding pull $F_{T,2}$ can hold. Three things about it may surprise you. The radius of the post does not appear. The load grows exponentially with the angle, so each extra turn multiplies the load by the same factor, $e^{2\pi\mu_s}$. And the factor is large: with $\mu_s = 0.30$ one turn gives a factor of 6.6, and three turns give 286. @fig:capstan-curve shows the factor against the number of turns.

::: figure fig:capstan-curve {fig=m1-04-capstan-curve width=0.85}
The largest ratio $F_{T,1}/F_{T,2}$ of the load to the holding pull, against the number of turns of rope around a post, for $\mu_s = 0.20$, 0.30 and 0.50. The vertical axis is logarithmic, so each curve is a straight line: each turn multiplies the ratio by $e^{2\pi\mu_s}$.
:::

::: example ex:boat-post (Turns of rope on a post)
A boat pulls on its mooring rope with 4.0 kN in a strong wind. The rope goes around a wooden post on the quay, with $\mu_s = 0.30$ between the rope and the post. You can hold the free end with 50 N. How many turns of rope do you need?

@fig:ex-boat-post shows the post from above. The ratio of the two tensions is $\qty{4000}{N} / \qty{50}{N} = 80$. @eq:capstan gives
<!-- phb:allow N001 a turn is 2 pi rad, and phb has no unit for a turn -->
$$ \theta = \frac{\ln 80}{\mu_s} = \frac{4.382}{0.30} = \qty{14.6}{rad} = 2.32\ \text{turns}. $$
So you need at least 2.3 turns. Two and a half turns hold the boat, and three turns are safer. With three turns, 50 N holds up to $\qty{50}{N} \times e^{0.30 \times 6\pi} = \qty{14}{kN}$.

A check: for $\mu_s = 0$ the formula gives $F_{T,1} = F_{T,2}$, which is the ideal pulley. With no friction, the post only changes the direction of the rope.
:::

::: figure fig:ex-boat-post {fig=m1-04-ex-boat-post width=0.7}
@ex:boat-post. The post seen from above, with the rope wrapped around it. The boat pulls one end with 4.0 kN, and a hand holds the other end with 50 N. The rope wraps the post through the angle $\theta$.
:::

The same equation works the other way. When you lower a heavy load with a rope over a fixed bar, the load pulls with $F_{T,1}$, and you need only $F_{T,1}e^{-\mu_k\theta}$ to let it down slowly, with kinetic friction now. Climbers use this to lower each other with a small pull, and a belay device is a small post with a large angle of contact.

::: check chk:tension
1. An ideal rope pulls a box of 10 kg across a floor with no friction, with an acceleration of $\qty{2.0}{m/s^2}$. Find the tension. Is it the same at both ends of the rope?
2. A block and tackle has three parts of the rope on the moving block. What pull lifts a load of 600 N at a constant speed?
3. With $\mu_s = 0.20$, how many full turns of rope around a post are needed to hold a load 10 times the holding pull?
:::
