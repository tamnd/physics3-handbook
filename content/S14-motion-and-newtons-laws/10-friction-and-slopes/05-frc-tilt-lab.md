---
title: "Lab: when does it slide?"
---

In @sec:frc-on-a-slope, @eq:frc-slip said that a body at rest on a slope starts to slide when the ratio $h/d$ of the slope reaches $\mu_s$. This lab uses that rule to measure $\mu_s$ at home with a board, a book and a ruler. You tilt the board slowly and read $h$ and $d$ at the moment when the book slips. Three surfaces give three coefficients, and a load of twice the mass tests your answer to the Predict of the chapter opening.

## The lab

::: lab lab:frc-tilt-board (A book on a tilted board) {kind=home kit=kitchen}
*Goal.* Measure the coefficient of static friction $\mu_s$ between a book cover and three surfaces, with its uncertainty. Test whether a load of twice the mass slips at a different tilt.

*Kit.* A stiff, flat board about \qty{1}{m} long, such as a shelf. A hardback book, and a second book of the same kind. A ruler and a tape measure. A sheet of paper and a cotton tea towel, with tape to fix them flat on the board. A heavy book to stop the foot of the board. A notebook and a pen. A phone in a case can take the place of the book.

*Set-up.* @fig:frc-lab-setup shows the set-up. Lay the board on a level table, with its foot against the heavy book. Measure the length $L$ of the board along its lower face. Put the book on the board near its middle, with its spine down the slope.

::: figure fig:frc-lab-setup {fig=s14-10-lab-setup width=0.9}
The set-up of the lab. The arrow shows where you lift the upper end of the board, slowly. At the slip, the upright ruler gives the height $h$ of the lower face of the board. A tape measure on the table gives the base $d$.
:::

*Steps.*

1. Before you start, write down your prediction. On which surface will the book slip at the smallest tilt? Will two books slip at a smaller tilt than one book?
2. Lift the upper end of the board slowly, about a centimetre each second, and watch the book.
3. When the book starts to slide, stop and hold the board still. Read the height $h$ at the upper end, and the base $d$ from the foot to the point under the upper end.
4. Check the two readings: $h^2 + d^2$ must be close to $L^2$ (@sec:frc-slope-parts). If it is not, read them again.
5. Put the book back at the same place, and wait about \qty{10}{s} before each new tilt. Do five slips in all.
6. Tape the paper flat on the board, and do five slips. Then do the same with the tea towel.
7. Take off the paper and the towel. Tape the two books together, one on the other, and do five slips on the bare wood.
8. For each slip, find $h/d$. For each set of five, find the mean, the range and the uncertainty, as in @sec:msr-how-sure.

::: safety
Tilt the board slowly, over a soft surface such as a rug or a cushion. Be ready to catch the book or the phone before it falls off the lower end. Keep your fingers away from the foot of the board, where it can pinch them against the stop.
:::
:::

Write the prediction first, before the first slip. In classes where students wrote a prediction before each short experiment on force and motion, they learned more than in usual lectures [@sokoloff1997].

## Results

The readings in this section are simulated: a computer made them to show what this lab gives. It took a board of \qty{1.000}{m}. For a book cover it took coefficients of 0.35 on wood, 0.45 on paper and 0.60 on cloth, typical values for these surfaces. From slip to slip it changed the coefficient by about 0.015, as a real surface changes from place to place. It added a scatter of about \qty{2}{mm} to each reading of $h$ and of $d$. Your own readings will differ.

The first table gives the five slips on bare wood. Each pair of readings passes the check of step 4: $\sqrt{h^2 + d^2}$ lies between \qty{0.997}{m} and \qty{1.000}{m}.

| slip | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| $h$ (m) | 0.310 | 0.318 | 0.339 | 0.333 | 0.329 |
| $d$ (m) | 0.951 | 0.946 | 0.940 | 0.940 | 0.943 |
| $h/d$ | 0.326 | 0.336 | 0.361 | 0.354 | 0.349 |

The five ratios on wood are not equal. Which of them is $\mu_s$? No single one: the mean of the five is the best value, and half their range gives its uncertainty, @ex:frc-lab-mu.

The second table gives the ratio $h/d$ of all four sets, with the mean and the result of each set, and @fig:frc-lab-slips plots them.

| set | slip 1 | slip 2 | slip 3 | slip 4 | slip 5 | mean | $\mu_s$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| wood | 0.326 | 0.336 | 0.361 | 0.354 | 0.349 | 0.345 | $0.35 \pm 0.02$ |
| paper | 0.476 | 0.473 | 0.451 | 0.434 | 0.437 | 0.454 | $0.45 \pm 0.02$ |
| cloth | 0.602 | 0.610 | 0.625 | 0.588 | 0.581 | 0.601 | $0.60 \pm 0.02$ |
| wood, two books | 0.363 | 0.370 | 0.346 | 0.335 | 0.337 | 0.350 | $0.35 \pm 0.02$ |

::: figure fig:frc-lab-slips {fig=s14-10-lab-slips width=0.9}
The ratio $h/d$ at each slip, for three surfaces and for two books on wood (simulated readings). The dots are the five slips of each set, and the line across them is their mean. The bar at the right of each set is the result with its uncertainty. Compare the two sets on wood.
:::

::: example ex:frc-lab-mu (The coefficient for wood, with its uncertainty)
Find $\mu_s$ between the book cover and the wood, with its uncertainty, from the five slips of the first table.

*Estimate.* The five ratios lie between 0.33 and 0.36. So $\mu_s$ is near 0.35, and it is sure to about 0.02.

*Result.* The sum of the five ratios is 1.726, so their mean is $1.726 / 5 = 0.3452$. The largest ratio is 0.361 and the smallest is 0.326, so the range is 0.035. Half the range is 0.0175, which rounds to 0.02. Round the mean to the same decimal place:
$$ \mu_s = 0.35 \pm 0.02 . $$

Check: $h$ and $d$ are both in metres, so their ratio has no unit, as a coefficient of friction must. The mean lies between the smallest and the largest ratio.
:::

## What the lab shows

The three surfaces give three different coefficients, 0.35, 0.45 and 0.60, and no two of their intervals overlap. The book holds on cloth at a much steeper tilt than on wood. What sets the tilt at the slip, then? The pair of surfaces sets it: the coefficient belongs to the pair, as @sec:frc-friction said.

The two books on wood give $\mu_s = 0.35 \pm 0.02$, the same result as one book. The two means differ by 0.005, much less than the uncertainty. So a load of twice the mass slips at the same tilt, and this answers the Predict of the chapter opening. @eq:frc-slip says why. With twice the mass, the part of the weight along the slope and the limit of static friction both double. Their ratio stays the same, and so does the tilt at the slip.

The slips scatter by about 0.02 in $h/d$, because the cover and the board are not the same at every place. Four effects can shift all the slips of a set in the same way. They are systematic errors, and more slips do not remove them.

- You see the slip late, so the board rises a little more before you stop. Then $h$ is too large, and so is $\mu_s$. Lift slowly, and stop at the first small movement of the book.
- A table that is not level adds its own tilt to the board. Put a marble on the table: on a level table it stays where you put it.
- A board that bends under the book is not a straight slope. Then $h$ and $d$ do not give the tilt under the book. Use a stiff board.
- Static friction grows a little with the time that the book rests on the board [@persson2000]. Step 5 keeps this time about the same for each slip.

A phone in a case can also measure the tilt with the inclination tool of phyphox [@staacks2018]. The tool gives an angle, not $h$ and $d$. S15 shows how to turn the angle into the same ratio $h/d$.

::: check chk:frc-tilt-lab
1. At a slip on a board of \qty{1.000}{m}, $h = \qty{0.400}{m}$ and $d = \qty{0.916}{m}$. Check the readings against $L$, and find $\mu_s$.
2. Five slips of a phone on a mouse mat give $h/d$ = 0.52, 0.55, 0.49, 0.53 and 0.51. Write $\mu_s$ with its uncertainty.
3. On the board of \qty{1.000}{m}, a friend reads $h = \qty{0.35}{m}$ and $d = \qty{0.90}{m}$. Show that one of the readings is wrong.
4. You see each slip a moment late, and the board rises a little more each time. Is your $\mu_s$ too large or too small? Do more slips help?
5. A second book on top of the first doubles the weight on the board. Explain why it does not change $h/d$ at the slip.
:::
