---
title: The first law
---

Go back to the three tracks of @fig:opening-cart-tracks. Each time the floor rubs less, the cart loses its speed more slowly. The rubbing of the floor and the push of the air are forces, and the less force there is, the less the velocity changes. Follow the list to its end: with no rubbing and no air the speed does not change at all. Nobody has a track with no friction, so this end of the list is an extrapolation. The rest of this section says why physicists trust it, and in which frames of reference it holds.

## Galileo's ramps

[Galileo Galilei]{.idx key="Galileo"} made the same extrapolation with a ball on ramps [@galilei1914, Third and Fourth Days]. Let a ball roll down one ramp and up a second ramp, as in @fig:ramps-thought-experiment. With smooth ramps the ball climbs the second ramp to almost the height from which it started. Now make the second ramp less steep. The ball still climbs to almost the same height, so it rolls a longer way along the ramp before it stops. Make the second ramp less steep again, and the way gets longer again. When the second ramp is level, the ball can never reach its starting height. It rolls on, and with no friction it rolls on for ever at the speed it had at the bottom.

::: figure fig:ramps-thought-experiment {fig=m1-03-ramps-thought-experiment interactive=ramps-thought-experiment width=1 alt="A ball rolls down a ramp on the left from a height h. On the right three second ramps of lower and lower slope rise to the same height h, at longer and longer distances. A fourth, level track goes on to the right edge with no end."}
Galileo's ramps. A ball let go at height $h$ climbs each second ramp to the same height $h$ when there is no friction. The lower the slope, the farther the ball rolls; on the level track it never stops. On the site you set the slope of the second ramp and watch the ball roll.
:::

The ramps show a pattern, and the pattern needs a test. The ramps never are free of friction, and the ball reaches a little less than its starting height. The [air track]{.idx} is the modern test. @fig:air-track-coast shows a glider that coasts on a level air track after one push. Within the error bars of the record its speed does not change over the length of the track.

::: figure fig:air-track-coast {fig=m1-03-air-track-coast width=0.9 alt="Points with error bars of speed against time for a glider on a level air track, from 0 to 3 seconds. All points lie near 0.50 metres per second. A horizontal line through them fits within the error bars."}
A glider coasts on a level air track. The points are the speeds from a simulated phone video at 30 frames per second, with an error of \qty{1}{mm} in each position; the bars are one standard uncertainty. The line is a constant speed of \qty{0.50}{m/s}, and the points scatter about it by about one bar. The lab of this chapter shows how to take such a record yourself.
:::

## Inertia and the first law

Lay a card on a glass, put a coin on the card, and flick the card away. The coin does not go with the card: it drops into the glass. A body keeps its velocity unless something acts on it, and the quick flick hardly acts on the coin. This property of matter is called **inertia**. The word comes from the Latin *iners*, "idle": a body does nothing to change its own motion. A body at rest stays at rest, and a body in motion goes on in a straight line at a constant speed. Rest is not special: it is motion with the velocity $\mathbf{v} = \mathbf{0}$.

We call the action that changes the velocity of a body a force. @sec:force-and-mass shows how to measure a force. Here we need only the idea that each force comes from another body: the floor, the air, the string, the Earth. A body that is far from all other bodies has no force on it. A body may also have several forces on it that cancel, as a book on a table has.

::: law law:newton-first (Newton's first law) {evidence=lab:cart-second-law}
In an inertial frame of reference, a body on which the net force is zero moves with a constant velocity: it stays at rest, or it moves in a straight line at a constant speed.
:::

The statement above is **Newton's first law**. It uses the words "inertial frame", which we define next, and "net force", the sum of all the forces on the body, which @sec:force-and-mass defines.

::: lean law:newton-first
Lean states the first law for a body whose position $\mathbf{r}(t)$ has the velocity $\mathbf{v}(t)$ as its derivative at each time: if the net force is zero at all times, then $\mathbf{v}(t) = \mathbf{v}(0)$. The positions are vectors of any real normed space, so the statement holds in one, two or three dimensions. Lean also checks a proof that the second law of @sec:second-law with a mass $m > 0$ gives the first law. The inertial frame is not a part of the statement. Lean takes the position and the velocity that an inertial frame measures, and experiments, not Lean, show that such frames exist.
:::

## Inertial frames

A puck slides on smooth ice, and nothing pushes it sideways. Seen from the ground, it moves in a straight line at a constant speed, as the first law says. Seen from a turntable that turns above the ice, the same puck moves on a curve, as @fig:inertial-and-not shows. For the turntable the velocity of the puck changes, but no body pushes the puck. The change comes from the turning of the turntable, not from a force. A velocity is always measured relative to a frame of reference: a set of axes and clocks fixed to some body, such as the ground or a car (Chapter 2 of this volume). So the first law cannot hold in every frame, and we need a name for the frames in which it does.

::: figure fig:inertial-and-not {fig=m1-03-inertial-and-not width=1 alt="Two panels. Left: in the frame of the ground the path of a puck is a straight line with dots at equal spacing. Right: in the frame of a turning table the path of the same puck curls into a curve, with dots at unequal spacing."}
One puck, two frames. (a) In the frame of the ground the puck moves in a straight line at \qty{0.50}{m/s}; the dots mark its place every \qty{0.2}{s}. (b) In the frame of a table that turns at 0.5 rad/s, the same motion is a curve. No force bends it: the frame turns under the puck.
:::

::: definition def:inertial-frame (Inertial frame)
An **inertial frame** of reference is a frame in which a body with no force on it moves with a constant velocity.
:::

The definition and the first law go together. The first law says that inertial frames exist, and the definition says how to find one. Watch bodies that no other body pushes or pulls, and pick the frame in which they move in straight lines at constant speeds. Chapter 2 of this volume showed that two frames that move at a constant velocity relative to each other measure the same acceleration of every body. So if a frame $S$ is inertial, each frame $S'$ that moves at a constant velocity relative to $S$ is inertial too. A frame that speeds up, slows down or turns relative to $S$ is not inertial.

## Is the ground an inertial frame?

The ground turns with the Earth once a day, and the Earth moves round the Sun once a year. So the frame of the ground is not exactly inertial. The question is how large the error is.

::: estimate est:ground-frame-error (How far the ground is from an inertial frame)
A point on the equator moves on a circle of radius $R = \const[4]{R_E}$ with the angular speed of the Earth, $\omega = \qty{7.292e-5}{rad/s}$. Its acceleration toward the axis of the Earth is
$$ a = \omega^2 R. $$
So $a = \qty{0.0339}{m/s^2}$. This is 0.35 percent of $g = \const{g}$. The centre of the Earth moves round the Sun on a near circle of radius $r = \const[4]{au}$ in one year, $T = \qty{3.156e7}{s}$. Its acceleration is $a = 4\pi^2 r / T^2 = \qty{5.93e-3}{m/s^2}$, which is 0.06 percent of $g$. Check of units: $(\text{rad/s})^2 \cdot \text{m} = \text{m/s}^2$, since the radian is a pure number.
:::

So the frame of the ground is inertial to about 3 parts in 1000 of $g$. For a cart, a ball or a car this error is smaller than the errors of the measurement, and in Chapters 3 to 12 we treat the ground as an inertial frame. For a pendulum that swings for hours, for the winds and for long-range shells the error matters. Chapter 13 measures it with the Foucault pendulum. The frame in which the Sun is at rest and the axes point at distant stars is better still. The Sun moves round the centre of the Galaxy with an acceleration of about \qty{2e-10}{m/s^2}, far below anything this volume measures. @fig:frame-accelerations compares the four accelerations on a scale of powers of ten.

::: figure fig:frame-accelerations {fig=m1-03-frame-accelerations width=1}
The accelerations of three frames and the acceleration $g$ of free fall, on a scale of powers of ten. A point on the equator has \qty{0.0339}{m/s^2}. The centre of the Earth on its orbit has \qty{5.93e-3}{m/s^2}. The Sun on its path round the centre of the Galaxy has about \qty{2e-10}{m/s^2}.
:::

Now look at your prediction for @fig:predict-cart. On a track with no friction the speed after the push is a horizontal line: it stays at the value that the push gave. On a real track it falls, as in @fig:opening-cart-tracks. If you drew a line that falls to zero on the track with no friction, you used the idea that motion needs a force. This idea is old and common, and the misconceptions at the end of this chapter come back to it.

The first law has limits. It holds in inertial frames only, and in Newton's mechanics all inertial frames share one flat space and one time. At speeds near the speed of light, [special relativity]{.idx key="relativity!special"} keeps the inertial frames, but the clocks of two such frames do not agree. Near a large mass, as near a neutron star, general relativity replaces the inertial frames by freely falling frames (shelf R).

::: check chk:first-law
1. A hockey puck slides on ice and slows from \qty{10}{m/s} to \qty{9}{m/s} in \qty{5}{s}. Is there a net force on it? Which body exerts it?
2. A passenger in a bus that brakes sees a ball roll forward along the floor. Is the frame of the bus inertial? Explain with the first law.
3. A train moves at a constant \qty{30}{m/s} on a straight level track. A frame fixed to the train is inertial to the same precision as the frame of the ground. Why?
:::
