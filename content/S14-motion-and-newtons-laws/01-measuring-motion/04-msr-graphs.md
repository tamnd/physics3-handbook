---
title: Data on a graph
---

A table of numbers hides its pattern, and a graph shows it at once. This book draws every set of data as a graph, with the same rules each time.

## Axes, scales and error bars

Put the quantity that you choose, often the time, on the horizontal axis, and the quantity that you measure on the vertical axis. Write the name or the symbol of each quantity at its axis, with its unit in brackets, as $t$ (s). Choose a scale with steps of 1, 2 or 5 times a power of ten, so that you can read the points easily, and let the data fill most of the graph.

Each measured point has an uncertainty. Draw it as an *error bar*: a short line from the value minus the uncertainty to the value plus the uncertainty. A point whose bar is long is less sure than a point whose bar is short. A line through the data agrees with a point if it passes through its error bar.

## A line through the points

A toy car rolls along the floor, and a friend marks its position every second with chalk. The position $x$ is measured from the start line with a tape measure, to \qty{0.05}{m}. @fig:msr-car-line shows the four points with their error bars. They lie close to a straight line.

::: figure fig:msr-car-line {fig=s14-01-car-line width=0.9}
The position of a toy car against the time, measured every second (made-up readings for this example). The error bars show the uncertainty of \qty{0.05}{m}. The straight line passes through all four error bars. The two hollow points on the line, at \qty{0.5}{s} and \qty{4.5}{s}, are used to find the slope.
:::

Draw the line with a ruler so that it passes through as many error bars as it can, with about as many points above it as below. This is a line *by eye*. A spreadsheet or a graphing calculator can draw the line for you: it is called a *trend line*, and it gives the slope and the intercept as numbers. The two ways give nearly the same line when the data are good.

The slope of a line is its rise divided by its run. On a graph of position against time, the rise is a distance and the run is a time, so the slope is a distance in each unit of time: a speed. The slope of a graph is a rate, the change of the vertical quantity for each unit of the horizontal quantity. Chapter 2 uses this idea for velocity, and Chapter 3 for acceleration.

::: example ex:msr-slope (The slope through four points)
Find the speed of the toy car of @fig:msr-car-line from the slope of the line.

Take two points on the line, not two of the data points, and take them far apart. The line passes through \qty{0.30}{m} at \qty{0.5}{s} and through \qty{2.30}{m} at \qty{4.5}{s}. The rise is $\qty{2.30}{m} - \qty{0.30}{m} = \qty{2.00}{m}$, and the run is $\qty{4.5}{s} - \qty{0.5}{s} = \qty{4.0}{s}$. So the slope is
$$ \frac{\qty{2.00}{m}}{\qty{4.0}{s}} = \qty{0.50}{m/s}. $$
The car moves at about \qty{0.50}{m/s}. A trend line through the four points gives a slope of \qty{0.500}{m/s}, which agrees.

Check: in each second of the data the car moved about half a metre, from \qty{0.55}{m} to \qty{1.02}{m}, to \qty{1.58}{m} and to \qty{2.03}{m}. The line does not pass through the origin: at $t = 0$ it is at about \qty{0.05}{m}. This is the size of one error bar, so the car may have been on the start line at $t = 0$.
:::

## The point that misses

Sometimes one point is far from the line through the others. In @fig:msr-outlier the point at \qty{3.0}{s} is \qty{0.3}{m} above the line, six times its error bar. Something went wrong with this point: the chalk mark was in the wrong place, or the tape measure was read wrong.

::: figure fig:msr-outlier {fig=s14-01-outlier width=0.9}
A second run of the toy car of @fig:msr-car-line (made-up readings). The point at \qty{3.0}{s} is far above the line through the other three. The hollow point is the position measured again from a new chalk mark, which is on the line.
:::

Do not erase a point because it does not fit. First look for the cause, and if you can, measure again. In @fig:msr-outlier a new chalk mark at \qty{3.0}{s} gives a point on the line. Then you can leave out the old point, and say in your report that you left it out and why. A point that misses the line for no reason you can find stays on the graph. It may be the first sign of something new.

## A race on a graph

@fig:msr-bolt-splits shows real data, the position of Bolt against the time in the final in Berlin [@graubner2011]. Laser instruments measured the time at each 10 m mark, with an uncertainty of \qty{0.02}{s}. The first point is at the reaction time, \qty{0.146}{s} after the gun, when Bolt left the blocks.

::: figure fig:msr-bolt-splits {fig=s14-01-bolt-splits width=0.9}
The position of Usain Bolt against the time from the gun in the 100 m final in Berlin in 2009, from the 10 m split times of Graubner and Nixdorf (2011). The first point is the push from the blocks, at the reaction time. The error bars of \qty{0.02}{s} are smaller than the dots. The two slopes show the average speed from 0 to 10 m and from 60 to 80 m.
:::

The graph is curved at the start, where Bolt speeds up, and nearly straight after about 50 m. Its slope gives the average speed between two marks. From the start to 10 m, the slope is $\qty{10}{m} / (\qty{1.88}{s} - \qty{0.146}{s}) = \qty{5.77}{m/s}$. From 60 m to 80 m it is $\qty{20}{m} / (\qty{7.92}{s} - \qty{6.29}{s}) = \qty{12.27}{m/s}$, more than twice as large. Chapter 2 reads graphs of this kind in detail.

::: check chk:msr-graphs
1. What is the slope of a graph of position against time, and what is its unit if the position is in metres and the time in seconds?
2. A line passes through \qty{1.0}{m} at \qty{2.0}{s} and through \qty{4.0}{m} at \qty{8.0}{s}. Find its slope.
3. A point is far from the line through the others. What do you do first?
:::
