---
title: "Lab: how precise is a phone stopwatch?"
---

The question of the chapter is how precise a phone stopwatch is. In this lab you time the same short event in two ways: by hand with the stopwatch of the phone, and with the acoustic stopwatch of the app phyphox [@staacks2018]. The acoustic stopwatch starts at one loud sound and stops at the next, with no hand in the loop. So it shows what the hand adds.

The event is a ball that falls from the edge of a table to the floor. A tap with a ruler pushes the ball off the edge, and the ball hits the floor about 0.4 s later. The tap and the hit on the floor are two sharp sounds. The fall is short, so the delay of the hand is a large part of each time.

## The lab

::: lab lab:msr-stopwatch (How precise is a phone stopwatch?) {kind=home kit=phone}
*Goal.* Time the fall of a ball by hand twenty times and with the acoustic stopwatch twenty times. Find the mean and the uncertainty of each set, and compare them.

*Kit.* A phone with the free app phyphox and its experiment "Acoustic stopwatch". The stopwatch of a second phone, or of the same phone between the acoustic runs. A small hard ball, such as a table tennis ball or a rubber ball. A ruler. A table with a hard floor under it, of tiles or wood. A tape measure, a notebook and a second person.

*Set-up.* @fig:msr-lab-setup shows the set-up. Put the ball on the edge of the table and the phone with phyphox on the floor, about \qty{1}{m} from the place where the ball lands. In the settings of the acoustic stopwatch, set the threshold so that a tap of the ruler on the table starts it and talking does not. Set the minimum delay to \qty{0.1}{s}, so that the echo of the tap does not stop it. Measure the height of the table top above the floor.

::: figure fig:msr-lab-setup {fig=s14-01-lab-setup width=0.9}
The set-up of the lab (not to scale). A tap of the ruler pushes the ball off the edge of the table. The phone on the floor runs the acoustic stopwatch, which starts at the tap and stops when the ball hits the floor. The person times the same fall by hand with a second phone.
:::

*Steps.*

1. Before you start, write down your prediction: how large will the range of the hand times be, and how large the range of the acoustic times?
2. Acoustic times. Tap the ball off the edge with the ruler, with a short sharp tap. Read the time on the screen and write it down to a thousandth of a second. Catch the ball, put it back at the same place and repeat, until you have 20 times.
3. Hand times. Your partner taps the ball off the edge. You start the phone stopwatch at the tap and stop it when the ball hits the floor. Do not look at the screen until you stop the watch. Write down 20 times to a hundredth of a second.
4. Draw a histogram of each set: count how many times fall in each bin of \qty{0.02}{s} for the hand times, and of \qty{0.002}{s} for the acoustic times.
5. Find the mean, the range and the uncertainty of each set, as in @sec:msr-how-sure.

::: safety
Work on a floor that is clear of bags, cables and toys, and keep other people and pets away from the place where the ball lands. Tap the ball gently along the table, not toward a person or a window. Use a small light ball, not a stone or a metal ball. Do not stand or kneel on the table or on a chair to change the height. Pick up the ball after each fall, so that nobody steps on it and slips.
:::
:::

## Results

The readings in this section are simulated: a computer made them to show what a lab of this kind gives, from a fall of \qty{0.76}{m}. Your own readings will differ. @fig:msr-lab-histogram shows the two histograms.

::: figure fig:msr-lab-histogram {fig=s14-01-lab-histogram width=1}
Histograms of 20 hand times and 20 acoustic times of the same fall from a table (simulated readings). (a) The hand times spread over \qty{0.17}{s}. (b) The acoustic times, on the same time axis, fall in a narrow spike, \qty{0.014}{s} wide. The vertical line in each panel is the mean.
:::

The 20 hand times go from \qty{0.31}{s} to \qty{0.48}{s}, and their sum is \qty{7.96}{s}. The mean is $\qty{7.96}{s} / 20 = \qty{0.398}{s}$, and the range is $\qty{0.48}{s} - \qty{0.31}{s} = \qty{0.17}{s}$. Half the range, \qty{0.085}{s}, rounds to \qty{0.09}{s}, so the hand result is
$$ t_\text{hand} = \qty{0.40}{s} \pm \qty{0.09}{s}. $$
The 20 acoustic times go from \qty{0.386}{s} to \qty{0.400}{s}, and their sum is \qty{7.867}{s}. The mean is $\qty{7.867}{s} / 20 = \qty{0.393}{s}$, and the range is \qty{0.014}{s}. Half the range is \qty{0.007}{s}, so the acoustic result is
$$ t_\text{acoustic} = \qty{0.393}{s} \pm \qty{0.007}{s}. $$

## What the lab shows

The two results agree: the interval of the acoustic result, from \qty{0.386}{s} to \qty{0.400}{s}, lies inside the interval of the hand result, from \qty{0.31}{s} to \qty{0.49}{s}. So the hand times are accurate on average. Your hand is late at the start and late at the finish, and the two delays mostly cancel in the difference. They do not cancel exactly, and the part that is left changes from one try to the next. That part is the spread of the hand times.

The hand times are much less precise. Their uncertainty is more than ten times that of the acoustic times. The screen of the phone shows hundredths of a second, but a time by hand is sure only to about a tenth of a second. That is the answer to the question of the chapter. For a short event of less than a second, a hand time has one or two significant figures that you can trust. The same \qty{0.1}{s} applies to a longer event, such as the 100 m run of @sec:msr-how-sure, where it is a smaller part of the time.

The spread of the hand times is of the same size as a reaction time. In the final in Berlin, the sensors in the blocks measured the reaction times of the eight runners [@graubner2011]. They were between \qty{0.119}{s} and \qty{0.165}{s}, with a mean of \qty{0.139}{s}. These are trained sprinters who wait for one sound. Your reaction to the tap and to the hit on the floor is slower, and it changes by a few hundredths of a second from one try to the next. This is why races are timed by machines. Hand times could hardly separate Powell and Bailey in Berlin, at \qty{9.84}{s} and \qty{9.93}{s}. Bailey and Thompson both had \qty{9.93}{s}, and the camera at the finish put Bailey fourth and Thompson fifth.

For your own report, give the height of the table, your two results with their uncertainties, the two histograms and one sentence that answers the question. If your acoustic times spread more than \qty{0.01}{s}, look at the threshold: a tap that is too soft can start the stopwatch late.
