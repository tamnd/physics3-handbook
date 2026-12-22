---
title: Readings that scatter
---

A hand timing of one swing has two clicks, one at the start and one at the stop. Each click comes a little after or before the moment you meant: your eye must see the phone pass the mark, and your thumb must move. The delay is about 0.2 s, and it changes by a few hundredths of a second from click to click. The delay at the start and the delay at the stop cancel on average, but their differences do not. So each timing is the period plus the difference of two click errors. The swing adds its own part, since the phone is never at exactly the same place when you start. And a timing read from the display is rounded to 0.01 s.

These are the causes of scatter, and in a hand timing the clicks dominate. With a scatter of 0.05 s for each click, the difference of two independent clicks scatters by $\sqrt{2} \times 0.05 = 0.07$ s (@eq:msr-u-difference). That is seven times the resolution of the stopwatch.

## The conditions of a repetition

The scatter you see depends on what you hold fixed. The VIM names two sets of conditions [@jcgm2012vim]. A **repeatability condition** keeps the same procedure, the same operator, the same measuring system, the same operating conditions and the same place, and repeats the measurement on the same object over a short time. Twenty timings by you, with one stopwatch, of one pendulum, in five minutes, are made under repeatability conditions. Their spread shows the part of the error that changes from timing to timing.

A **reproducibility condition** lets some of these change: other operators, other stopwatches, other places, other days. The VIM asks you to say which ones changed. Twenty timings by three friends, each with their own phone as a stopwatch, are made under reproducibility conditions. Each friend has a reaction delay of their own, and some start late more often than they stop late. That bias is the same in all of one friend's timings, so it does not show in their spread, but it shifts their mean.

@fig:rep-conditions shows the two cases. Under repeatability conditions the readings scatter about one centre. Under reproducibility conditions each operator has a centre of their own, and the spread of all the readings is wider than the spread of any one operator. This is the first warning of this chapter: an error that stayed the same through every repetition is invisible in the spread.

::: figure fig:rep-conditions {fig=f2-03-conditions width=1}
Simulated timings of one swing under two sets of conditions. (a) Repeatability: twenty timings by one operator with one stopwatch, as a dot plot about one centre. (b) Reproducibility: twenty timings by each of three operators with their own stopwatches, one row for each operator; the centres of the rows differ by up to 0.04 s. (c) The histogram of 200 timings by the operator of panel (a), in bins 0.02 s wide, with the twenty timings of panel (a) as dots below it.
:::

## Dot plots and histograms

A few readings are best shown as a dot plot: one dot for each reading on a line, with dots of equal value stacked. You see at once the centre, the spread and any reading far from the rest. Panel (a) of @fig:rep-conditions is a dot plot of twenty timings.

With hundreds of readings the dots crowd together, and a histogram is clearer. Divide the line into bins of equal width, count the readings in each bin, and draw a bar of that height. The shape depends on the width of the bins: too narrow leaves most bins with zero or one reading, too wide puts almost every reading in one bin. A width of about a quarter of the spread, as in panel (c), shows the shape. The plot hints at a bell, which Chapter 4 names.

Before you compute anything from a set of readings, plot them in the order you took them, as well as in a dot plot. A drift, a jump after a change of the apparatus, or a reading typed wrong shows up in the plot of the order and may hide in a mean. @sec:rep-cavendish finds a jump and a misprint in Cavendish's data.
