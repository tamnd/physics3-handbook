---
title: "Lab: two scales"
---

The two scales of @fig:trd-scales show the third law without numbers. This lab measures the two forces of one interaction pair at home, with two spring scales and the video of a phone. Hook scale A into scale B and pull. Scale A shows the pull of scale B on it, $F_\text{BA}$. Scale B shows the pull of scale A on it, $F_\text{AB}$. If the third law is right, @law:trd-third-law, the two readings are the same at every instant.

The lab tests the law in three cases. In the first run a door holds one scale, so only one person pulls. In the second run two people pull against each other and stand still. In the third run one person walks and pulls the other along, so the bodies speed up and one person "wins". Many people expect the readings to differ in the third run.

## The lab

::: lab lab:trd-two-scales (The two pulls between two scales) {kind=home kit=phone}
*Goal.* Hook two spring scales together, and record the reading of each scale while you pull, in three runs. Then test that the two readings are the same at each instant. Plot one reading against the other: the graph must be a straight line through the origin with the slope 1.

*Kit.* Two spring scales of the same kind, with a hook and a dial, and a range of about \qty{50}{N}. Luggage scales with a dial work well. A short strong string. A door with a firm handle that opens away from you. A friend. A phone that records video, and a chair to hold it. If you can, a third person who films the third run. Masking tape and a pen.

*Set-up.* @fig:trd-scales-setup shows the set-up. Mark the scales A and B with tape. Lay each scale flat on a table with nothing on its hook. Check that it reads zero, and set the zero if the scale has a knob for it. Hook the hook of A into the hook of B. Put the phone on the chair, so that the video shows both dials and their marks. If your scales read in kilograms, multiply each reading by $\const{g}$ to get the force in newtons. Chapter 9 explains this rule.

::: figure fig:trd-scales-setup {fig=s14-08-scales-setup width=1}
The set-up of the lab, seen from the side (not to scale). (a) The first run: a string ties scale B to the handle of a shut door, and you pull on scale A. (b) The second run: you and a friend pull against each other. In both runs the phone on the chair films the two dials.
:::

*Steps.*

1. Before you start, write down your prediction for each run. In the first run, does the door pull back as hard as you pull? In the third run, which scale reads more: the scale at your hand or the scale at the hand of your friend?
2. The first run. Tie the ring of B to the door handle with the string, and shut the door. Start the video. Hold the ring of A and pull slowly along the line of the two scales, up to about \qty{40}{N}. Hold the pull for a few seconds, and then let it go slowly. Stop the video.
3. The second run. Your friend holds the ring of B, and you hold the ring of A. Start the video. Stand still and pull against each other for about \qty{10}{s}, sometimes harder and sometimes more gently. Stop the video.
4. The third run. Hold the ring of A behind you, as you hold the handle of a suitcase on wheels that you pull along. Your friend holds the ring of B and holds back a little, but walks behind you. Start from rest, walk a few slow steps, and stop. The third person walks beside you and films the dials. If you have no third person, hold the phone in your free hand.
5. Play each video frame by frame. Every \qty{0.5}{s}, write down the reading of A and the reading of B at the same frame, to the nearest half of the smallest mark.
6. For each run, find the difference of each pair of readings, the reading of B minus the reading of A. Find the mean, the least and the largest difference.
7. Plot the reading of B against the reading of A for all the runs, and draw the line on which the two readings are equal. With a spreadsheet, find the slope of the best line through the origin. In most spreadsheets this is a trend line with the intercept set to zero.
8. Swap the scales: do the second run again with B at your hand and A at the hand of your friend. If one scale reads more in both orders, the two scales do not agree. To find which one is wrong, hang a bag of known mass from each scale in turn.

::: safety
Pull gently, and stay within the range of the scales. If a hook slips or the string breaks, a stretched scale can fly back toward the person who pulls. Tie the string with a firm knot, hold each ring firmly, and keep faces away from the line of the pull. In the third run, walk slowly on a flat floor with nothing to trip over. Never pull a person who stands on wheels.
:::
:::

Write the prediction first, before any run. In classes where students wrote predictions before they saw short experiments on force and motion, they learned more than in usual lectures [@sokoloff1997].

## Results

The readings in this section are simulated: a computer made them to show what a lab of this kind gives. For each run it took a smooth made-up pull, the same at the two hooks, as the third law says. It added to each reading a scatter of about \qty{0.3}{N}, from a shaking needle and a blurred frame. Then it rounded the reading to the nearest \qty{0.5}{N}. So the readings show what the lab gives if the law holds, with the errors of real readings. Your own readings will differ.

Each run gave 25 readings of each scale, from 0 to \qty{12}{s}. The table gives the results of the three runs.

| run | first: door | second: at rest | third: walking |
| --- | --- | --- | --- |
| largest reading (N) | 40.0 | 33.5 | 35.0 |
| slope of B against A | 0.990 | 1.002 | 0.994 |
| mean of B minus A (N) | $-0.04$ | $+0.06$ | $-0.02$ |
| least of B minus A (N) | $-1.5$ | $-0.5$ | $-1.0$ |
| largest of B minus A (N) | $+1.0$ | $+1.0$ | $+1.0$ |

@fig:trd-scales-trace shows the readings of the third run against the time. The pull rises when you start to walk, it rises and falls with your steps, and it falls to zero when you stop. At each instant the dot of A and the ring of B are at nearly the same height. The second table gives the readings of the third run at each whole second.

::: figure fig:trd-scales-trace {fig=s14-08-scales-trace width=1}
The readings of scale A (dots) and scale B (rings) against the time, in the third run (simulated readings). You walk and pull your friend along. Look at each instant: the two readings rise and fall together.
:::

| time (s) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A (N) | 0 | 18.0 | 24.0 | 28.5 | 14.0 | 29.5 | 28.5 | 16.0 | 27.0 | 25.0 | 27.0 | 17.0 | 0 |
| B (N) | 0.5 | 17.5 | 24.0 | 28.0 | 14.5 | 29.5 | 28.5 | 16.0 | 26.0 | 25.0 | 27.0 | 17.0 | 1.0 |

In this table the differences are $+0.5$, $-0.5$, 0, $-0.5$, $+0.5$, 0, 0, 0, $-1.0$, 0, 0, 0 and $+1.0$ N. Their sum is zero, so their mean is zero.

@fig:trd-scales-fit plots the reading of B against the reading of A for all 75 pairs of readings. The points lie close to the line on which the two readings are equal. The best line through the origin has the slope 0.995. It differs from the slope 1 by 0.5 %, which is \qty{0.2}{N} at a reading of \qty{40}{N}. In the graph this line lies on top of the line of equal readings. The mean of all 75 differences is \qty{0.00}{N}, and the differences go from \qty{-1.5}{N} to \qty{+1.0}{N}.

::: figure fig:trd-scales-fit {fig=s14-08-scales-fit width=0.7}
The reading of scale B, $F_\text{AB}$, against the reading of scale A, $F_\text{BA}$, for all 75 pairs of readings of the three runs (simulated readings). The line marks equal readings. Look at how far the points lie from the line.
:::

## What the lab shows

The readings of the two scales agree at every instant, within the errors of the readings. Each reading can be wrong by half of the reading step, here \qty{0.25}{N}, plus the shake of the needle. So two readings of the same force can differ by about \qty{1}{N}, and the differences in the tables are of this size. Their means are less than \qty{0.1}{N} in each run, much less than the readings themselves. The pull of A on B and the pull of B on A have the same size, as @law:trd-third-law says.

The first run shows that a door can pull back as hard as you pull, although it does nothing. Scale B, held by the door, pulls on scale A as hard as scale A pulls on it. A body does not need to be alive or to "try" to pull back.

The third run shows that the law holds while the bodies speed up, and while one person "wins". You pull your friend forward, but she pulls you back as hard. Your friend speeds up because of the forces on her. The pull of the scale on her is larger than the backward push of the floor on her feet. You speed up because the forward push of the floor on your feet is larger than the pull of the scale on you, @sec:trd-walking. The two forces of the pair act on different bodies, so you cannot compare them to find out who wins. @mis:trd-bigger-pushes comes back to this idea.

Three effects can change all the readings of a run in the same way. They are systematic errors, and more readings do not remove them.

- A scale can read too high or too low over its whole range. The swap in step 8 shows this error: if one scale reads more in both orders, the scales do not agree. A bag of known mass shows which scale is wrong.
- A scale that does not read zero with nothing on its hook adds the same amount to each reading. Check the zero before each run.
- A scale has a mass. In the third run a part of the pull speeds up the scale itself. A scale of about \qty{0.2}{kg} that speeds up at about \qty{1}{m/s^2} needs a net force of about \qty{0.2}{N}, @law:snd-second-law. This is less than half of a step of the readings, so the lab cannot see it.

::: check chk:trd-scales-lab
1. Scale A shows the pull of which body on which body? Write it as a force with two letters, and do the same for scale B.
2. In the third run, a classmate says that the scale at your hand must read more, because you pull your friend along. What do the readings say? Why do you and your friend move forward?
3. Both scales read in kilograms, and at one instant both show \qty{2.5}{kg}. Find the force of each scale on the other in newtons.
4. In the table of the third run, B reads \qty{1.0}{N} at \qty{12}{s} while A reads zero. Does this show that B reads too high? Use the mean of the differences of the third run.
5. In the second run, scale A reads \qty{1}{N} more than scale B at every instant. After the swap in step 8, scale A still reads \qty{1}{N} more. What does this show about the scales, and about the two pulls?
:::
