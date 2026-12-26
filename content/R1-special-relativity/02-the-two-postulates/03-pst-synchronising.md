---
title: Setting clocks
---

The lattice of @fig:pst-lattice has a clock at every corner, and each clock records the events beside it. The records make sense only if the clocks agree. A clock in your room and a clock \qty{3.0}{km} away may tick at the same rate and still show different times. How do you set the far clock so that the two show the same time? This section gives Einstein's answer, and finds that the answer has a choice hidden in it.

## Two ways that do not work

The first idea is to set both clocks side by side and then carry one of them to its place. That works in Newton's world, where time is the same for all. But nobody knows yet whether a clock keeps its rate while it moves. Chapter 3 finds that it does not. So carrying clocks would put an unknown error into the thing that is to be measured.

The second idea is to send a time signal. At 12:00:00 by your clock you send a flash. The far clock receives it, and is set to 12:00:00 plus the time that light takes on the way. For \qty{3.0}{km} that is \qty{10.0}{\micro s}. But how do you know the time that light takes from your clock to the far clock? To measure a speed in one direction you need a clock at each end, set to one time. That is the job that the signal was to do. The argument goes in a circle.

## Einstein's rule

Einstein broke the circle with a signal there and back [@einstein1905d]. Clock A sends a flash toward clock B at the time $t_1$ on its own face. A mirror beside B reflects the flash back at once, and the clock B records the time $t_2$ of the reflection. The flash returns to A at the time $t_4$ on the face of A. Light takes the same time out and back, by the second postulate in the frame of the clocks. So the reflection happened at the moment halfway between $t_1$ and $t_4$. The clocks agree when B shows that moment:

$$
t_2 = \frac{t_1 + t_4}{2} .
$$ {#eq:pst-einstein-rule}

If B shows a different time, its offset from A is

$$
\delta = t_2 - \frac{t_1 + t_4}{2} .
$$ {#eq:pst-offset}

Clock A only needs to know the three readings. It never needs the distance to B, or the speed of light in one direction. @fig:pst-sync follows the rule step by step.

::: figure fig:pst-sync {fig=r1-02-sync width=1 interactive=pst-sync}
Einstein's rule step by step, for two clocks \qty{3.0}{km} apart. Clock B starts \qty{4.0}{\micro s} ahead of A, and light takes \qty{10.0}{\micro s} each way. (a) A sends a flash at $t_1 = 0$. (b) The flash reaches B, and B reads $t_2 = \qty{14.0}{\micro s}$. (c) The flash returns to A at $t_4 = \qty{20.0}{\micro s}$. (d) The midpoint of $t_1$ and $t_4$ is \qty{10.0}{\micro s}, so B is ahead by $\delta = \qty{4.0}{\micro s}$, and B is set back by that much. In the moving figure, set the distance and the offset of B.
:::

Follow the four panels of @fig:pst-sync. In panel (a), A sends the flash at $t_1 = 0$. At that moment B already shows \qty{4.0}{\micro s}, but nobody knows that yet. In panel (b) the flash reaches B after \qty{10.0}{\micro s}, and B reads its own face: $t_2 = 4.0 + 10.0 = \qty{14.0}{\micro s}$. In panel (c) the flash is back at A after another \qty{10.0}{\micro s}: $t_4 = \qty{20.0}{\micro s}$. In panel (d), A computes the midpoint, $(0 + 20.0)/2 = \qty{10.0}{\micro s}$, and @eq:pst-offset gives $\delta = 14.0 - 10.0 = \qty{4.0}{\micro s}$. The clock B is set back by \qty{4.0}{\micro s}, and the two clocks now agree.

::: definition def:pst-sync (Clock synchronisation by Einstein's rule)
**Clock synchronisation** by Einstein's rule: take two clocks A and B at rest in one inertial frame. A signal of light leaves A at $t_1$, is reflected at B at $t_2$ and comes back to A at $t_4$. The clocks show one time when $t_2 = (t_1 + t_4)/2$, as in @eq:pst-einstein-rule.
:::

The rule has the properties that a sensible agreement of clocks should have. If B agrees with A by the rule, then A agrees with B, with the signal sent the other way. If B and C both agree with A, then B agrees with C. Einstein listed both properties [@einstein1905d]. With the rule, every clock of the lattice can be set from one clock at the origin. Then the frame has one time, the time of the frame.

## Clocks on the internet and in the sky

Computers set their clocks by the same rule. The Network Time Protocol sends a packet from a computer to a time server and back [@mills1991]. The server does not answer at once, so it records two times: $t_2$ when the packet arrives and $t_3$ when it sends the reply. The offset and the delay of one way are then

$$
\delta = \frac{(t_2 - t_1) - (t_4 - t_3)}{2} , \qquad t_\mathrm{d} = \frac{(t_4 - t_1) - (t_3 - t_2)}{2} .
$$ {#eq:pst-ntp}

With $t_3 = t_2$ the offset is @eq:pst-offset again.

::: example ex:pst-ntp (The offset of a clock from four readings)
*Problem.* A computer sends a packet at $t_1 = \qty{100.0}{\micro s}$ by its clock. A server receives it at $t_2 = \qty{250.3}{\micro s}$ and answers at $t_3 = \qty{255.3}{\micro s}$, both by the clock of the server. The answer arrives at $t_4 = \qty{107.4}{\micro s}$ by the clock of the computer. Find the delay of each way and the offset of the server.

*Solution.* The packet was away for $107.4 - 100.0 = \qty{7.4}{\micro s}$, and the server held it for $255.3 - 250.3 = \qty{5.0}{\micro s}$. So the two trips took \qty{2.4}{\micro s}, and by the rule each took $t_\mathrm{d} = \qty{1.2}{\micro s}$. The offset is

$$
\delta = \frac{(250.3 - 100.0) - (107.4 - 255.3)}{2} = \frac{150.3 + 147.9}{2} = \qty{149.1}{\micro s} .
$$

The server is \qty{149.1}{\micro s} ahead of the computer.

*Check.* With the offset taken out, the server received the packet at $250.3 - 149.1 = \qty{101.2}{\micro s}$ by the time of the computer. That is \qty{1.2}{\micro s} after it left, and the reply left at \qty{106.2}{\micro s} and arrived \qty{1.2}{\micro s} later, at \qty{107.4}{\micro s}.
:::

On the internet the rule has a weak point. The packet may take a longer road one way than the other, and then the two trips are not equal. A difference of \qty{1}{ms} between the two ways puts an error of \qty{0.5}{ms} into the offset. The rule cannot see it, since it only knows the sum of the two trips.

The satellites of the Global Positioning System carry atomic clocks, which the control stations on the ground keep to one time, GPS time [@ashby2003]. Each satellite sends its time and its place. A receiver compares the times of four satellites with its own clock. From the four delays it finds its three coordinates and the error of its own clock. That uses signals in one direction, at the speed $c$. It works because the clocks of the satellites were set to one time first, by rules of Einstein's kind. Time laboratories compare their clocks across the oceans in the same way, with signals sent both ways through a satellite.

## The speed of light in one direction

Einstein's rule takes for granted that light needs the same time out and back. Can any experiment check that? Suppose that light took \qty{12.0}{\micro s} from A to B and \qty{8.0}{\micro s} back, for the clocks of @fig:pst-sync. The round trip would still take \qty{20.0}{\micro s}. Clock A would see exactly the same readings $t_1$ and $t_4$. To find the time out by itself, one would need a clock at B already set to agree with A. Setting that clock is the job of the rule.

This is not a gap in some experiment. Every measurement of the speed of light times a round trip on one clock, or uses two clocks set to one time by some rule [@anderson1998]. A rule that splits the round trip unequally gives a different time out. It also gives different times to all the clocks of the frame, and the laws written in those times look more complicated. No experiment can tell the two rules apart. Einstein's rule is the choice that makes light move at $c$ in every direction, as the second postulate says. Einstein called it a definition, not a fact [@einstein1905d].

What the experiments do test is the round trip. Light that runs out and back along any path, in any direction, in any season, takes the same time for the same length. That was the result of Chapter 1, and it does not depend on any rule for setting clocks.

::: check chk:pst-sync
1. Clock A sends a flash at $t_1 = \qty{2.0}{\micro s}$, B reflects it at $t_2 = \qty{5.0}{\micro s}$ by its own face, and the flash returns to A at $t_4 = \qty{8.0}{\micro s}$. Is B ahead of A, behind it, or in step? How far apart are the clocks?
2. For the same two clocks, A sends another flash at $t_1 = \qty{50.0}{\micro s}$. What will B read when the flash reaches it, and when will it return to A?
3. In @ex:pst-ntp, suppose that the trip to the server took \qty{2.0}{\micro s} and the trip back \qty{0.4}{\micro s}, with the same readings. What is the true offset of the server, and what error does the rule make?
4. The experiment of Chapter 1 timed a round trip of light along each arm. Why can it not tell whether light moves faster one way than the other?
:::
