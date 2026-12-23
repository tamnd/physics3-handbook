---
title: How sure is a measurement?
---

No measurement is exact. A ruler has marks only every millimetre, a hand on a stopwatch button is late, and a runner does not run the same race twice. So a result in physics has three parts: a number, a unit and a statement of how sure the number is. This section shows how to get the third part.

## Reading a scale

@fig:msr-scale-reading shows the end of a pencil on a ruler with marks every millimetre. The smallest division of the scale is \qty{1}{mm}. The end of the pencil is past the 147 mm mark but short of the 148 mm mark, near the middle, so you read \qty{147.5}{mm}. You cannot read much better than half a division, so the reading is sure only to about \qty{0.5}{mm}. You write the result as
$$ \qty{147.5}{mm} \pm \qty{0.5}{mm}. $$
The sign $\pm$ reads "plus or minus", and it says that the length is probably between \qty{147.0}{mm} and \qty{148.0}{mm}. The \qty{0.5}{mm} is the **uncertainty** of the reading: the amount by which the true value can differ from the number that you give.

::: figure fig:msr-scale-reading {fig=s14-01-scale-reading width=0.9 interactive=msr-scale-reading}
The end of a pencil on a ruler with marks every millimetre. The end lies near the middle between the 147 mm and 148 mm marks, so the reading is \qty{147.5}{mm}, uncertain by half a division. The shaded band is the range of lengths that agree with the reading. On the site you can move the pencil and read the ruler yourself.
:::

The end at zero needs a reading too. If the other end of the pencil is not exactly at the zero mark, the length has the uncertainty of both readings. A digital scale has the same limit: a screen that shows 0.01 s cannot tell 1.234 s from 1.236 s. For a phone stopwatch the screen is not the main limit, as the next part shows.

## Repeated readings

When you time a runner by hand, you press the button a little after the start and a little after the finish. The delay is your reaction time, and it changes from one try to the next. So twenty people who time the same run get twenty different times. @fig:msr-dot-plot shows twenty such times of one run of \qty{100}{m}, as dots on a time axis.

::: figure fig:msr-dot-plot {fig=s14-01-dot-plot width=0.9 interactive=msr-spread}
A dot plot of 20 hand times of the same 100 m run, from 20 phone stopwatches (simulated readings). Each dot is one time; dots with the same value stack. The line marks the mean, \qty{14.375}{s}, and the bracket marks the range, from \qty{14.27}{s} to \qty{14.52}{s}. On the site a slider sets how many simulated times are shown, from 1 to 40.
:::

From a set of repeated readings you get two numbers:

- The *mean* is the sum of the readings divided by the number of readings. It is the best value of the quantity. For the times of @fig:msr-dot-plot the sum is \qty{287.50}{s}, so the mean is $\qty{287.50}{s} / 20 = \qty{14.375}{s}$.
- The *range* is the largest reading minus the smallest. Here it is $\qty{14.52}{s} - \qty{14.27}{s} = \qty{0.25}{s}$.

For a small set of readings, from about 5 to 20, this book takes half the range as the uncertainty of the mean. The rule holds only if each reading is a true try at the same measurement. A reading with a known mistake, such as a missed start, does not belong in the set. Write it down, say why you leave it out, and measure again. Later volumes use a better rule, the standard deviation, for large sets.

Round the uncertainty to one significant figure, and round the mean to the same decimal place. For the times of @fig:msr-dot-plot half the range is \qty{0.125}{s}, which rounds to \qty{0.1}{s}, and the result is
$$ t = \qty{14.4}{s} \pm \qty{0.1}{s}. $$
This answers the question of the Predict box for these times. Of the four digits on the screen, 14.37, the 1 and the 4 are sure, and the 3 is uncertain by about one. The 7 tells you nothing about the runner.

::: example ex:msr-five-readings (Five times of a rolling ball)
A ball rolls down a ramp, and you time it five times with a phone stopwatch. The readings are \qty{1.52}{s}, \qty{1.47}{s}, \qty{1.61}{s}, \qty{1.55}{s} and \qty{1.50}{s}. Find the mean, the range and the uncertainty, and write the result.

The mean is
$$ \frac{\qty{1.52}{s} + \qty{1.47}{s} + \qty{1.61}{s} + \qty{1.55}{s} + \qty{1.50}{s}}{5} = \qty{1.53}{s}. $$
The largest reading is \qty{1.61}{s} and the smallest is \qty{1.47}{s}, so the range is $\qty{1.61}{s} - \qty{1.47}{s} = \qty{0.14}{s}$. Half of it is $\qty{0.14}{s} / 2 = \qty{0.07}{s}$, which already has one significant figure. The mean has its last digit in the same place, so the result is $\qty{1.53}{s} \pm \qty{0.07}{s}$.

Check: the mean is between the smallest and the largest reading, as every mean must be, and the uncertainty is less than the range.
:::

## Precision and accuracy

Two words describe a set of measurements, and they are easy to mix up. **Precision** tells how close the repeated readings are to each other, so a small range means a high precision. **Accuracy** tells how close the readings are to the true value. @fig:msr-targets shows the difference with shots at a target: the centre is the true value.

::: figure fig:msr-targets {fig=s14-01-targets width=1}
Precision and accuracy as shots at a target, whose centre is the true value. (a) Precise and accurate: the shots are close together and around the centre. (b) Precise but not accurate: the shots are close together, away from the centre. (c) Accurate but not precise: the shots are spread out, around the centre. (d) Neither precise nor accurate.
:::

Can times that agree well with each other still be wrong? They can, because a set can be precise but not accurate. Suppose that you time a race from the finish line, and you start the stopwatch when you hear the start signal \qty{100}{m} away. Sound needs about \qty{0.3}{s} to travel \qty{100}{m}, so every time is about \qty{0.3}{s} too short. The times can agree well with each other, yet all of them are wrong in the same direction. Repeating the measurement does not show this kind of error, because every reading has it. You find it only by comparing with a better method; the lab of @sec:msr-stopwatch-lab compares hand timing with the acoustic stopwatch of the phone.

## Significant figures

A result must not show more digits than the measurement allows. The *significant figures* of a number are the digits that you trust, and the first digit that is uncertain. You count them from the first digit that is not zero. So \qty{1.53}{s} has three significant figures, \qty{0.0072}{m} has two, and \qty{2.50}{m} has three. The final zero of \qty{2.50}{m} says that the length is known to a centimetre.

A calculator gives many digits, and most of them are not true, @fig:msr-sig-figs. Two simple rules give the number of digits to keep:

- When you multiply or divide, keep as many significant figures as the input with the fewest.
- When you add or subtract, keep as many decimal places as the input with the fewest.

These rules are rough, and an uncertainty, as above, is the better guide when you have one. S23 gives the full rules for uncertainties in a calculation.

::: figure fig:msr-sig-figs {fig=s14-01-sig-figs width=0.85}
The speed of the ball of @ex:msr-speed-figures: ten digits on a calculator, and three significant figures in the result to give. The digits after the third are not true: they come from the division, not from the measurement.
:::

::: example ex:msr-speed-figures (A speed with the right digits)
The ramp of @ex:msr-five-readings is \qty{2.50}{m} long, and the ball rolls its full length in the mean time of \qty{1.53}{s}. Find its average speed with the right number of significant figures.

The average speed is the distance divided by the time:
$$ \frac{\qty{2.50}{m}}{\qty{1.53}{s}} = \qty{1.63}{m/s}. $$
The calculator shows 1.633986928. Both inputs have three significant figures, so the result keeps three, \qty{1.63}{m/s}.

Check: the time is uncertain by \qty{0.07}{s} in \qty{1.53}{s}, about 5 percent, so the speed is uncertain by about 5 percent too, or \qty{0.07}{m/s}. The third figure of \qty{1.63}{m/s} is already uncertain, so three figures are not too few, and a fourth would be too many.
:::

::: check chk:msr-how-sure
1. A ruler has marks every millimetre. What is the uncertainty of one reading on it?
2. Four times of the same fall are \qty{0.61}{s}, \qty{0.55}{s}, \qty{0.58}{s} and \qty{0.63}{s}. Write the result with its uncertainty.
3. How many significant figures do \qty{0.050}{m} and \qty{4.20e3}{m} have?
4. A friend's stopwatch is always \qty{0.3}{s} slow. Are her times precise, accurate, both or neither?
:::
