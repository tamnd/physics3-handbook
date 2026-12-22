---
title: "Lab: a marble off a table"
---

This lab answers the question of the chapter with a measurement. A marble rolls down a short ramp, along the table and off its edge. You measure its launch speed from a video, predict the landing point with @eq:tdm-range, and test the prediction on carbon paper. As in Galileo's folio, you change the start height on the ramp.

The marble leaves the edge horizontally at the speed $v$. Its centre is one radius above the table top at the start of the fall and one radius above the floor at the end. So the centre falls the height $H$ of the table top above the floor, and the predicted range is
$$ R = v \sqrt{\frac{2H}{g}} . $$
This holds for a horizontal launch, with the air left out, onto a level floor.

## The lab

::: lab lab:tdm-table-launch (Where a marble off a table lands) {kind=home kit=phone}
*Goal.* Measure the launch speed of a marble with Tracker for four heights of the start on a ramp, predict each landing distance with @eq:tdm-range, and compare the prediction with the measured landing distance.

*Kit.* A marble. A ruler with a groove, or two rulers taped side by side, as a track. Books to raise one end of the track. A table with a straight edge. A phone that films at 60 frames per second, on a stack of books. A computer with Tracker. A tape measure. A sheet of white paper, a sheet of carbon paper and tape, or chalk on the marble. A thread with a small weight, such as a key, as a plumb line.

*Set-up.* @fig:tdm-lab-setup shows the set-up. Raise one end of the track on books and let its lower end rest on the table, about \qty{20}{cm} from the edge, so that the marble rolls the last part on the flat table. Mark start points on the track at the heights $h$ = 2, 4, 6 and 8 cm above the table. Put a second ruler on the table along the path of the marble, near the edge, for the scale of the video. Set the phone beside the table, level with the top, so that it films the last \qty{15}{cm} of the path from the side. Measure the height $H$ of the table top above the floor. Hang the plumb line from the edge, where the marble leaves it, and mark the point below it on the floor. Tape the white paper to the floor in front of this point, with the carbon paper on top.

::: figure fig:tdm-lab-setup {fig=s14-05-lab-setup width=1}
The set-up of the lab (not to scale). The marble starts at the height $h$ on the track, rolls onto the table and leaves the edge horizontally. The phone films the last part of the path beside a ruler. The marble falls the height $H$ and marks the paper on the floor at the range $R$ from the point below the edge.
:::

*Steps.*

1. Before you start, write down your prediction: if the marble lands \qty{20}{cm} from the point below the edge when it starts at \qty{2}{cm}, where does it land when it starts at \qty{8}{cm}?
2. Start the video. Let the marble go from rest at the lowest mark, with no push.
3. Catch the marble after it lands, and number its mark on the paper.
4. Do three runs from each of the four marks.
5. In Tracker, set the scale with the ruler on the table. Mark the marble in each frame of its last \qty{10}{cm} on the table, and read its speed from the slope of the graph of $x$ against $t$, to \qty{0.01}{m/s}.
6. Measure the range of each run from the point below the edge to the middle of the mark, to \qty{1}{mm}.
7. For each start height, find the mean and half the range of the three speeds, and the same for the three landing distances. Use the largest half range of each kind as its uncertainty, as in the lab of Chapter 3.
8. Find the predicted range $R = v\sqrt{2H/g}$ from each mean speed. Its uncertainty is the uncertainty of the speed times $\sqrt{2H/g}$.
9. Plot the predicted and the measured ranges against the start height $h$, with error bars.

::: safety
The marble lands on the floor beside the table. Keep the floor clear, and catch or pick up the marble after each run, so that nobody steps on it and slips. Keep the marble away from small children, who can swallow it.
:::
:::

## Results

The readings in this section are simulated: a computer made them to show what a lab of this kind gives. It used a table \qty{0.762}{m} high and true launch speeds of 0.53, 0.75, 0.92 and \qty{1.06}{m/s}. The speed scatters by about \qty{0.01}{m/s} from run to run and in each Tracker reading, and each landing mark by about \qty{3}{mm}.

The fall time of the centre of the marble is $\sqrt{2 \times \qty{0.762}{m} / \const{g}} = \qty{0.394}{s}$, the same for each run.

| start height $h$ (cm) | 2.0 | 4.0 | 6.0 | 8.0 |
| --- | --- | --- | --- | --- |
| speeds (m/s) | 0.53, 0.52, 0.53 | 0.76, 0.72, 0.75 | 0.93, 0.94, 0.92 | 1.04, 1.07, 1.08 |
| mean speed $v$ (m/s) | 0.527 | 0.743 | 0.930 | 1.063 |
| half range of $v$ (m/s) | 0.005 | 0.020 | 0.010 | 0.020 |
| predicted $R$ (cm) | 20.76 | 29.30 | 36.66 | 41.91 |
| ranges (cm) | 21.6, 20.2, 21.3 | 28.7, 29.3, 29.2 | 36.5, 36.4, 35.9 | 41.7, 41.8, 41.9 |
| mean measured $R$ (cm) | 21.03 | 29.07 | 36.27 | 41.80 |
| half range of $R$ (cm) | 0.70 | 0.30 | 0.30 | 0.10 |

The largest half range of the speeds is \qty{0.020}{m/s}, so each predicted range has the uncertainty $\qty{0.020}{m/s} \times \qty{0.3941}{s} = \qty{0.79}{cm}$. The largest half range of the landing distances is \qty{0.70}{cm}, and this is the uncertainty of each measured range. An error of \qty{2}{mm} in $H$ changes the fall time by about 0.1 percent. @fig:tdm-lab-graph plots the two sets of ranges.

::: figure fig:tdm-lab-graph {fig=s14-05-lab-graph width=1}
The range of a marble launched horizontally from a table \qty{0.762}{m} high against the start height on the ramp. The readings are simulated, with a scatter of about \qty{0.01}{m/s} in the speeds and about \qty{3}{mm} in the landing marks. Open circles: predicted from the measured speed, with error bars of \qty{0.79}{cm}. Dots: measured, with error bars of \qty{0.70}{cm}, drawn a little to the right.
:::

## What the lab shows

The measured minus the predicted range is $+0.27$, $-0.23$, $-0.39$ and $-0.11$ cm for the four start heights. Each difference is smaller than the sum of the two uncertainties, \qty{1.5}{cm}, so at each height the measurement agrees with the prediction. For a horizontal launch onto a level floor, with the air left out, the rule $R = v\sqrt{2H/g}$ predicts where the marble lands to better than \qty{1}{cm} in \qty{20}{cm} to \qty{42}{cm}.

The table shows Galileo's result as well. From the lowest start to the highest, the start height grows four times, and the mean speed and the range both grow about two times: $\qty{1.063}{m/s} / \qty{0.527}{m/s} = 2.02$, and $\qty{41.80}{cm} / \qty{21.03}{cm} = 1.99$. The speed grows as $\sqrt{h}$, as in @sec:tdm-horizontal-launch, and the range follows the speed.

Three effects can push all the ranges the same way. They are systematic errors, and more runs do not remove them. If the edge of the table is rounded, the marble can leave it moving a little down, and it lands short. If you measure from the leg of the table, not from the point below the edge, every range is off by the same distance. If the marble slows down on the table, a speed measured far from the edge is too large. So measure the speed in the last \qty{10}{cm}, and measure the range from the mark of the plumb line.

::: check chk:tdm-table-lab
1. Why is the fall time the same for all twelve runs?
2. A marble leaves the table of the lab at \qty{0.80}{m/s}. Predict its range.
3. A student measures every range from the leg of the table, \qty{4}{cm} back from the edge. How does this change the measured ranges?
:::
