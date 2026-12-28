---
title: Light cones and the order of events
---

The ship of @fig:std-opening found the explosion of the star before its departure, and the Earth found it after. @sec:std-interval sorted pairs of events into three kinds by the sign of the interval. This section shows that the kind decides whether the order of a pair can change. It then tests the rule on a puzzle, a pole that is longer than a barn and still fits in it.

## The light cone

Let a lamp flash at the event $O$, at the origin. Its light spreads as a sphere of radius $ct$. On a diagram with $x$ and $y$ across and $ct$ up, the circles of light at each time stack into a cone with its tip at $O$. Before the flash, the light that converges on $O$ from all sides forms a second cone below it.

::: definition def:std-light-cone (Light cone)
The **light cone** of an event $O$ is the set of events that a ray of light through $O$ reaches or comes from. It has two parts, the cone of the light that leaves $O$ and the cone of the light that arrives at $O$.
:::

The light cone splits all events into three parts (@fig:std-cone). The events inside the upper cone form timelike pairs with $O$ and come after it in $S$. They are the *future* of $O$. The events inside the lower cone are its *past*. The events outside both cones form spacelike pairs with $O$. They are the *elsewhere* of $O$. By the second postulate the cone is the same for every observer. Its inside and its outside are the same too, since each is fixed by the sign of the interval, which @der:std-interval showed is the same in all frames. That the future and the past keep their places is shown below. On a diagram with one line of space, the cone becomes the V of the two rays of light through $O$ and its mirror image below.

::: figure fig:std-cone {fig=r1-05-cone width=1 interactive=std-cone}
The light cone of the event $O$. (a) With two directions of space across and $ct$ up, the light of a flash at $O$ fills the upper cone, and the light that arrives at $O$ fills the lower one. The future of $O$ lies inside the upper cone, its past inside the lower one, and its elsewhere outside both. (b) The same with one direction of space, in metres. The event $A$ at $x = \qty{1}{m}$, $ct = \qty{2}{m}$ is in the future of $O$, and the event $B$ at $x = \qty{2}{m}$, $ct = \qty{1}{m}$ is in its elsewhere.
:::

## The order of two events

In @ex:std-star the explosion $E$ came after the departure $O$ in some frames and before it in others. The pair has $s^2 = -16$; it is spacelike. The order of a pair of events in a frame $S'$ is the sign of $\Delta t'$, and @eq:lrt-differences gives that sign.

::: derivation der:std-order (Which pairs keep their order)
Let the second event come after the first in $S$, so $\Delta t > 0$. Let $S'$ move at $\beta c$ along $x$, with $|\beta| < 1$. By @eq:lrt-differences,

$$
c\,\Delta t' = \gamma\,(c\,\Delta t - \beta\,\Delta x) .
$$

*A timelike or lightlike pair.* Here $|\Delta x| \leq c\,\Delta t$. Then $|\beta\,\Delta x| < c\,\Delta t$, since $|\beta| < 1$. So the bracket is positive, and $\Delta t' > 0$ in every frame. The order is the same for all.

*A spacelike pair.* Here $|\Delta x| > c\,\Delta t$. The bracket is zero at $\beta = c\,\Delta t/\Delta x$, a speed below $c$, and it changes sign there. In the frames faster than that, along the direction of $\Delta x$, the second event comes first.
:::

@fig:std-order shows both cases on the diagram of the Earth. The explosion $E$ lies in the elsewhere of $O$. The $x'$ axis of a frame turns up as the frame moves faster toward the star, and at $0.6c$ it passes through $E$. Above that speed $E$ comes before $O$. A second event $L$, at $x = 3$ light years and $ct = 5$ years, lies in the future of $O$, with $s^2 = 25 - 9 = +16$. The $x'$ axis would have to pass above $L$ to put it before $O$. It cannot, since it never rises as steeply as the ray of light.

::: figure fig:std-order {fig=r1-05-order width=0.8 interactive=std-order}
The order of two pairs of events, on the diagram of the Earth in years and light years. The explosion $E$ at $x = 5$, $ct = 3$ is in the elsewhere of the departure $O$. The event $L$ at $x = 3$, $ct = 5$ is in its future. The lines through $O$ are the $x'$ axes of frames that move toward the star at $0.3c$, $0.6c$ and $0.8c$. $E$ lies above the first, on the second and below the third, so its order with $O$ changes. $L$ lies above all three, and above the $x'$ axis of every frame.
:::

An effect comes after its cause, in every frame. A signal or a body that carries the cause moves at most at $c$, so it reaches only events in the future of the cause, or on its light cone. Such pairs are timelike or lightlike, and by @der:std-order their order is the same in every frame. This rule is **causality** in relativity: an event can affect only the events in or on its future light cone. Its elsewhere is beyond its reach, and the order of a spacelike pair carries no message. So the ship of @fig:std-opening may find the explosion first, and nothing goes wrong. Nothing that happened at the departure could have reached the star by the time of the explosion, as the ray of light in @fig:std-star showed.

## A signal faster than light

Suppose a signal could go at a speed $u$ above $c$. It would join two events of a spacelike pair, with $\Delta x = u\,\Delta t$. In a frame at $\beta c$, @eq:lrt-differences gives $\Delta t' = \gamma\,\Delta t\,(1 - \beta u/c)$. In every frame with $\beta > c/u$ the signal arrives before it is sent. That by itself is odd, but not yet a paradox. Two such signals are.

Take the extreme case of a signal that arrives at the moment it is sent, in the frame of the sender (@fig:std-ftl). A ship leaves the Earth at $0.6c$. At 5 years by the clocks of the Earth, the Earth sends such a signal along its line of one time. It reaches the ship at $x = 3$ light years, $ct = 5$ years, when the clock of the ship reads $5/1.25 = 4$ years. The ship answers at once, with a signal that arrives at the moment it is sent in the frame of the ship. The answer runs along the line of one time of the ship, $ct - 0.6x = 5 - 1.8 = 3.2$ years. It reaches the Earth at $ct = 3.2$ years, 1.8 years before the Earth sent the first signal. The Earth could then decide not to send it. Since both frames are equally good, the rule that lets the Earth send such a signal lets the ship send one too. So a signal faster than light, in any frame, would let an event change its own past. Relativity forbids it for this reason.

::: figure fig:std-ftl {fig=r1-05-ftl width=0.8}
Two signals faster than light on the diagram of the Earth, in years and light years. The Earth sends a signal at 5 years that arrives at once in its frame, along the horizontal line, and reaches the ship at $x = 3$, $ct = 5$. The ship, moving at $0.6c$, answers with a signal that arrives at once in its own frame, along its line of one time. The answer reaches the Earth at 3.2 years, before the first signal was sent.
:::

## The barn and the pole

A runner carries a pole of \qty{10}{m} toward a barn of \qty{6}{m}, so fast that the pole is contracted to the length of the barn. The barn has a door at each end. For the farmer the whole pole is inside at one moment, and both doors can be shut on it. For the runner the barn is contracted to less than \qty{6}{m}, and a pole of \qty{10}{m} cannot fit inside. Both claims follow from length contraction, and the relativity of simultaneity reconciles them.

::: example ex:std-barn (The pole in the barn)
*Problem.* A pole has a length of \qty{10}{m} in its own frame. A barn at rest in $S$ runs from its front door at $x = 0$ to its back door at $x = \qty{6}{m}$. The pole moves along $+x$ and enters through the front door. (a) At what speed is the pole \qty{6}{m} long in $S$? (b) At that speed, the farmer shuts both doors at $ct = 0$, when the rear end of the pole passes the front door, and opens them again at once. Find the times of the two shuttings in the frame $S'$ of the pole. (c) Describe the passage of the pole in $S'$.

*Solution.* (a) The pole is $\qty{10}{m}/\gamma$ long in $S$, so $\gamma = 10/6 = 5/3$ and $\beta = 0.8$.

(b) The front door shuts at the event $F$, $x = 0$ and $ct = 0$. The back door shuts at the event $B$, $x = \qty{6}{m}$ and $ct = 0$. Take $F$ as the origin of both frames. Then $F$ has $ct' = 0$ in $S'$. For $B$, @eq:lrt-boost gives

$$
ct'_B = \tfrac{5}{3}\,(0 - 0.8 \times 6) = \qty{-8}{m} , \qquad x'_B = \tfrac{5}{3}\,(6 - 0.8 \times 0) = \qty{10}{m} .
$$

In $S'$ the back door shuts first, by \qty{8}{m} of light time, or \qty{26.7}{ns}.

(c) In $S'$ the pole rests from $x' = 0$ to $x' = \qty{10}{m}$, and the barn of \qty{3.6}{m} moves toward $-x'$ at $0.8c$. At $ct' = \qty{-8}{m}$ the back door reaches the front end of the pole at $x' = \qty{10}{m}$, shuts and opens again. The front end passes out through it. The barn moves on by $0.8 \times 8 = \qty{6.4}{m}$, and at $ct' = 0$ its front door reaches the rear end of the pole at $x' = 0$ and shuts behind it. At no moment of $S'$ is the whole pole inside.

*Check.* The two shuttings form a spacelike pair, with $s^2 = 0 - 6^2 = \qty{-36}{m^2}$ in $S$ and $8^2 - 10^2 = \qty{-36}{m^2}$ in $S'$. So their order may differ from frame to frame, and here it does.
:::

The two accounts agree on every event: where each door shuts, where each end of the pole is at that moment, and that nothing hits anything. They disagree only on which shutting comes first, a question about a spacelike pair (@fig:std-barn).

::: figure fig:std-barn {fig=r1-05-barn width=1 interactive=std-barn}
The pole and the barn of @ex:std-barn, in metres. (a) In the frame of the barn, the doors are upright lines at $x = 0$ and $x = \qty{6}{m}$. The pole moves at $0.8c$ and fills the shaded strip, \qty{6}{m} wide. The doors shut at $F$ and $B$, both at $ct = 0$, with the pole inside. (b) In the frame of the pole, the pole rests from $x' = 0$ to $x' = \qty{10}{m}$, and the barn moves to the left. The back door shuts at $B$, at $ct' = \qty{-8}{m}$, as the front end of the pole passes it, and the front door shuts at $F$, at $ct' = 0$, behind the rear end.
:::

Suppose the back door stays shut. In $S$ the front end of the pole hits it at $B$. The rest of the pole cannot learn of the blow before a signal from $B$ reaches it, and no signal is faster than light. So the rear end keeps moving after the front end has stopped, and the pole is squeezed. In relativity no body is rigid, since a rigid body would carry the news of a push from one end to the other at once.

::: check chk:std-causality
1. An event $P$ has $x = \qty{3}{m}$ and $ct = \qty{-5}{m}$ on the diagram of $S$. Is $P$ in the future, the past or the elsewhere of $O$? Can its order with $O$ change?
2. Two events have $\Delta x = \qty{8}{m}$ and $c\,\Delta t = \qty{2}{m}$ in $S$. Above what speed along $+x$ does a frame find them in the reverse order?
3. A pole of \qty{10}{m} passes the barn of @ex:std-barn at $0.6c$. How long is it in $S$? Does it fit?
4. A signal goes at $3c$ in $S$. Above what speed of a frame does it arrive before it is sent?
:::
