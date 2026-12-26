---
title: Clocks and frames
---

A storm is \qty{3.0}{km} away, and lightning strikes at a time that the news later gives as 21:14:07. What does that time mean? Nobody stood beside the strike with a watch. You saw the flash a little after it, and you heard the thunder much later. To say when the strike happened, physics needs clocks at the places where things happen. This section says what a clock is, and how a frame of reference can carry clocks everywhere.

## What a clock is

A clock is two things: something that repeats at a steady rate, and a counter of the repeats. A pendulum swings, and gears count the swings. A quartz watch has a small fork of quartz crystal that vibrates $32\,768$ times a second. That number is $2^{15}$, so a chain of fifteen circuits that each halve the rate turns the vibration into one pulse a second. The pulse moves the hand.

::: example ex:pst-quartz (How good is a quartz watch?)
*Problem.* A quartz watch gains \qty{0.5}{s} a day. By what fraction does its crystal run fast? By how many hertz is its frequency off?

*Solution.* A day has \qty{86400}{s}. The fraction is $0.5/86\,400 = 5.8 \times 10^{-6}$, about six parts in a million. The crystal then vibrates $32\,768 \times 5.8 \times 10^{-6} = \qty{0.19}{Hz}$ too fast.

*Check.* Makers of cheap quartz watches promise an error of about \qty{15}{s} a month. That is \qty{0.5}{s} a day, so this watch is a typical one.
:::

The second itself is defined by a clock. Atoms of caesium-133 absorb microwaves of one sharp frequency, and the definition fixes that frequency at $9\,192\,631\,770$ Hz [@bipm2019]. A caesium clock tunes a microwave oscillator to the atoms and counts its cycles. When it has counted $9\,192\,631\,770$ cycles, one second has passed. The best caesium clocks agree with each other to about one part in $10^{16}$.

Any steady repeat will do, and this chapter needs one more: the light clock. Two mirrors face each other a distance $L$ apart, and a pulse of light bounces between them. Each round trip takes $2L/c$, and a counter counts the trips. With mirrors \qty{0.15}{m} apart a round trip takes $0.30/c = \qty{1.0}{ns}$, so the clock ticks a billion times a second. Nobody builds watches this way. The light clock is useful because the second postulate tells exactly how its light moves in any frame. Later in this chapter it shows how fast a moving clock runs.

## A frame of rods and clocks

M1, Chapter 1, described a [[frame-of-reference|frame of reference]] by a body at rest, axes and a clock. In relativity one clock is not enough. Picture instead a lattice of rods, each a metre long, joined at right angles to fill space (@fig:pst-lattice). At every corner of the lattice sits a clock. All the rods and clocks are at rest relative to each other, and the whole lattice is the frame.

::: figure fig:pst-lattice {fig=r1-02-lattice width=0.8}
A frame of reference as a lattice of rods with a clock at each corner, after Taylor and Wheeler [@taylor1992]. A spark at the dot is an event. The clock nearest to it records the time on its own face, and its place in the lattice gives the position. The clocks must first be set to one time, the job of @sec:pst-synchronising.
:::

The lattice is an idea, not a building. Yet it says what a measurement in a frame is. When something happens, the clock at that place records it. The place of the clock in the lattice gives the position, and its reading gives the time. Nobody needs to send a message or see anything from far away. The records are collected later, at leisure, and put together into one table of events.

## Events

Physics in a frame is a list of things that happen at one place at one moment. A spark, the decay of a muon and the tick of a clock are such things. Each of these is an event. It has four coordinates in a frame, a position $x, y, z$ and a time $t$. The flash of the lamp in @fig:pst-opening is an event, and so is the arrival of its light at each door. Chapter 1 used events when it transformed the coordinates $(x, t)$ into $(x', t')$ (@fig:gal-frames).

Two events at the same place, such as two ticks of one clock, are easy to compare. One clock reads both. Two events at different places are harder, because their times come from two clocks. Whether the two clocks agree is the whole question of the next section.

## Recording is not seeing

The time of an event in a frame is the reading of the clock beside it. It is not the time at which somebody far away sees it. Light carries the news, and light takes time.

::: example ex:pst-seeing (Two flashes seen at once)
*Problem.* You stand at the origin of a frame. A flash at \qty{300}{m} from you and a flash at \qty{3.0}{km} from you reach your eye at the same moment. Did they happen at the same time? If not, which came first, and by how much? And the thunder of the far flash, at \qty{343}{m/s}?

*Solution.* Light covers \qty{300}{m} in $300/c = \qty{1.0}{\micro s}$ and \qty{3.0}{km} in \qty{10.0}{\micro s}. You saw both at once, so the far flash happened $10.0 - 1.0 = \qty{9.0}{\micro s}$ before the near one. A clock beside each flash records that directly. The thunder of the far flash takes $3000/343 = \qty{8.7}{s}$ to reach you.

*Check.* The rule of counting the seconds to the thunder works because light arrives almost at once. In \qty{8.7}{s} light would go $2.6 \times 10^{9}$ m, more than six times the distance to the Moon.
:::

An observer in relativity is the whole lattice of clocks, not a pair of eyes. Say that an observer finds two events at the same time. In this book that means that the clocks beside the two events give the same reading. The delays of seeing have been taken out. The effects of the next sections are not delays of seeing. They stay after every such correction.

::: check chk:pst-clocks
1. Each swing of the pendulum of a clock, from one side to the other, takes one second, so its period is \qty{2.0}{s}. How long is the pendulum, with $g = \const{g}$?
2. How many cycles does a caesium clock count in one hour?
3. Mirrors \qty{1.5}{m} apart make a light clock. How long does one round trip take, and how many ticks does it make in a second?
4. The Sun is \qty{1.496e11}{m} away. A flare on the Sun is seen on the Earth at 12:00:00. At what time did it happen, in the frame of the Earth?
:::
