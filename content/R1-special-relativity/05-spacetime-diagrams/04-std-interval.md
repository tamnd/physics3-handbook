---
title: The interval
---

Two frames give the same pair of events different times and different distances. @sec:std-reading found that they can even disagree about which of two events comes first. One number about a pair of events is the same for all of them. Chapter 4 found it for an event and the origin, $c^2t^2 - x^2$ (@eq:lrt-invariant). This section gives it to any pair of events, and uses its sign to sort pairs into three kinds.

## The interval between two events

Take two events, with the differences $\Delta t$, $\Delta x$, $\Delta y$ and $\Delta z$ of their coordinates in a frame $S$.

::: definition def:std-interval (Interval)
The **spacetime interval** between two events, or the interval for short, is

$$
s^2 = c^2\,\Delta t^2 - \Delta x^2 - \Delta y^2 - \Delta z^2 .
$$ {#eq:std-interval}
:::

For the ship and the star of @ex:std-star, with $\Delta y = \Delta z = 0$, the interval between the departure and the explosion is $3^2 - 5^2 = -16$ square light years. The name $s^2$ is only a name. The interval can be negative, and then no real $s$ squares to it. Some books define the interval with the opposite signs, $\Delta x^2 + \Delta y^2 + \Delta z^2 - c^2\Delta t^2$. The physics is the same, but check the signs when you compare two books.

::: derivation der:std-interval (The interval is the same in all frames)
Let $S'$ move at $\beta c$ along $x$. Multiply the time line of @eq:lrt-differences by $c$:

$$
c\,\Delta t' = \gamma\,(c\,\Delta t - \beta\,\Delta x) , \qquad \Delta x' = \gamma\,(\Delta x - \beta\,c\,\Delta t) .
$$

These are the lines of @eq:lrt-boost with each coordinate replaced by its difference. So the algebra of @der:lrt-invariant goes through unchanged. Square both lines and subtract them. The cross terms cancel, and $\gamma^2(1 - \beta^2) = 1$ is left as a factor, so

$$
c^2\,\Delta t'^2 - \Delta x'^2 = c^2\,\Delta t^2 - \Delta x^2 .
$$

A boost along $x$ leaves the coordinates across the motion as they are, $\Delta y' = \Delta y$ and $\Delta z' = \Delta z$. Subtract their squares from both sides, and the result is $s'^2 = s^2$.
:::

The interval is to spacetime what the distance between two points is to a plane. Turn the axes of a plane, and both coordinates of a point change, but the distance from the origin does not. Change the frame, and the time and the distance between two events change, but the interval does not. The signs differ, and the difference matters. The sum $c^2\Delta t^2 + \Delta x^2$ changes from frame to frame, as @sec:lrt-derivation showed for the flash.

## Three kinds of pairs

The sign of the interval is the same in every frame, so it sorts pairs of events in a way that all frames accept. Keep to one line of space, with $\Delta y = \Delta z = 0$, and compare $c\,|\Delta t|$ with $|\Delta x|$.

- If $c\,|\Delta t| > |\Delta x|$, then $s^2 > 0$. Light has time to get from one event to the other, with time to spare. The pair is timelike.
- If $c\,|\Delta t| = |\Delta x|$, then $s^2 = 0$. A ray of light can join the two events, and nothing slower can. The pair is lightlike.
- If $c\,|\Delta t| < |\Delta x|$, then $s^2 < 0$. Even light cannot get from one event to the other in time. The pair is spacelike.

On the diagram of $S$, put the first event at the origin $O$. The two rays of light through $O$ cut the paper into four parts (@fig:std-interval). The events above $O$ between the rays form a *timelike* pair with $O$, and so do the events below it. The events on the rays form *lightlike* pairs. The events to the left and to the right of the rays form *spacelike* pairs. The hyperbolas of @sec:std-moving-axes are the curves of one interval from $O$: $s^2 = \qty{1}{m^2}$ on the upper and lower branches, $s^2 = \qty{-1}{m^2}$ on the side branches.

::: figure fig:std-interval {fig=r1-05-interval width=0.8}
The three kinds of pairs of events, on the diagram of $S$ with $x$ and $ct$ in metres. The dashed rays of light through $O$ cut the diagram into four parts. An event in the shaded parts above and below $O$ forms a timelike pair with $O$. An event on a ray forms a lightlike pair, and an event in the parts to the left and right a spacelike pair. The hyperbolas join the events at one interval from $O$: $s^2 = \qty{1}{m^2}$ on the upper and lower branches, and $s^2 = \qty{-1}{m^2}$ on the side branches.
:::

## What the interval measures

A timelike pair has a frame in which both events happen at one place. Let a frame move from the first event to the second at the speed $v = \Delta x/\Delta t$, which is below $c$ for a timelike pair. In that frame $\Delta x' = 0$, so $s^2 = c^2\Delta t'^2$. The time between the events in that frame is

$$
\Delta t' = \frac{s}{c} = \sqrt{\Delta t^2 - \frac{\Delta x^2}{c^2}} .
$$ {#eq:std-interval-time}

This is the time read by a clock that travels from one event to the other at constant speed. Every other frame finds a longer time, since in every other frame $\Delta x'^2 > 0$ adds to $s^2$. This is time dilation again, now as a statement about one number. The puzzle at the end of @sec:std-world-lines is settled by it. One year of the ship spans $5/3$ years and $4/3$ light years in the frame of the Earth. Its interval is $(5/3)^2 - (4/3)^2 = 1$ square year, and the clock of the ship reads one year. The length on the paper is not the time of the clock; the interval is. Chapter 6 calls this time the proper time, and extends it to world lines that bend.

A spacelike pair has a frame in which both events happen at one time. That frame moves at the speed $c^2\Delta t/\Delta x$, which is below $c$ for a spacelike pair, as in part (b) of @ex:std-star. In that frame $\Delta t' = 0$, and the distance between the events is $\sqrt{-s^2}$. For the ship and the star it is $\sqrt{16} = 4$ light years, the distance found there in the frame at $0.6c$. Every other frame finds a larger distance. No frame finds a spacelike pair at one place, since that would need $s^2 = c^2\Delta t'^2 \geq 0$.

A lightlike pair has an interval of zero in every frame. No frame finds its two events at one place or at one time.

::: example ex:std-moon (A flash on the Moon)
*Problem.* A lamp on the Moon flashes. The Moon is \qty{384400}{km} from the Earth, and we take both as at rest in one frame $S$ and leave out the size of the Earth. (a) Find the interval between the flash and the arrival of its light on the Earth. (b) A lamp on the Earth flashes \qty{1.000}{s} after the flash on the Moon, by the clocks of $S$. Find the interval between the two flashes, and the frame in which they happen at once. (c) Do the same for a lamp on the Earth that flashes \qty{2.000}{s} after the flash on the Moon. Find also the time between the two flashes in the frame in which they happen at one place.

*Solution.* Use seconds and light seconds, with the Earth at $x = 0$ and the Moon at $x = 384400/299792.458 = 1.282$ light seconds. Call the flash on the Moon $M$, at $x = 1.282$ and $ct = 0$.

(a) The light reaches the Earth at $ct = 1.282$, so $c\,\Delta t = 1.282$ and $\Delta x = -1.282$. The interval is $1.282^2 - 1.282^2 = 0$. The pair is lightlike, as every emission and arrival of one flash of light is.

(b) For the lamp at $x = 0$, $ct = 1.000$,

$$
s^2 = 1.000^2 - 1.282^2 = -0.644 \text{ square light seconds} .
$$

The pair is spacelike. No signal from $M$ can cause the second flash. The frame in which the flashes happen at once has $c\,\Delta t' = \gamma(c\,\Delta t - \beta\,\Delta x) = 0$, so $\beta = c\,\Delta t/\Delta x = 1.000/(-1.282) = -0.780$. It moves at $0.780c$ from the Moon toward the Earth. In it the flashes are $\sqrt{0.644} = 0.803$ light second apart, or \qty{240600}{km}.

(c) For the lamp at $ct = 2.000$, $s^2 = 2.000^2 - 1.282^2 = 2.356$ square light seconds. The pair is timelike. The frame in which both flashes happen at one place has $\Delta x' = \gamma(\Delta x - \beta\,c\,\Delta t) = 0$, so $\beta = -1.282/2.000 = -0.641$. A rocket that passes the Moon at the first flash and flies to the Earth at $0.641c$ is at both flashes. By @eq:std-interval-time its clock reads

$$
\frac{s}{c} = \sqrt{2.356} = \qty{1.535}{s}
$$

between them, against \qty{2.000}{s} in $S$ (@fig:std-moon).

*Check.* At $0.641c$, $\gamma = 1/\sqrt{1 - 0.411} = 1.303$, and $\qty{2.000}{s}/1.303 = \qty{1.535}{s}$, as time dilation gives. At $0.780c$, $\gamma = 1.598$. In that frame the two flashes happen at once, one at the Earth and one at the Moon. So their distance is the distance from the Earth to the Moon, contracted: $1.2822/1.5977 = 0.8025$ light second, as in (b).
:::

::: figure fig:std-moon {fig=r1-05-moon width=0.8}
The flashes of @ex:std-moon on the diagram of the frame of the Earth and the Moon, in seconds and light seconds. The flash $M$ on the Moon sends light that reaches the Earth at 1.282 s, along the dashed ray: a lightlike pair. The flash $L_1$ on the Earth at 1.000 s lies below the ray, and forms a spacelike pair with $M$. The flash $L_2$ at 2.000 s lies above it, and forms a timelike pair with $M$. The line from $M$ to $L_2$ is the world line of a rocket at $0.641c$, whose clock reads 1.535 s between the two.
:::

::: check chk:std-interval
1. Find the interval between the events $(x, ct) = (\qty{1}{m}, \qty{3}{m})$ and $(\qty{4}{m}, \qty{7}{m})$, and the kind of the pair.
2. Two events are \qty{600}{m} apart and \qty{1.0}{\micro s} apart in time in $S$. Can one of them cause the other?
3. A clock goes from one event to another at constant speed. In $S$ the events are 5 light years apart and 13 years apart in time. What does the clock read between them?
4. Why can no frame find two events of a spacelike pair at one place?
:::
