---
title: Lab
---

You can test two of Newton's laws on a kitchen table, with a toy cart, a phone and a few bottles of water. In the first lab of this section, a bag of small bottles hangs from a string and pulls the cart. The phone on the cart records the acceleration. You test the first law with the cart and no bag, and the second law with six pulling forces. In the second lab you use the data of a real race: you fit the sprinter model of @sec:equations-of-motion to the split times of the three medallists of the \qty{100}{m} final of Berlin, 2009. Write the report of each lab as Chapter 1 does: a value, its uncertainty, a check of the pattern of the data, and a comparison with an independent value.

::: lab lab:cart-second-law (A cart pulled by a hanging bag) {kind=home kit=phone}
The goal is to measure the mass of a cart from its acceleration, with @eq:second-law, and to compare it with the mass on a kitchen scale.

You need a phone with phyphox and a toy cart or a skateboard with free wheels that can carry the phone. You also need a smooth level table, a board of about \qty{1}{m}, a string of about \qty{1.5}{m} and a cotton reel on a pencil as a pulley. For the load and the measurements you need six small bottles of water of \qty{50}{g} each, a light bag to hang them from, tape, a cushion, a kitchen scale and a ruler.

::: safety
Close each bottle well, and keep water away from the phone. Tape the phone to the cart so that it cannot slide off. Put a soft stop on the table, such as a folded towel, \qty{0.30}{m} in front of the edge, so that the cart stops before it reaches the edge. Put the cushion on the floor under the bag, and keep your feet away from it. Do not stand on a chair to make a longer drop.
:::

@fig:newton-cart-setup shows the set-up. The string runs from the cart over the reel at the edge of the table to the bag. While the bag falls, the free-body diagrams of the figure apply: the string pulls the cart forward with the tension $\mathbf{F}_T$, friction $\mathbf{F}_f$ pulls it back, and $\mathbf{F}_N$ cancels $\mathbf{F}_g$. The bag has its weight $m_h\mathbf{g}$ down and $\mathbf{F}_T$ up. Write the second law for the cart and for the bag, and add the two equations. The tension cancels, as in @sec:free-body-diagrams, and
$$ a = \frac{m_h g - F_f}{M}, $$ {#eq:lab-cart}
where $M$ is the total mass that moves: the cart, the phone, the bottles on the cart, the bag and the bottles in it. If you move a bottle from the cart into the bag, the pulling force $m_h g$ grows and $M$ does not change. So a plot of $a$ against $m_h g$ is a straight line with the slope $1/M$ and the intercept $-F_f/M$.

::: figure fig:newton-cart-setup {fig=m1-03-cart-lab-setup width=1}
(a) The cart with the phone and the bottles, the string over the reel, and the bag above the cushion. (b) The free-body diagrams of the cart and of the bag while the bag falls. The arrows of the cart are not to scale with the arrows of the bag.
:::

First test the first law (part A). Take the bag off the string. Put the board on the table and the cart on the board, with all six bottles on it. Give the cart a small push and watch it. On a level board it slows down, because friction acts on it. Put a thin book or a few coins under the far end of the board, and try again. Change the height until the cart keeps the same speed over the whole board. Then the component of the weight along the board cancels the friction, the net force is zero, and the speed is constant, as @law:newton-first says. Measure the height $h$ of the raised end and the length $L$ of the board. Then $F_f = M_c g h / L$, with $M_c$ the mass of the cart with its load.

Then test the second law (part B), on the level table without the board. Weigh the cart with the phone and all the bottles and the bag, and adjust it with tape or coins to $M = \qty{1.200}{kg}$. Do these steps:

1. Open the phyphox experiment "Acceleration with g". Put the phone flat on the cart, with its $x$ axis along the string.
2. Put one bottle in the bag and five on the cart. Pull the cart back until the bag is \qty{0.70}{m} above the cushion. The cart must then be more than \qty{0.70}{m} from the stop. Start the record, wait \qty{0.5}{s}, and let go.
3. Stop the record after the cart hits the stop. Do three runs.
4. Move one more bottle from the cart to the bag, and repeat, up to six bottles in the bag.

@fig:cart-acceleration-record shows one simulated record. Take the mean of the first \qty{0.5}{s} as the offset of the sensor, and subtract it. Then take the mean of the reading in a window that starts \qty{0.2}{s} after the release and ends \qty{0.1}{s} before the bag lands. The start of the motion is not smooth, and after the bag lands the string goes slack. Use the mean of the three runs as $a$, and use the spread of the three runs as its uncertainty. The simulated data below use \qty{0.03}{m/s^2}.

::: figure fig:cart-acceleration-record {fig=m1-03-cart-acceleration-record width=0.9}
A simulated record of the acceleration $a_x$ of the cart for 3 bottles (\qty{150}{g}) in the bag. The reading is near \qty{0.05}{m/s^2} at rest, the offset of the sensor. It is near \qty{1.24}{m/s^2} while the bag falls, and it is small and negative after the bag lands. The shaded window gives the mean. The dip at \qty{1.9}{s} is the stop.
:::

@fig:cart-a-vs-force shows the six results of a simulated set of runs. A fit of a straight line by weighted least squares gives the slope $\qty{0.828}{kg^-1} \pm \qty{0.015}{kg^-1}$ and the intercept $\qty{-0.075}{m/s^2} \pm \qty{0.028}{m/s^2}$. So the total mass is $M = \qty{1.207}{kg} \pm \qty{0.021}{kg}$ and the friction is $F_f = \qty{0.09}{N} \pm \qty{0.03}{N}$. The scale gave \qty{1.200}{kg}. The difference is \qty{0.007}{kg}, a third of the uncertainty. The sum of the squared residuals, each divided by \qty{0.03}{m/s^2}, is 5.8 for 4 degrees of freedom. The residuals of (b) scatter on both sides of zero with no pattern, so a straight line describes the data. The second law holds for this cart to within 2 percent.

::: figure fig:cart-a-vs-force {fig=m1-03-cart-a-vs-force width=1}
(a) The acceleration of the cart against the pulling force $m_h g$ for 1 to 6 bottles in the bag, a simulated data set with error bars of \qty{0.03}{m/s^2}, and the fitted line. (b) The residuals, the data minus the line.
:::

Two effects that the model leaves out are near this size. First, the friction on the wheels grows with the load on them, and the load falls when you move bottles into the bag. If $F_f = \mu_r (M - m_h) g$, then @eq:lab-cart becomes $a = (1 + \mu_r)\,m_h g/M - \mu_r g$, and the slope gives $M/(1 + \mu_r)$. For $\mu_r \approx 0.01$ the fitted mass is 1 percent low. Second, the reel turns, and a turning reel acts as a small extra mass. For a reel of a few grams it adds about \qty{5}{g}, 0.4 percent of $M$, and the fitted mass is high. Chapter 8 treats this effect.

Give $M$ and $F_f$ with their uncertainties, and answer these questions. Do $M$ from the fit and $M$ from the scale agree within the uncertainty? Does $F_f$ from the fit agree with $F_f$ from part A? Is the intercept of the line negative, as @eq:lab-cart says? Which change to the set-up would make the uncertainty of $M$ smaller: more runs, a longer drop or heavier bottles?
:::

::: lab lab:sprinter-splits (Three sprinters in one race) {kind=data data=berlin-2009-100m}
The goal is to fit the sprinter model to the split times of three runners in one race, and to find where the model fails.

The data set `berlin-2009-100m` gives the times at each \qty{10}{m} mark of the \qty{100}{m} final of the World Championships in Berlin, 16 August 2009, for the three medallists, from a laser measurement [@graubner2011]. It also gives the reaction times, the top speeds from the laser, and the \qty{20}{m} splits of all eight finalists from video. Each time has an uncertainty of \qty{0.02}{s}.

Do these steps:

1. Read the file `splits_10m.csv`, and subtract the reaction time of each runner from each of the times.
2. Fit $x(t)$ of @mod:sprinter to the ten points of each runner by least squares, with $v_\text{max}$ and $\tau$ as the parameters. A spreadsheet with a solver does it, and so does a short program.
3. Plot the residuals with their error bars, and compute the sum of the squared residuals divided by $(\qty{0.02}{s})^2$.
4. Compare $v_\text{max}$ of each runner with the top speed from the laser.

We found these values:

| Runner | $v_\text{max}$ (m/s) | $\tau$ (s) | $v_\text{max}/\tau$ (m/s²) | Sum of squares | Laser top speed (m/s) |
|---|---|---|---|---|---|
| Bolt | $12.21 \pm 0.05$ | $1.24 \pm 0.02$ | $9.88 \pm 0.14$ | 3.4 | 12.34 at \qty{68}{m} |
| Gay | $12.07 \pm 0.05$ | $1.27 \pm 0.02$ | $9.54 \pm 0.13$ | 3.9 | 12.20 at \qty{55}{m} |
| Powell | $11.77 \pm 0.04$ | $1.18 \pm 0.02$ | $9.95 \pm 0.14$ | 7.7 | 11.99 at \qty{54}{m} |

Each fit has 8 degrees of freedom, so each sum is within the range that the errors of the times allow. The uncertainties of $v_\text{max}$ and $\tau$ are not independent: for each runner their correlation is 0.94. @fig:medallists-fit shows the residuals. The three runners have the same pattern. Each runner reaches \qty{10}{m} before the model does, the marks from 30 to \qty{50}{m} after it, and the marks near 70 to \qty{90}{m} before it again. The pattern comes from the model, not from the runners. A real sprinter speeds up faster than the model at first and reaches the top speed more sharply. For each runner the model $v_\text{max}$ is 1 to 2 percent below the laser top speed, because the model has no peak.

::: figure fig:medallists-fit {fig=m1-03-medallists-fit width=1}
The residuals of the fit of the sprinter model to the \qty{10}{m} splits of Bolt, Gay and Powell, Berlin 2009 [@graubner2011], with error bars of \qty{0.02}{s}. At the right, the fitted $v_\text{max}$ and $\tau$ of each runner.
:::

Powell has the largest sum, and his last residual is \qty{+0.03}{s}. He ran the last \qty{10}{m} in \qty{0.89}{s}, and Bolt in \qty{0.84}{s}. Powell slowed down near the end, and the model cannot do that, because it has no force that grows late in the race. Gay started a little slower than Powell, with a smaller $v_\text{max}/\tau$, but he kept his speed better and passed Powell after \qty{30}{m}.

Answer these questions. Which runner had the largest force per kilogram at the start, and which had the largest top speed? Is the difference of $v_\text{max}$ between Bolt and Gay larger than its uncertainty? Fit the model to the first \qty{60}{m} of Powell only, and predict his times at 70, 80, 90 and \qty{100}{m}. How large is the error at \qty{100}{m}? As an extension, fit the model to the \qty{20}{m} video splits of all eight finalists in `splits_20m.csv`. Does the runner with the largest $v_\text{max}/\tau$ win?
:::
