---
title: "Lab: the overtones of a real drum"
---

A phone can hear the modes of @sec:bsl-drum one by one. Its microphone records the sound of a strike, and a spectrum app splits it into peaks. The peaks of a real drum should stand in the ratios $1.593$, $2.136$ and $2.295$ to the lowest, and the place of the strike should switch some of them on and off. This lab tests both.

## What to measure

A frame drum suits the lab best. It is one head stretched over a shallow hoop, with no bowl behind it, and it is small enough that the air loads its head only a little. Its modes lie close to those of the ideal head [@scott2022]. A hand drum, a tom with its lower head taken off, or a snare drum with its snares switched off also works.

The strike rule of @eq:bsl-strike gives the plan. A strike at the centre C feeds only the modes with $n = 0$. A strike at H, halfway out, feeds every mode, but $(0, 2)$ only weakly, since its nodal circle at $0.436\,a$ passes close by. A fingertip resting lightly on the centre damps the modes with $n = 0$, which move there, and leaves those with $n \ge 1$, which are still there. So three strikes sort the peaks into the two families (@fig:bsl-lab-expect).

The phone must not sit above the centre. A mode with $n \ge 1$ has as much head moving up as moving down, on the two sides of each nodal diameter. Straight above the centre the sound of the two sides arrives at the same time and cancels. Off to the side, above the rim, the nearer half wins, and the mode is heard (@fig:bsl-lab-setup).

::: figure fig:bsl-lab-setup {fig=f4-10-lab-setup width=1}
The set-up of the lab. (a) The drum seen from above, with the points of the strikes: C at the centre and H halfway to the rim, and the fingertip F at the centre for the third strike. The phone sits above the rim, off to the side. (b) Seen from the side: the drum rests on a folded towel, and the phone is held about \qty{20}{cm} above the rim. Straight above the centre (dashed) the two halves of a mode with $n \ge 1$ cancel.
:::

## The lab

::: lab lab:bsl-drum (The overtones of a drum head) {kind=home kit=phone}
*Goal.* Find the frequencies of the first modes of a drum head. Sort them into the modes with $n = 0$ and $n \ge 1$ by where the head is struck and touched. Compare their ratios with the ideal head of @eq:bsl-drum-modes.

*Kit.* A drum with one head: a frame drum, a hand drum, a tom with its lower head off, or a snare drum with its snares off. A chopstick or a pencil to strike with. A phone with phyphox [@staacks2018] or another app that shows the spectrum of a sound and lets you read the frequency of each peak. A tape measure, a folded towel and a quiet room.

*Set-up.* Measure the diameter of the head inside the hoop, and mark C at the centre and H halfway to the hoop with a small piece of tape. Lay the drum flat on the towel, so that the table does not ring with it. Hold or prop the phone about \qty{20}{cm} above the hoop, with its microphone toward the head and not above the centre. Set the app to record about one second after a strike, with the finest frequency steps it offers.

*Steps.*

1. Before you start, write down your prediction. Which of the six modes of @fig:bsl-opening will you see after a strike at C, and which after a strike at H?
2. Strike C once, sharply, and let the chopstick bounce off. Note the frequency of each clear peak. Repeat twice more, and keep the peaks that come back each time.
3. Strike H in the same way, three times, and note the peaks.
4. Rest a fingertip lightly on C, and strike H. Note which peaks are gone and which remain.
5. If the drum has tuning screws, strike next to each in turn, about \qty{3}{cm} in from the hoop, and listen. If the pitch differs from screw to screw, the tension is uneven. Note it; the lab works without retuning.
6. Call the lowest peak that rings after a strike at C $f_{0,1}$. Divide the others by it, and match them to the ratios of @fig:bsl-opening. For the modes with $n \ge 1$, also divide by the lowest of them, $f_{1,1}$.

::: safety
Keep the strikes light, and keep the phone away from the head, so that neither is hit.
:::
:::

## What to expect

This page has no measured data set. The predictions for an ideal head are in @fig:bsl-lab-expect. A strike at C gives $(0, 1)$, then $(0, 2)$ at $2.295$ times higher, and $(0, 3)$ at $3.598$. A strike at H adds $(1, 1)$ at $1.593$, $(2, 1)$ at $2.136$, $(3, 1)$ at $2.653$, and more. The fingertip at C removes the first set and keeps the second. The ideal strike feeds the high modes strongly. A real chopstick touches the head for about a millisecond, so peaks above about a kilohertz come out weaker than the figure shows, as in @sec:bsl-drum.

::: figure fig:bsl-lab-expect {fig=f4-10-lab-expect width=1}
The spectrum that an ideal head predicts for the three strikes of the lab, by @eq:bsl-strike: the energy of each of the first ten modes over that of $(0, 1)$, against the frequency over $f_{0,1}$. (a) A strike at C: only $(0, 1)$, $(0, 2)$ and $(0, 3)$. (b) A strike at H: all ten, with $(0, 2)$ at $0.15$. (c) A strike at H with a fingertip at C: the modes with $n = 0$ are gone (open circles).
:::

Two things can move the peaks of a real drum away from the ideal. The first is the air. The head pushes the air on both of its sides, and that air moves with it and adds to its mass. The modes with long waves drag the most air, so their frequencies fall the most. Mode $(0, 1)$ is also the one that sends out its energy as sound fastest, so its peak is low and wide. For that reason, compare the modes with $n \ge 1$ among themselves. The ideal head puts $(1, 1)$, $(2, 1)$, $(3, 1)$ and $(4, 1)$ at $1 : 1.340 : 1.665 : 1.980$. In a kettle drum of \qty{66}{cm}, loaded by the air of its bowl and the room, the measured ratios of $(1, 1)$ to $(5, 1)$ are $1 : 1.50 : 1.98 : 2.44 : 2.91$, close to a harmonic series [@scott2022]. A frame drum should sit much nearer the ideal (@fig:bsl-lab-ratios).

::: figure fig:bsl-lab-ratios {fig=f4-10-lab-ratios width=1}
The modes $(1, 1)$ to $(5, 1)$ over the frequency of $(1, 1)$. Top row: an ideal head, $1$, $1.340$, $1.665$, $1.980$ and $2.289$ (open circles). Middle row: a kettle drum \qty{66}{cm} across, measured, $1$, $1.50$, $1.98$, $2.44$ and $2.91$ (accent dots) [@scott2022]. Bottom row: the harmonic ratios $1$, $1.5$, $2$, $2.5$ and $3$ (grey lines). The air of the drum pulls the measured row up to the harmonics.
:::

The second is the tension. A head is never pulled exactly evenly. On a drum with tuning screws it is pulled at six to ten points round its hoop. Then the pair of modes $\cos n\varphi$ and $\sin n\varphi$, which share a frequency on an even head, split into two peaks a few hertz apart. A strike at H then gives a double peak, or a peak that beats, rising and falling a few times a second. The basketball of @ex:bsl-basketball shows the same splitting for the same reason: a shape that is a little out of round.

## What the lab shows

The ratios test the shape of the modes, not their size. They do not need the tension, the mass of the head or even its radius, since all of them cancel in $f_{n,k}/f_{0,1}$. The radius enters only if you go on to find the speed of waves on the head, $c = 2\pi af_{0,1}/2.405$. That number then rests on $(0, 1)$, the mode that the air shifts most, so it comes out low.

The touch and the place of the strike test the shapes directly. A mode that survives the fingertip at the centre must have a nodal line through the centre, so $n \ge 1$. A peak that is strong after a strike at C and weak after one at H has a nodal circle near H, as $(0, 2)$ does. In this way a phone and a chopstick name the modes, with no picture of the head at all.

::: check chk:bsl-drum-lab
1. A frame drum gives peaks at \qty{142}{Hz} and \qty{326}{Hz} after a strike at the centre. What ratio do they make, and which modes are they?
2. Why does the fingertip at the centre not damp mode $(1, 1)$?
3. Why must the phone not be held straight above the centre of the head?
:::
