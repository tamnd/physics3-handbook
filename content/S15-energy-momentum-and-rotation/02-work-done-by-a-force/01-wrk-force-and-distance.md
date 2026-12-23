---
title: Force times distance
---

Why would physics take an everyday word and narrow it? The reason is that the narrow meaning can be measured. Effort depends on the person, but a force and a distance can be read on a scale and a tape. This section defines the work of a force that acts along the motion, and gives its unit, the joule.

## Work along the motion

Push a box across a floor with a steady force $F$, in the direction in which the box moves, @fig:wrk-along. The box moves a distance $d$ while you push. The **work** done by your push on the box is the force times the distance:
$$ W = F d . $$ {#eq:wrk-along}

The rule holds for a force that stays the same all the way and points along the displacement. Here $d$ is the size of the displacement of the point where the force acts. Push twice as hard over the same distance, and the work doubles. Push with the same force twice as far, and the work doubles too.

::: figure fig:wrk-along {fig=s15-02-along width=0.9}
A hand pushes a box along a level floor with a steady force $F$. The box moves the distance $d$ from its first place, drawn dashed, to its last place. The force and the displacement point the same way.
:::

The unit of work is the newton metre, and it has its own name. One **joule**, \qty{1}{J}, is the work of a force of \qty{1}{N} that acts along a displacement of \qty{1}{m}:
$$ \qty{1}{J} = \qty{1}{N} \times \qty{1}{m} = \qty{1}{N\,m} . $$ {#eq:wrk-joule}

The unit is named after James Prescott Joule, a brewer near Manchester who measured heat in the 1840s. A joule is a small amount: an apple of about \qty{100}{g} has a weight of about \qty{1}{N}. So you do about \qty{1}{J} of work on it when you lift it slowly by \qty{1}{m}.

::: example ex:wrk-lift (Lifting a bag)
You lift a bag of \qty{12}{kg} at a steady speed from the floor onto a table \qty{0.80}{m} high, @fig:wrk-ex-lift. Find the work of your hands on the bag.

Inputs: $m = \qty{12}{kg}$; $d = \qty{0.80}{m}$, straight up; $g = \const{g}$.

Estimate: the weight is about \qty{120}{N}, so the work is about $\qty{120}{N} \times \qty{0.8}{m} \approx \qty{100}{J}$.

*The force.* The bag moves at a steady speed, so the net force on it is zero (@sec:inr-equilibrium). Your hands push up with a force equal to the weight:
$$ F = m g = \qty{117.72}{N} . $$

*The work.* The push and the displacement both point up, so @eq:wrk-along applies:
$$ W = F d = \qty{117.72}{N} \times \qty{0.80}{m} = \qty{94.176}{J} \approx \qty{94.2}{J} . $$

Units: a newton times a metre is a joule.

Check: the result is close to the estimate of \qty{100}{J}. A bag twice as heavy, or a table twice as high, would double the work.
:::

::: figure fig:wrk-ex-lift {fig=s15-02-ex-lift width=0.6}
The bag of @ex:wrk-lift lifted from the floor onto a table at a steady speed. The solid arrow is the push of the hands, equal to the weight, and the open arrow is the displacement of \qty{0.80}{m}.
:::

## No displacement, no work

Push hard on the wall of a room for a minute, @fig:wrk-wall. How much work does your push do on the wall? The wall does not move, so the point where your hands push does not move either. The displacement is zero, and by @eq:wrk-along the work of your push on the wall is zero. This holds however hard you push and however long you push.

::: figure fig:wrk-wall {fig=s15-02-wall width=0.6}
A person pushes on a wall that does not move. The solid arrow is the push of the hands. No displacement arrow is drawn, because the wall stays where it is.
:::

The same holds for a bag that you hold still. Your hands push up on the bag with a force equal to its weight, but the bag does not move. So your push does no work on the bag. A shelf does the same job as well as you do. It holds the bag up with the same force, and no one would say that the shelf works.

## A force across the motion

Now go back to the porter of @fig:wrk-predict on the flat platform. Does the push of his hand do work on the bag? The bag moves \qty{40}{m}, so its displacement is not zero. But the hand pushes straight up, and the bag moves straight along. The bag does not move up at all, so the push has nothing to act along. A force at right angles to the displacement does no work. So the push of the porter does no work on the bag on the flat, and the answer to the prediction is "no".

@fig:wrk-three-cases sets the three cases side by side: a bag held still has a force and no displacement. A bag carried along a level floor has a force and a displacement, but at right angles. Only a bag that is lifted has a displacement along the push. Only the third push does work on the bag.

::: figure fig:wrk-three-cases {fig=s15-02-three-cases width=1}
Three ways to deal with a bag. (a) Held still: a push and no displacement. (b) Carried along a level floor at a steady speed: the push is up and the displacement is along the floor. (c) Lifted at a steady speed: the push and the displacement both point up. Look at the angle between the two arrows in each part.
:::

## Work in everyday words and in physics

The porter still feels tired after the flat platform, so where did his effort go? Inside a muscle that holds a load, tiny fibres keep pulling and letting go, many times a second. Each pull uses some of the energy that the body gets from food, and that energy ends up warming the body. The tiredness is real, but the bag gains nothing from it. In physics, "work" always means the work of one force on one body, and it needs a displacement along the force.

So the word needs care: say whose force does the work, and on which body. "The hands do \qty{94.2}{J} of work on the bag" is a sentence of physics. "Lifting is hard work" is a sentence of everyday speech, and it may be true as well.

::: check chk:wrk-force-and-distance
1. A trolley is pushed \qty{15}{m} along a level floor with a steady force of \qty{40}{N} along the floor. Find the work of the push.
2. Write the joule in newtons and metres.
3. A weightlifter holds a bar of \qty{100}{kg} still above her head for \qty{3}{s}. How much work does she do on the bar in those \qty{3}{s}?
4. A waiter carries a tray at a steady height across a room. Does the upward push of his hand do work on the tray? Give the reason.
5. A crane lifts a load of \qty{500}{kg} by \qty{8.0}{m} at a steady speed. Find the work of the cable on the load.
:::
