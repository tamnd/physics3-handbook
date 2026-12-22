---
title: "Lab: a toy car on video"
---

In this lab you measure the velocity of a toy car from a video. A phone films the car as it rolls past a metre stick. The free program Tracker, of the Open Source Physics project, shows the video frame by frame, and you click on the car in each frame that you choose. Tracker turns each click into a position and a time. A straight line through the points gives the velocity as its slope, and the spread of the points about the line gives the uncertainty of the velocity.

## The lab

::: lab lab:vel-toy-car (The velocity of a toy car from a video) {kind=home kit=phone}
*Goal.* Film a toy car that moves at a steady speed, find its position at eleven times in Tracker, and find its velocity with an uncertainty from the slope of the position-time graph.

*Kit.* A toy car that runs on a battery at a steady speed, or a toy car with free wheels that you push gently. A phone or a tablet that films at 30 or 60 frames per second, on a stack of books or a small tripod. A metre stick. Masking tape. A computer with Tracker. A smooth floor with at least \qty{2}{m} of free space.

*Set-up.* @fig:vel-lab-setup shows the set-up. Tape the metre stick to the floor, and mark with tape a straight line beside it, along which the car will roll. Put the phone on the books about \qty{1.5}{m} from the line, at the height of the car, so that it looks at right angles to the line. Check on the screen that the whole metre stick is in the picture. The stick must lie at the same distance from the phone as the car, because a nearer object looks larger in the video.

::: figure fig:vel-lab-setup {fig=s14-02-lab-setup width=1}
The set-up of the lab, seen from above (not to scale). The car rolls along a taped line beside a metre stick on the floor. A phone on a stack of books films the car at right angles to its path.
:::

*Steps.*

1. Before you start, write down your prediction: what will the position-time graph look like, and about how fast will the car move?
2. Start the video. Start the car about \qty{0.5}{m} before the picture, so that it has its steady speed when it comes in. Stop the video after the car has left the picture. Film three runs.
3. Open the best video in Tracker. Set the step size so that Tracker shows every sixth frame: at 30 frames per second, this gives one frame each \qty{0.2}{s}.
4. Set the scale with the calibration stick of Tracker: drag its two ends to the two ends of the metre stick, and give its length as \qty{1.000}{m}. Put the origin of the axes at the zero of the metre stick, with the $x$ axis along the stick and its positive direction the way the car moves (@fig:vel-tracker-screen).
5. Make a point mass track. In each frame, shift-click on the front of the car, at the same place each time. Tracker gives a table of $t$ and $x$. Give each position an uncertainty of \qty{0.01}{m}, the size by which your clicks can miss the front of a blurred car.
6. Draw the position-time graph with error bars, on paper or in the data tool of Tracker. Draw a straight line through the error bars, or fit a trend line, and find its slope.
7. Draw the steepest line and the least steep line that still pass through all the error bars, and find their slopes. Half their difference is the uncertainty of the velocity.

::: figure fig:vel-tracker-screen {fig=s14-02-tracker-screen width=1}
A sketch of the Tracker screen. The video shows the car beside the metre stick. The calibration stick lies along the metre stick and gives the scale, and the axes put the origin at the zero of the stick, with $x$ to the right. The marks show the front of the car in each sixth frame, and the table beside the video lists $t$ and $x$.
:::

::: safety
Work on a floor with space around it, away from stairs, doors and places where people walk. Keep cables of the phone and the computer off the path. Do not lie on the floor across a doorway to film. Pick up the car after each run, so that nobody trips on it or steps on it.
:::
:::

## Results

The readings in this section are simulated: a computer made them to show what a lab of this kind gives. It used a car at a true velocity of \qty{0.36}{m/s} and clicks that scatter by about \qty{0.005}{m}. Your own readings will differ. The table gives the eleven positions, one each \qty{0.2}{s}, and @fig:vel-lab-graph plots them.

| $t$ (s) | 0 | 0.2 | 0.4 | 0.6 | 0.8 | 1.0 | 1.2 | 1.4 | 1.6 | 1.8 | 2.0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $x$ (m) | 0.146 | 0.223 | 0.294 | 0.366 | 0.440 | 0.513 | 0.583 | 0.655 | 0.720 | 0.801 | 0.868 |

::: figure fig:vel-lab-graph {fig=s14-02-lab-graph width=1}
The position of the toy car against the time, from the video (simulated readings, from a true velocity of \qty{0.36}{m/s} with clicks that scatter by about \qty{0.005}{m}). (a) The whole run. The error bars show the uncertainty of \qty{0.01}{m}, and the solid line is the trend line, with a slope of \qty{0.360}{m/s}. (b) The end of the run at a larger scale. The two dashed lines are the steepest and the least steep lines through all the error bars.
:::

@fig:vel-lab-graph shows the points. They lie on a straight line, so the car moved at a steady velocity, and the slope of the line is that velocity. The trend line has a slope of \qty{0.360}{m/s} and passes through \qty{0.150}{m} at $t = 0$. Each point lies within \qty{0.006}{m} of it.

The steepest line through all the error bars touches the bottom of the bar at \qty{0.2}{s}, at \qty{0.213}{m}, and the top of the bar at \qty{1.6}{s}, at \qty{0.730}{m}. Its slope is $\qty{0.517}{m} / \qty{1.4}{s} = \qty{0.369}{m/s}$. The least steep line touches the top of the bar at \qty{0}{s}, at \qty{0.156}{m}, and the bottom of the bar at \qty{1.8}{s}, at \qty{0.791}{m}. Its slope is $\qty{0.635}{m} / \qty{1.8}{s} = \qty{0.353}{m/s}$. Half the difference of the slopes is \qty{0.008}{m/s}, so the result is
$$ v = \qty{0.360}{m/s} \pm \qty{0.008}{m/s}. $$

## What the lab shows

The velocity of the car is the slope of its position-time graph, and a graph of many points gives it more surely than two points do. The interval of the result, from \qty{0.352}{m/s} to \qty{0.368}{m/s}, contains the true value of the simulation, \qty{0.36}{m/s}. The uncertainty is about 2 percent of the velocity.

The straight line is a test of the steady speed. If the car had slowed down, the points would lie on a curve that gets flatter, and the slope of the tangent would change from point to point, as in @sec:vel-instantaneous. A car with free wheels that you push slows down a little over a metre; look for this curve in your own graph. Chapter 6 measures how fast a cart that coasts slows down.

The scale is a source of error that the spread of the points does not show. If the metre stick lies nearer the phone than the path of the car, it looks larger, and every position comes out too small by the same factor. The points still lie on a straight line, but its slope is wrong. Put the stick beside the path, at the same distance from the phone. For your report, give the frame rate, your table, the graph with its three lines and your velocity with its uncertainty.
