---
title: "Lab: the marble race"
---

The race of the opening can be run on a table at less than half its size, with two marbles and a tube of foam pipe insulation. The lab tests two claims of this chapter. The cycloid of @sec:var-brachistochrone beats the straight ramp by the ratio of times that the computation gives. A rolling marble is slower than the sliding bead by the factor $\sqrt{7/5}$ of the opening, on both tracks alike.

## Why a ratio is a fair test

Make the drop $H = \qty{0.40}{m}$ and the run $D = \qty{0.80}{m}$, the shape of the opening at $0.4$ of its size. The cycloid through the end has the same angle $\phi = 3.508$ as in @ex:var-cycloid, and $R = 0.4\times\qty{0.517}{m} = \qty{0.207}{m}$. It dips \qty{1.4}{cm} below the end, at \qty{65.0}{cm} along, and it is \qty{97.8}{cm} long; the ramp is \qty{89.4}{cm}. By @eq:var-cycloid-time a bead slides down the cycloid in \qty{0.509}{s}, and down the ramp in $\sqrt{2(H^2 + D^2)/(gH)} = \qty{0.639}{s}$.

A marble that rolls without slipping carries $\tfrac75$ of the sliding kinetic energy at each speed, so its speed at each depth is $\sqrt{5/7}$ of the bead's. Every time grows by $\sqrt{7/5} = 1.183$, to \qty{0.603}{s} on the cycloid and \qty{0.756}{s} on the ramp. The cycloid wins by \qty{0.153}{s}.

The ratio of the two times is $1.253$ for the bead and for the marble alike. It does not depend on $g$, on the size of the tracks or on how the marble turns, as long as it turns the same way on both tracks. A loss that slows both marbles by the same share leaves it as it is. So the ratio tests only the shape of the cycloid, and the times themselves test the factor $\sqrt{7/5}$.

## Building the tracks

Each track is a channel of foam laid on the top edge of a profile of stiff cardboard (@fig:var-lab-setup). Foam insulation for pipes of \qty{22}{mm} is a tube with a slit along one side. Cut it in half along its length, opposite the slit, and you have two open channels, each as long as the tube. A tube of \qty{1}{m} makes both tracks. A marble \qty{16}{mm} across lies in the bottom of the channel, which is about \qty{22}{mm} across. So it touches at one line only and rolls on its full radius, as the factor $\tfrac75$ needs.

For the cycloid, draw a level line near the top of a sheet of cardboard about \qty{90}{cm} by \qty{55}{cm}, and mark the start on it. Mark the points of the table, with $x$ along the line and $y$ down from it. They come from @eq:var-cycloid with $R = \qty{20.7}{cm}$.

| $\phi$ | $0.5$ | $1.0$ | $1.5$ | $2.0$ | $2.5$ | $3.0$ | $\pi$ | $3.508$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $x$ (cm) | 0.4 | 3.3 | 10.4 | 22.6 | 39.3 | 59.1 | 65.0 | 80.0 |
| $y$ (cm) | 2.5 | 9.5 | 19.2 | 29.3 | 37.3 | 41.2 | 41.4 | 40.0 |

Join the points with a smooth curve, bending a thin strip of wood or plastic through them, and cut along it with a craft knife. The lower piece is the profile. For the ramp, cut a second sheet along the straight line from the start to the end. Stand the two profiles upright side by side, about \qty{5}{cm} apart, with their starts at the same height, and lay a channel along the top edge of each, open side up. Fix it with tape every \qty{10}{cm}, so that its bottom follows the edge without lumps.

The top of the cycloid runs straight down. A marble cannot sit there, so it rests on a ruler laid across the mouth of the channel. Knock the ruler away from the side, and the marble drops into the channel. The knock also starts the acoustic stopwatch of phyphox, which starts or stops on any loud sound [@phyphox-acoustic-stopwatch]. At the end, tape a metal spoon across the channel: the marble hits it, and the clink stops the clock. Lay the phone at the same distance from the start and from the end, so that the sound takes the same time from both.

::: figure fig:var-lab-setup {fig=f4-13-lab-setup width=1}
The set-up of the lab. (a) Two profiles of cardboard standing side by side, seen from the front. The cycloid (accent) goes \qty{40}{cm} down and \qty{80}{cm} along, with a dip of \qty{1.4}{cm}; the straight ramp is in ink. Each has a channel of foam along its top edge. A ruler across the start holds the marble; a spoon across the end stops it. The phone lies at the same distance from both. (b) A cut through a channel: a marble \qty{16}{mm} across lies in a channel about \qty{22}{mm} across and touches it along its bottom.
:::

## The lab

::: lab lab:var-marble-race (The marble race) {kind=home kit=phone}
*Goal.* Time a solid marble on a cycloid and on a straight ramp with the same ends, \qty{40}{cm} down and \qty{80}{cm} along. Test the ratio of the times against the computed $1.253$, and the times against the computed ones for a rolling and for a sliding body.

*Kit.* A phone with the free app phyphox [@staacks2018]. Two glass marbles of the same size, about \qty{16}{mm}. A tube of foam pipe insulation for pipes of \qty{22}{mm}, \qty{1}{m} long. Two sheets of stiff cardboard about \qty{90}{cm} by \qty{55}{cm}, a craft knife, a thin strip of wood or plastic, tape, a ruler, a tape measure and a metal spoon. Books to hold the profiles upright.

*Set-up.* Build the two tracks as above, and check with the tape measure that the ends are \qty{40.0}{cm} below the starts and \qty{80.0}{cm} along, to \qty{2}{mm}. In phyphox open the acoustic stopwatch, and set its threshold so that talking does not start it but a knock on the ruler does.

*Steps.*

1. Before you start, write down your prediction: which marble wins the race, and by how much.
2. Put a marble at the start of each track, resting on one ruler laid across both channels. Knock the ruler away and watch the race. Film it with the slow motion of the phone if it has one, and read the gap between the two arrivals from the film.
3. Put one marble at the start of the cycloid and start the stopwatch. Knock the ruler away from the side, without a push down. Read the time from the knock to the clink. Repeat five times.
4. Do the same on the ramp, five times.
5. Find the mean time on each track and its spread. Divide the mean on the ramp by the mean on the cycloid, and compare the ratio with $1.253$.
6. Compare the two means with the rolling times \qty{0.603}{s} and \qty{0.756}{s}, and with the sliding times \qty{0.509}{s} and \qty{0.639}{s}.
7. If your times are longer than the rolling ones, find by what share. Check whether the share is the same on both tracks.

::: safety
Cut the foam and the cardboard on a board, with the blade moving away from your hand. Keep marbles away from small children, who can swallow them, and pick up every marble from the floor after the lab.
:::
:::

## What to expect

The readings in this section are simulated: a computer made them to show what a lab of this kind gives. It used the rolling times of the section, made \qty{3}{\%} longer by the soft foam, and gave each time a scatter of \qty{8}{ms}. Five runs on the cycloid gave \qty{0.620}{s}, \qty{0.633}{s}, \qty{0.615}{s}, \qty{0.607}{s} and \qty{0.623}{s}, a mean of \qty{0.620}{s}. Five runs on the ramp gave \qty{0.784}{s}, \qty{0.782}{s}, \qty{0.783}{s}, \qty{0.778}{s} and \qty{0.774}{s}, a mean of \qty{0.780}{s} (@fig:var-lab-expect).

The ratio of the means is $0.780/0.620 = 1.259$, against the computed $1.253$. The spread of the mean is \qty{4}{ms} on the cycloid and \qty{2}{ms} on the ramp, so the ratio is good to about $0.01$, and it agrees. The means are \qty{2.8}{\%} and \qty{3.3}{\%} longer than the rolling times, the same share within the scatter, and \qty{22}{\%} longer than the sliding times. Your times will differ with your foam and your marbles. Near its top the cycloid is almost upright, and there the foam cannot grip the marble hard enough to make it roll, so it slides at first while it spins up. With a coefficient of friction of $0.4$ to $1.0$ for glass on foam, it rolls cleanly after \qty{0.10}{s} to \qty{0.24}{s}. It arrives at most \qty{2}{ms} early, \qty{0.3}{\%} of its time, well inside the scatter. What should hold is the ratio, and a share of extra time that is the same on both tracks.

::: figure fig:var-lab-expect {fig=f4-13-lab-expect width=1}
What the lab should give. (a) The distance along against the time for a rolling marble on the cycloid (accent) and on the ramp (ink), computed. The cycloid arrives at \qty{0.603}{s}, \qty{0.153}{s} ahead. (b) Five simulated times on each track (dots), against the computed times for a rolling marble (solid) and a sliding bead (dashed). The simulated times lie about \qty{3}{\%} above the rolling ones on both tracks, and far above the sliding ones.
:::

## What the lab shows

The race of step 2 answers the question of the opening. The longer track wins. The film shows the ramp marble ahead along the table for the first \qty{0.22}{s}, while the cycloid marble drops. Then the cycloid marble, lower and faster, passes it \qty{7}{cm} from the start. Steps 3 to 5 make it a number: the ratio of the times is that of @sec:var-brachistochrone, whatever the size, the gravity or the turning of the marble. Step 6 shows that the sliding times are wrong for a marble by about a fifth: the energy that goes into turning is not lost, but it is not speed either. A share of extra time that is the same on both tracks points to a loss in the foam. A share that is larger on one track points to a fault in that track, such as a lump or a wrong end height.

::: check chk:var-race-lab
1. A table-tennis ball has the factor $\tfrac53$ in place of $\tfrac75$. Find its times on the two tracks, and their ratio.
2. Explain why the ratio of the times does not depend on $g$.
3. The end of the ramp is \qty{1.0}{cm} too high. Estimate how much its time changes.
:::
