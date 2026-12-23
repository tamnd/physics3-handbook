---
title: "Lab: two bottles over two pulleys"
---

The Atwood machine of @sec:nla-atwood predicts the acceleration of two hanging bodies from their two masses and $g$. In this lab you test that prediction with two bottles of water, a string and a broom handle. The prediction of @der:nla-atwood holds for a light string over a light pulley that turns without friction. A real pulley has some friction, and the friction makes the bottles speed up more slowly than the prediction says.

Take the friction at the pulleys as one force $F_f$ against the motion of the string. The tension then changes by $F_f$ across the pulleys. The string pulls the heavy bottle 2 with $F_{T2}$ and the light bottle 1 with the smaller $F_{T1}$. The second law for each bottle and the friction give three equations:
$$ m_2 g - F_{T2} = m_2 a , \qquad F_{T1} - m_1 g = m_1 a , \qquad F_{T2} - F_{T1} = F_f . $$
Their sum has no tension in it, and it gives
$$ a = \frac{(m_2 - m_1)\,g - F_f}{m_1 + m_2} . $$ {#eq:nla-lab-friction}
With $F_f = 0$ this is the prediction $a_0$ of @sec:nla-atwood. Now give five pairs of bottles the same total mass $M = m_1 + m_2$. Each pair then falls short of its prediction by the same amount, $a_0 - a = F_f / M$. So the gap between the predicted and the measured accelerations gives the friction.

## The lab

::: lab lab:nla-atwood-bottles (Two bottles over two pulleys) {kind=home kit=phone}
*Goal.* Measure the acceleration of two bottles of water joined by a string over a broom handle, for five pairs of masses. Compare each result with the prediction of @sec:nla-atwood, and find the friction at the pulleys from the gaps.

*Kit.* Two plastic bottles of \qty{1.5}{L} with caps that close tight, and water. About \qty{3}{m} of strong light string, such as a braided fishing line rated for \qty{10}{kg} or more. Two small clothesline pulleys with hooks, and a broom handle. Two steady supports of the same height, such as two tall bookcases or two stepladders. A kitchen scale that reads to \qty{1}{g}, a metre stick, tape and a thick cushion. A phone that films at 60 frames per second, a stack of books to hold it, and a computer with Tracker (@sec:vel-tracker-lab).

*Set-up.* @fig:nla-lab-setup shows the set-up. An adult lays the broom handle across the tops of the two supports, about \qty{1.8}{m} above the floor. Tape each end down, so that the handle cannot roll. Hang the two pulleys from the handle, \qty{30}{cm} apart. The bottles then pass each other \qty{30}{cm} apart, and they cannot touch. Tie one end of the string to the cap of bottle 1. Run the string up over the first pulley, across to the second pulley and down to the cap of bottle 2. Choose its length so that bottle 2 hangs \qty{80}{cm} above the cushion while bottle 1 stands on the cushion. Tape the metre stick upright to the support beside bottle 2, in the plane of the bottles. Its top is level with the cap of bottle 2. Put the phone about \qty{2}{m} in front of the bottles, level with the middle of the fall. The whole fall and the metre stick must fill the picture.

::: figure fig:nla-lab-setup {fig=s14-13-lab-setup width=0.9}
The set-up of the lab, seen from the front (not to scale). The phone stands about \qty{2}{m} in front of the bottles, and it is drawn at the side. The string runs from the light bottle on the cushion over the two pulleys on the broom handle, and down to the heavy bottle. Find the metre stick beside the path of the heavy bottle.
:::

A string can also run over the bare broom handle, without the pulleys. But the string then grips the wood, and the grip grows with the tension. The light pairs often do not move at all, so use the pulleys if you can.

*Steps.*

1. Before you start, write down your prediction of $a$ for each pair of masses, from the formula of @sec:nla-atwood.
2. Fill both bottles to \qty{1.000}{kg} on the kitchen scale, with their caps on.
3. Find the friction first. Add \qty{5}{g} of water to bottle 2, and give it a gentle push down. Watch whether it slows down, keeps a steady speed or speeds up.
4. Add \qty{5}{g} more each time, until bottle 2 keeps a steady speed after the push. Write down this extra mass $\Delta m_0$.
5. Fill the bottles for the first pair, \qty{0.950}{kg} and \qty{1.050}{kg}. The other pairs are \qty{0.900}{kg} and \qty{1.100}{kg}, and so on to \qty{0.750}{kg} and \qty{1.250}{kg}.
6. Hold bottle 1 on the cushion, start the film and let go. Stop the film when bottle 2 lands on the cushion.
7. Film three runs for each of the five pairs.
8. In Tracker, set the scale from the metre stick and point the $y$ axis down. Mark the cap of bottle 2 in every third frame, until it has fallen \qty{75}{cm}.
9. Fit the curve $y = A t^2 + B t + C$ to the points with the data tool of Tracker. By @eq:acc-x the acceleration is $a = 2A$.
10. Find the mean and half the range of the three runs of each pair. Use the largest half range as the uncertainty of every mean, as in @sec:acc-ramp-lab.
11. Plot the measured $a$ against the predicted $a$, with error bars, and draw the line on which the two are equal.

::: safety
Use bottles of \qty{1.5}{L} or less, and close each cap tight before every run. An adult sets up the supports and the handle, standing on the floor, and checks that the tape holds. Choose supports that cannot tip over, and nobody holds the handle during a run. Put the cushion under the falling bottle, and keep your feet and hands out from under it. Check the string and its knots for wear before each run, and change a string with frayed strands. After the heavy bottle lands, the light bottle rises a little more and falls back. Keep your face out of its path, and catch it from the side.
:::
:::

## Results

The readings in this section are simulated: a computer made them to show what the lab gives, and your own readings will differ. The computer took a friction of \qty{0.20}{N} at the two pulleys, and let it change by about 10 percent from run to run. It let go of the bottles at a random moment between two frames. Each position from Tracker has a scatter of \qty{2}{mm}, from the clicks, and is rounded to the millimetre.

The friction run comes first. With \qty{15}{g} of extra water, bottle 2 slows almost to rest over the \qty{75}{cm} after the push. With \qty{20}{g} it keeps a steady speed, and with \qty{25}{g} it speeds up by about a third. So $\Delta m_0 = \qty{20}{g} \pm \qty{5}{g}$. At a steady speed the extra weight balances the friction, and $F_f = \Delta m_0\, g = \qty{0.20}{N} \pm \qty{0.05}{N}$. Without a push, the bottles stay at rest with \qty{15}{g} and with \qty{20}{g}.

In the five pairs, bottle 2 falls the \qty{75}{cm} in \qty{0.8}{s} to \qty{2.0}{s}. One point in each \qty{0.05}{s} then gives 16 to 40 points for each fit. @fig:nla-lab-track shows the first run of the lightest and of the heaviest pair. The fit of the heaviest pair gives $A = \qty{1.168}{m/s^2}$, so $a = 2A = \qty{2.34}{m/s^2}$. The points lie on the fitted curve within a few millimetres. $B$ and $C$ give the speed and the position at the first frame. They depend on the moment of release, but $a$ does not.

::: figure fig:nla-lab-track {fig=s14-13-lab-track width=0.9}
The position $y$ of the cap of bottle 2 against the time $t$, in the first runs of the lightest and heaviest pairs (simulated readings). Each curve is the fit $y = A t^2 + B t + C$ to its points. Look how much sooner the heavy pair covers the \qty{75}{cm}.
:::

The table gives the prediction $a_0$ for a light smooth pulley, the three runs of each pair, their mean and half their range. The last row is the gap $a_0 - a$ between the prediction and the mean.

| $m_1$ (kg) | 0.950 | 0.900 | 0.850 | 0.800 | 0.750 |
| --- | --- | --- | --- | --- | --- |
| $m_2$ (kg) | 1.050 | 1.100 | 1.150 | 1.200 | 1.250 |
| predicted $a_0$ (m/s²) | 0.4905 | 0.9810 | 1.4715 | 1.9620 | 2.4525 |
| run 1 (m/s²) | 0.40 | 0.86 | 1.36 | 1.84 | 2.34 |
| run 2 (m/s²) | 0.40 | 0.89 | 1.37 | 1.86 | 2.36 |
| run 3 (m/s²) | 0.38 | 0.87 | 1.36 | 1.85 | 2.38 |
| mean $a$ (m/s²) | 0.393 | 0.873 | 1.363 | 1.850 | 2.360 |
| half range (m/s²) | 0.010 | 0.015 | 0.005 | 0.010 | 0.020 |
| gap $a_0 - a$ (m/s²) | 0.0975 | 0.1080 | 0.1085 | 0.1120 | 0.0925 |

The largest half range is \qty{0.020}{m/s^2}, so each mean $a$ has the uncertainty $\delta a = \qty{0.020}{m/s^2}$. The scale reads each bottle to \qty{1}{g}, so the difference of the masses is sure to \qty{2}{g}. Each prediction $a_0$ is then sure to $\qty{2}{g} \times \const{g} / \qty{2.000}{kg}$, or \qty{0.0098}{m/s^2}.

@fig:nla-lab-gap plots the five means against their predictions. All five points lie below the dashed line, on which the two are equal. Do the five gaps have the same size, as @eq:nla-lab-friction says? They lie between \qty{0.0925}{m/s^2} and \qty{0.1120}{m/s^2}, with no trend from the light pairs to the heavy pairs. Their spread is less than the uncertainty of the means, so the points lie on one line parallel to the dashed line.

::: figure fig:nla-lab-gap {fig=s14-13-lab-gap width=0.9}
(a) The measured acceleration of each pair against its prediction for a light smooth pulley (simulated readings). The dashed line marks equal values, and the solid line lies below it by the mean gap. (b) The gap of each pair, enlarged, with error bars of $\delta a$. Check that every error bar meets the solid line and misses the dashed line.
:::

::: example ex:nla-lab-friction (The friction from the gaps)
The five gaps of the table are \qty{0.0975}{m/s^2}, \qty{0.1080}{m/s^2}, \qty{0.1085}{m/s^2}, \qty{0.1120}{m/s^2} and \qty{0.0925}{m/s^2}. All five pairs have the total mass \qty{2.000}{kg}. Find the friction at the pulleys, with its uncertainty.

Inputs: the mean gap $\Delta a = \qty{0.1037}{m/s^2}$ and the total mass $M = \qty{2.000}{kg}$. Half the range of the gaps is \qty{0.00975}{m/s^2}.

Estimate: the gap is about \qty{0.1}{m/s^2}, and $M$ is \qty{2}{kg}. So the friction is about \qty{0.2}{N}, the weight of \qty{20}{g} of water.

By @eq:nla-lab-friction the gap is $F_f / M$, so
$$ F_f = M\,\Delta a = \qty{2.000}{kg} \times \qty{0.1037}{m/s^2} = \qty{0.2074}{N} . $$

Its uncertainty is $M$ times half the range of the gaps, $\qty{2.000}{kg} \times \qty{0.00975}{m/s^2} = \qty{0.0195}{N}$. So
$$ F_f = \qty{0.21}{N} \pm \qty{0.02}{N} . $$

Units: $\mathrm{kg} \times \mathrm{m/s^2}$ is the newton.

Check: the result agrees with the friction run, $\qty{0.20}{N} \pm \qty{0.05}{N}$, and it is close to the estimate.
:::

Now test the prediction on one pair, \qty{0.800}{kg} and \qty{1.200}{kg}. Two values agree when they differ by less than the sum of their uncertainties. The measured acceleration is $a = \qty{1.85}{m/s^2} \pm \qty{0.02}{m/s^2}$. A light smooth pulley predicts $a_0 = \qty{1.9620}{m/s^2} \pm \qty{0.0098}{m/s^2}$. The two differ by \qty{0.112}{m/s^2}, far more than the sum \qty{0.030}{m/s^2} of their uncertainties. So the prediction without friction fails.

The prediction with friction takes $F_f$ from the friction run, not from the gaps. This keeps the test fair, because the runs of this pair do not enter it. With $F_f = \qty{0.196}{N}$, the weight of \qty{20}{g}, @eq:nla-lab-friction predicts \qty{1.864}{m/s^2}. The \qty{5}{g} of $\Delta m_0$ adds $\qty{5}{g} \times \const{g} / \qty{2.000}{kg} = \qty{0.0245}{m/s^2}$ to the \qty{0.0098}{m/s^2} of $a_0$. So the prediction is $\qty{1.864}{m/s^2} \pm \qty{0.034}{m/s^2}$, or $\qty{1.86}{m/s^2} \pm \qty{0.03}{m/s^2}$. It differs from the measured \qty{1.850}{m/s^2} by \qty{0.014}{m/s^2}, less than the sum \qty{0.054}{m/s^2} of the uncertainties. So the prediction with friction passes. The other four pairs pass the same test, and all five fail it without friction.

## What the lab shows

The two bottles move as the second law predicts, once the model includes the friction at the pulleys. A light smooth pulley predicts too much for every pair. Measured against the result, the gap is 4 percent for the heaviest pair and 25 percent for the lightest. The gap has the same size for all five pairs, as @eq:nla-lab-friction says for one total mass. The friction from the gaps, $\qty{0.21}{N} \pm \qty{0.02}{N}$, agrees with the friction run and with the \qty{0.20}{N} of the simulation.

The same total mass helps in a second way. The tensions in all five pairs lie between \qty{9.1}{N} and \qty{9.9}{N}, so the pulleys carry nearly the same load. A friction at an axle grows with the load on it, so the friction stays nearly the same from pair to pair.

Four effects shift the results in one direction: they are systematic errors, and more runs do not remove them.

- A wheel needs a force to turn faster, as a body needs a force to speed up. Two small plastic wheels act as about \qty{15}{g} of extra mass, and they lower every $a$ by less than 1 percent. This gap grows with $a$, so it shows as a slope in @fig:nla-lab-gap, not as a shift.
- The air drags on the falling bottle. At \qty{1.9}{m/s}, the fastest speed of the lab, the drag on a \qty{1.5}{L} bottle is about \qty{0.014}{N}. This is less than a tenth of the friction.
- A metre stick nearer to the phone than the bottles looks longer in the picture. Tracker then gives every distance too small, and every $a$ too small. Keep the stick in the plane of the bottles.
- A string that stretches makes the bottles bounce at the start. The early points then lie off the curve. A braided line stretches less than a nylon line of one strand.

::: check chk:nla-atwood-lab
1. Why do all five pairs of the lab have the same total mass?
2. The fit of a run gives $A = \qty{0.20}{m/s^2}$. What is the acceleration?
3. In the friction run, bottle 2 keeps a steady speed with \qty{20}{g} of extra water. Why does this extra mass give the friction?
4. A friend tapes the metre stick \qty{30}{cm} nearer to the phone than the bottles. Is her acceleration too large or too small?
5. The gap is about \qty{0.10}{m/s^2} for every pair. Why is it a larger part of $a$ for the lightest pair than for the heaviest?
:::
