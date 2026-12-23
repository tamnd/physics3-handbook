---
title: "The milestone problems"
---

The milestone of this volume asks for two things. Solve a problem of motion under constant forces, and check the answer with a measurement whose uncertainty you state. This section works three such problems in full, with the method of @sec:nla-method. Each problem gives a prediction first, before you look at a measurement. Then it compares the two. Two values agree when they differ by less than the sum of their uncertainties, as in @sec:nla-atwood-lab. The three measurements come from the labs of chapters 10, 13 and 9, and their readings are simulated.

## A block on a slope with friction

In @lab:frc-tilt-board one book slid on a wooden board, and the slips gave $\mu_s = 0.35 \pm 0.02$ for its cover on wood. What happens with two books in a stack? The second law answers this before any new slip.

::: example ex:nla-ms-slope (Two books on a tilted board)
Stack two books of the kind used in @lab:frc-tilt-board, and take each one as \qty{1.0}{kg}. They lie on the wooden board of \qty{1.000}{m}, and you raise one end slowly. Find the tilt $h/d$ at which the stack slips and the height $h$ of the raised end. Find also the forces on the stack right before the slip.

Inputs: $m = \qty{2.0}{kg}$, $L = \qty{1.000}{m}$, $\mu_s = 0.35 \pm 0.02$ from one book, $g = \const{g}$.

Estimate: the friction and the part of the weight along the board both grow with the mass. So the second book should not change the tilt. A tilt of 0.35 is about one third, so the raised end is about a third of a metre up.

*The body and the forces.* The two books move together, so take them as one body. Three forces act on it, as @fig:nla-ms-slope (a) shows. They are its weight $mg$ down, the normal force $F_N$ of the board, and the static friction $F_{f,s}$ up the board. Take one axis along the board and one at right angles to it.

*The second law.* At the moment before the slip the stack is at rest, so the forces along each axis balance (@sec:frc-slope-parts):
$$ F_N = m g \,\frac{d}{L} , \qquad F_{f,s} = m g \,\frac{h}{L} . $$ {#eq:nla-ms-board}

*The condition.* At the slip the friction reaches its largest value, $\mu_s F_N$ (@eq:frc-static). Put this into the second part of @eq:nla-ms-board: $\mu_s m g d / L = m g h / L$. The mass and $g$ cancel, and $h/d = \mu_s$, as @eq:frc-slip says for one book. So the stack slips at $h/d = 0.35 \pm 0.02$.

*The result.* With $h = \mu_s d$ and $h^2 + d^2 = L^2$,
$$ d = \frac{L}{\sqrt{1 + \mu_s^2}} = \frac{\qty{1.000}{m}}{\sqrt{1.1225}} = \qty{0.9439}{m} , \qquad h = \mu_s d = \qty{0.3304}{m} \approx \qty{0.33}{m} . $$
With $\mu_s = 0.33$ and 0.37, the raised end lies between \qty{0.313}{m} and \qty{0.347}{m}. The weight is $mg = \qty{19.62}{N}$, so at the slip $F_N = \qty{18.52}{N}$ and $F_{f,s} = \qty{6.48}{N}$ up the board.

Units: $h/d$ is metres over metres and has no unit, as a coefficient must. In @eq:nla-ms-board a force times a ratio stays a force.

Check: $\mu_s F_N = 0.35 \times \qty{18.52}{N} = \qty{6.48}{N}$, the friction at the slip. On a smooth board, $\mu_s \to 0$, the result gives $h \to 0$: the books slide at the smallest tilt, as on ice. For a cover that grips hard, $\mu_s$ is large, $d \to 0$ and $h \to L$: the board must stand almost upright. A stack of ten books slips at the same tilt as one.

*The measurement.* The lab also slid two books on the wood five times (simulated readings). Their mean is $h/d = 0.350$, and the result is $0.35 \pm 0.02$. The prediction from one book has the unrounded mean 0.345 of @lab:frc-tilt-board and the same uncertainty. The two means differ by 0.005, much less than the sum 0.04 of the uncertainties. The prediction passes: the tilt at the slip does not depend on the mass.
:::

::: figure fig:nla-ms-slope {fig=s14-13-ms-slope width=1}
Problem 1 of the milestone, @ex:nla-ms-slope. (a) The forces on the two books right before the slip, to one scale. (b) The check: the prediction from one book (hollow) and the result for two books (filled, simulated readings), each with its uncertainty of 0.02. See how far the two bars overlap.
:::

## Two masses over a pulley

The second problem is the heaviest pair of bottles in @lab:nla-atwood-bottles. Its prediction takes the friction at the pulleys from the friction run of the lab. The three runs of the pair do not enter it, so the test is fair.

::: example ex:nla-ms-atwood (The heaviest pair of bottles)
Two bottles of \qty{0.750}{kg} and \qty{1.250}{kg} hang from the string of @lab:nla-atwood-bottles, over its two pulleys. The friction run gave a friction of $\qty{0.196}{N} \pm \qty{0.049}{N}$ at the pulleys, the weight of $\qty{20}{g} \pm \qty{5}{g}$ of water. Find the acceleration, the pull of the string on each bottle, and the time for the heavy bottle to fall \qty{75}{cm} from rest.

Inputs: $m_1 = \qty{0.750}{kg}$, $m_2 = \qty{1.250}{kg}$, $F_f = \qty{0.196}{N}$, $g = \const{g}$. Each mass is sure to \qty{1}{g}, so their difference is sure to \qty{2}{g}.

Estimate: without friction, @eq:nla-atwood-a gives $a = 0.5\,g / 2$, about \qty{2.5}{m/s^2}. A friction of about \qty{0.2}{N} on \qty{2}{kg} takes away about \qty{0.1}{m/s^2}.

*The bodies and the axes.* Each bottle is a body. Bottle 1 rises, so its axis points up; bottle 2 falls, so its axis points down. Both then have the same positive acceleration $a$. @fig:nla-ms-atwood (a) shows the forces on each.

*The second law and the link.* The second law for each bottle and the friction between the two pulls give the three equations of @sec:nla-atwood-lab. Their sum is @eq:nla-lab-friction:
$$ a = \frac{(m_2 - m_1)\,g - F_f}{m_1 + m_2} = \frac{\qty{0.500}{kg} \times \const{g} - \qty{0.196}{N}}{\qty{2.000}{kg}} = \qty{2.354}{m/s^2} \approx \qty{2.35}{m/s^2} . $$
Then $F_{T2} = m_2 (g - a) = \qty{9.32}{N}$ and $F_{T1} = m_1 (g + a) = \qty{9.12}{N}$. From rest, @eq:acc-x gives $t = \sqrt{2 \Delta x / a} = \qty{0.798}{s} \approx \qty{0.80}{s}$ for the fall of \qty{0.75}{m}.

*The uncertainty.* As in @sec:nla-atwood-lab, the \qty{2}{g} of the difference of the masses adds \qty{0.0098}{m/s^2}, and the \qty{5}{g} of the friction run adds \qty{0.0245}{m/s^2}. So the prediction is $a = \qty{2.354}{m/s^2} \pm \qty{0.034}{m/s^2}$.

Units: a force over a mass gives $\mathrm{N/kg} = \mathrm{m/s^2}$, and a mass times an acceleration gives newtons.

Check: the two pulls differ by $\qty{9.320}{N} - \qty{9.123}{N} = \qty{0.196}{N}$, the friction. With $F_f = 0$, the result is the Atwood machine of @eq:nla-atwood-a, $a_0 = \qty{2.4525}{m/s^2}$. With equal masses, the formula gives a negative $a$, as if the friction drove the bottles. Friction can only hold them, so they stay at rest unless $(m_2 - m_1) g > F_f$. That takes more than \qty{20}{g} of difference, as the lab found without a push.

*The measurement.* The three runs of this pair give $a = \qty{2.360}{m/s^2} \pm \qty{0.020}{m/s^2}$ (simulated readings). The prediction with friction differs from it by \qty{0.006}{m/s^2}, less than the sum \qty{0.054}{m/s^2} of the uncertainties. The prediction passes. The prediction without friction, $\qty{2.4525}{m/s^2} \pm \qty{0.0098}{m/s^2}$, misses by \qty{0.0925}{m/s^2}, more than the sum \qty{0.030}{m/s^2}, and fails. The fall took about \qty{0.8}{s} in the lab, as predicted.
:::

::: figure fig:nla-ms-atwood {fig=s14-13-ms-atwood width=1}
Problem 2 of the milestone, @ex:nla-ms-atwood. (a) The forces on the two bottles, to one scale; the open arrows show the accelerations. (b) The check: the predictions without and with the friction at the pulleys (hollow), and the measured acceleration (filled, simulated readings), each with its uncertainty. Find the bar that misses the measured one.
:::

## A lift that speeds up

The third problem is a lift like those of @sec:wgt-lifts. Its check uses the phone ride of @lab:wgt-phone-lift, a different lift with a gentler start.

::: example ex:nla-ms-lift (A scale in a lift)
A person of \qty{60}{kg} stands on a bathroom scale on the floor of a lift. The lift starts from rest and speeds up upward to \qty{3.0}{m/s} in \qty{2.0}{s}, at a steady rate. What does the scale read?

Inputs: $m = \qty{60}{kg}$, $\Delta v = \qty{3.0}{m/s}$, $\Delta t = \qty{2.0}{s}$, $g = \const{g}$.

Estimate: the acceleration is about \qty{1.5}{m/s^2}, a little more than a seventh of $g$. So the scale reads about 15 percent more than the weight of about \qty{590}{N}, near \qty{680}{N}.

*The body and the axis.* The body is the person. Two forces act: the weight $mg$ down and the push $F_N$ of the scale up, as @fig:nla-ms-lift (a) shows. The axis points up, the way the lift speeds up.

*The second law.* By @eq:acc-definition, $a = \Delta v / \Delta t = \qty{1.5}{m/s^2}$. The second law gives $F_N - mg = ma$, so
$$ F_N = m (g + a) = \qty{60}{kg} \times (\const{g} + \qty{1.5}{m/s^2}) = \qty{678.6}{N} \approx \qty{680}{N} , $$
as @eq:wgt-lift says. A scale in kilograms shows $\qty{678.6}{N} / \const{g} = \qty{69.2}{kg}$.

Units: $\mathrm{kg} \times \mathrm{m/s^2}$ is the newton.

Check: with $a = 0$, in a lift at rest or at a steady speed, $F_N = mg = \qty{588.6}{N}$, the weight. If the lift fell freely, $a$ would be $-g$ and the scale would read zero. The reading depends on the change of speed, not on the speed.

*The measurement.* The ride of @lab:wgt-phone-lift carries a rider of \qty{60}{kg} too (simulated readings). Use the method of this problem on that ride. Find $a$ from a speed and a time, without the size of the accelerometer readings. The pressure gives the steady speed, $(\qty{13.3}{m} - \qty{3.7}{m}) / \qty{6.0}{s} = \qty{1.6}{m/s}$. The hump of the record is about \qty{1.8}{s} wide at half its height (@ex:wgt-lab-trace). A record with a flat top and the same change of speed would last this long. So $a = \qty{1.6}{m/s} / \qty{1.8}{s} = \qty{0.889}{m/s^2}$, and $F_N = m (g + a) = \qty{641.9}{N}$.

The heights are sure to about \qty{0.1}{m}, so the climb of \qty{9.6}{m} is sure to \qty{0.2}{m}. Take the width as sure to \qty{0.1}{s}. The smallest speed with the longest time, $\qty{9.4}{m}$ in \qty{6.0}{s} and \qty{1.9}{s}, gives $F_N = \qty{638.1}{N}$. The largest speed with the shortest time gives \qty{646.2}{N}. So the prediction is about $\qty{642}{N} \pm \qty{4}{N}$.

The phone measured $a = \qty{0.91}{m/s^2}$ on the flat top, so $F_N = \qty{643.2}{N}$. Its offset is known to about \qty{0.01}{m/s^2}, so this is sure to about \qty{0.6}{N}. This differs from \qty{641.9}{N} by \qty{1.3}{N}, less than the sum \qty{4.6}{N} of the uncertainties. The prediction passes. The steady part of the ride checks the limit $a = 0$: there the phone gives \qty{589.2}{N}, the weight within the scatter.
:::

::: figure fig:nla-ms-lift {fig=s14-13-ms-lift width=1}
Problem 3 of the milestone, @ex:nla-ms-lift. (a) The forces on the person while the lift speeds up, to one scale; the open arrow shows the acceleration. (b) The check on the ride of @lab:wgt-phone-lift, with simulated readings. The hollow point is the push of the floor predicted from the speed and the time. The filled point is the value from the accelerometer of the phone. Compare the widths of the two bars.
:::

## What the three checks show

In all three problems, the method gave a number before the measurement, and the number passed. The checks also show what the model must hold. The books needed only the static friction of @eq:frc-static, and the mass cancelled, as the second law said it would. The bottles failed the test until the friction at the pulleys entered the model. The gap between the measurement and the prediction without friction measured that friction (@ex:nla-lab-friction). The lift needed the change of speed and the time of the change, and nothing about the speed itself. A prediction that fails is not wasted: it points to a force that the model left out.
