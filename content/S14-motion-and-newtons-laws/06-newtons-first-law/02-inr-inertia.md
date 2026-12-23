---
title: Inertia and the first law
---

Push a box along a floor and then let go, and the box stops after a short distance. Why does it stop? Aristotle taught that a body moves only while something pushes or pulls it, and the box seems to agree. Galileo saw that the box stops for another reason, and this section follows his argument to Newton's first law.

## Galileo's two ramps

Galileo described his argument in the Third Day of his *Two New Sciences* of 1638. A ball rolls down one ramp and then up a second ramp. It rises to the height from which it started, whatever the slope of the second ramp [@galilei1914, p. 217]. He took this as a postulate and supported it with a pendulum. When the string catches on a nail, the bob still rises to its first height [@galilei1914, pp. 170-172].

Make the second ramp less steep, @fig:inr-galileo-ramps, and the ball must roll farther along it to reach the same height. Make the second ramp flatter and flatter, and the ball rolls farther and farther. Make it flat: then the ball never reaches its first height, and nothing makes it slow down. It rolls on at a steady speed for as long as the flat ramp lasts.

::: figure fig:inr-galileo-ramps {fig=s14-06-galileo-ramps width=1 interactive=inr-galileo-ramps}
Galileo's two ramps. A ball starts from rest on the left ramp and rolls up a second ramp to the height of the start, the dashed line. The flatter the second ramp, the farther the ball rolls. On a flat second ramp it never reaches that height. In the moving figure you flatten the second ramp yourself.
:::

Galileo wrote that "any velocity once imparted to a moving body will be rigidly maintained as long as the external causes of acceleration or retardation are removed" [@galilei1914, p. 215]. He added that this condition "is found only on horizontal planes". On a slope down the pull of the Earth speeds the ball up, and on a slope up it slows the ball down. On a level plane neither happens, so a motion along it is perpetual. Galileo used the same idea in the Fourth Day, for a ball that rolls off the end of a level table [@galilei1914, pp. 244-245].

A real ball stops a little below its first height, and a real ball on a level floor slows down and stops. Galileo blamed the friction and the air, not the lack of a push. A thought experiment shows why this matters.

## Less and less friction

A hockey stick gives a puck a velocity of \qty{2.0}{m/s}, and then the stick lets go. The puck slides on sand, on carpet or on ice, and friction slows it down at a different rate on each surface.

::: example ex:inr-puck (How far does the puck slide?)
On ice the puck slows down by \qty{0.50}{m/s} in each second (made up). How far does it slide before it stops?

Choose the positive direction along the motion. The puck starts with $v_0 = \qty{2.0}{m/s}$, ends with $v = \qty{0}{m/s}$, and has a constant acceleration $a = \qty{-0.50}{m/s^2}$. @eq:acc-v2, $v^2 = v_0^2 + 2a\,\Delta x$, gives
$$ \Delta x = \frac{v^2 - v_0^2}{2a} = \qty{4.0}{m}. $$
The puck slides \qty{4.0}{m} on the ice.

Check: the speed falls from \qty{2.0}{m/s} to zero in \qty{4.0}{s}, at an average speed of \qty{1.0}{m/s}. That is \qty{4.0}{m} again.
:::

On carpet the puck slows down by \qty{3.0}{m/s} in each second, and the same sum gives \qty{0.67}{m}. On sand it slows down by \qty{6.0}{m/s} in each second and slides only \qty{0.33}{m}, @fig:inr-puck-surfaces. The smoother the surface, the farther the puck slides: each time the friction is smaller, the puck keeps its velocity for longer. What if there were no friction and no air at all? Nothing would slow the puck down, and it would keep its velocity. In the lab of @sec:inr-coasting-lab you measure the same trend with a cart.

::: figure fig:inr-puck-surfaces {fig=s14-06-puck-surfaces width=1}
A puck that starts with the same velocity on sand, on carpet and on ice. The mark shows where it stops, and the smoother the surface, the farther the puck slides.
:::

## Inertia

Galileo's ramps and the puck show the same thing: a body keeps its velocity unless something acts on it. Nothing is needed to keep a body moving, but a force is needed to change how it moves. The property of a body to keep its velocity is its **inertia**. A body at rest stays at rest, and a body in motion keeps moving, until a force changes this.

Some bodies have more inertia than others: a shopping trolley full of bottles is harder to start than an empty one, and harder to stop. Chapter 7 shows that the mass of a body is the measure of its inertia.

You can see inertia with a coin, a playing card and a glass, @fig:inr-coin-card. Put the card on the glass and the coin on the card, above the opening. Flick the card hard and fast along the table: it flies off, and the coin drops into the glass. The friction of the card pulls on the coin, but only for a short time, so the velocity of the coin hardly changes. The coin stays above the glass, and then nothing holds it up. Pull the card slowly, and the friction has time to drag the coin along with the card.

::: figure fig:inr-coin-card {fig=s14-06-coin-card width=1}
Inertia with a coin. (a) A coin rests on a card on a glass, and a finger is about to flick the card. (b) The card flies off. The coin keeps its velocity of zero along the table and falls into the glass.
:::

## The first law

Newton put Galileo's idea first among his three laws of motion, in his *Principia* of 1687. Here is the law in a modern translation [@newton1999, p. 416]. "Every body perseveres in its state of being at rest or of moving uniformly straight forward, except insofar as it is compelled to change its state by forces impressed." In the words of this book:

::: law law:inr-first-law (Newton's first law) {evidence=lab:inr-coasting-cart lean="none: an empirical law; the evidence is Galileo's ramps, the coasting cart of the lab and every body that coasts with little friction"}
In an inertial frame, a body on which the net force is zero keeps its velocity. If it is at rest, it stays at rest. If it moves, it moves in a straight line at a steady speed.
:::

This statement is **Newton's first law**, also called the law of inertia. Read its two conditions with care.

- The net force is zero, which is not the same as no forces. A puck on ice has the pull of the Earth and the push of the ice on it, but these balance, as in @sec:inr-force. @sec:inr-equilibrium looks at bodies like this.
- The frame is an inertial frame. The law holds for velocities measured in some frames but not in others. @sec:inr-frames says which frames these are.

The law also works backward: if the velocity of a body changes, the net force on it is not zero. The change can be in the speed or in the direction. A car that goes round a bend at a steady speed changes the direction of its velocity, as in @sec:tdm-vectors. So the net force on the car is not zero, even though its speed stays the same.

The first law says when a velocity changes, but not by how much. The second law, in Chapter 7, gives that rule.

::: check chk:inr-inertia
1. A puck slides on ice and slows down by \qty{0.50}{m/s} in each second. It starts at \qty{1.0}{m/s}. How far does it slide?
2. In Galileo's two ramps, why does a ball on a flat second ramp never stop, if there is no friction?
3. A car drives at a steady \qty{15}{m/s} round a bend. Is the net force on it zero? Give your reason.
4. Why must you flick the card fast in the trick of @fig:inr-coin-card?
5. A ball hangs at rest from a string. Name the forces on it. What is the net force on it?
:::
