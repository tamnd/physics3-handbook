---
title: "Lab: a swivel chair and two bottles"
---

In the lab of this chapter you sit on a swivel chair with two bottles of water in your hands, and you pull your arms in. The gyroscope of your phone records the rate of turning. You test the conservation of angular momentum: you find the moment of inertia of your body from two runs, and then you predict a third run before you make it.

::: lab lab:swivel-chair (A swivel chair and two bottles) {kind=home kit=phone}
*Goal.* Measure the angular velocity of a person on a swivel chair before and after the person pulls in the arms. Use two runs to find the moment of inertia of the chair and the person. Predict the ratio of the angular velocities of a third run, and test the prediction.

*Kit.* An office chair that turns freely on a vertical axis. Two plastic bottles of $\qty{1.5}{L}$ and two of $\qty{0.5}{L}$, full of water, with a mass of about $\qty{1.5}{kg}$ and $\qty{0.5}{kg}$ each. A kitchen scale. A tape measure. A phone with a free program that records the gyroscope, such as phyphox. A second person.

*Set-up.* @fig:chair-lab-setup shows the set-up.

1. Weigh the bottles. Write the masses down.
2. Put the chair in the middle of a clear floor, at least $\qty{1.5}{m}$ from walls and furniture.
3. Sit on the chair with your feet off the floor. Hold the phone flat on your chest with a strap or a tight pocket, near the axis of the chair. Its $z$ axis is then vertical.
4. With the bottles in your hands, hold your arms straight out. Your helper measures the distance from the axis of the chair to the centre of each bottle: this is $r_{\text{out}}$. Then hold the bottles against your chest and let the helper measure $r_{\text{in}}$.

::: figure fig:chair-lab-setup {fig=m1-09-chair-lab-setup width=1}
The set-up of the lab. (a) From the front: a person sits on a swivel chair, with the feet off the floor and the phone on the chest, and holds a bottle of water in each hand. (b) From above, with the arms out and in. The distances $r_{\text{out}}$ and $r_{\text{in}}$ go from the axis of the chair to the centre of a bottle.
:::

*Method.*

1. Start the record of the gyroscope.
2. Your helper turns the chair slowly to about $\qty{2}{rad/s}$, one turn in three seconds, and lets go. Hold your arms out.
3. After about $\qty{4}{s}$, pull the bottles in to your chest in one smooth move. Hold them there for $\qty{3}{s}$.
4. Your helper stops the chair. Stop the record.
5. Do run A three times with no bottles, run B three times with the $\qty{1.5}{L}$ bottles and run C three times with the $\qty{0.5}{L}$ bottles. Keep the same position of your arms in all runs. Do not make run C until you have done the analysis of runs A and B.

*Analysis.* @fig:chair-lab-omega shows the record of one run.

1. Export the record, and take $\omega_z(t)$.
2. Before the pull, fit a straight line to $\omega_z(t)$ over $\qty{2}{s}$. After the pull, fit a line over $\qty{2}{s}$ again. The lines slope down because the bearing of the chair gives a small friction torque.
3. Take $\omega_1$ from the first line at the start of the pull, and $\omega_2$ from the second line at the end of the pull. The ratio of the run is $k = \omega_2/\omega_1$.
4. Find the mean ratio of each kind of run, $k_\mathrm{A}$, $k_\mathrm{B}$ and $k_\mathrm{C}$, and its uncertainty: the standard deviation of the three ratios divided by $\sqrt3$.

::: figure fig:chair-lab-omega {fig=m1-09-chair-lab-omega width=1}
The record of run B2 of the simulated record, one dot each $\qty{0.01}{s}$. The person pulls the bottles in between $t = \qty{4.0}{s}$ and $\qty{4.4}{s}$, the grey band. The black lines are the fits before and after. They give $\omega_1 = \qty{1.88}{rad/s}$ at the start of the pull and $\omega_2 = \qty{4.43}{rad/s}$ at its end. The ratio of the run is $k = 2.36$.
:::

Now use the law. With no external torque about the axis, $I_{\text{out}}\omega_1 = I_{\text{in}}\omega_2$, so $k = I_{\text{out}}/I_{\text{in}}$. Write $I_0$ for the moment of inertia of the chair and your body with the arms in, and $I_0 + I_\mathrm{a}$ with the arms out: $I_\mathrm{a}$ is what your arms add when they are out. The two bottles of mass $m_\mathrm{b}$ add $I_\mathrm{b,out} = 2m_\mathrm{b} r_{\text{out}}^2$ with the arms out and $I_\mathrm{b,in} = 2m_\mathrm{b} r_{\text{in}}^2$ with the arms in. So
$$ k_\mathrm{A} = \frac{I_0 + I_\mathrm{a}}{I_0}, \qquad k_\mathrm{B} = \frac{I_0 + I_\mathrm{a} + I_\mathrm{b,out}}{I_0 + I_\mathrm{b,in}} . $$
Put $I_0 + I_\mathrm{a} = k_\mathrm{A} I_0$ from the first equation into the second, and solve for $I_0$:
<!-- phb:allow U003 k_B is the mean ratio of the runs B here, not the Boltzmann constant -->
$$ I_0 = \frac{I_\mathrm{b,out} - k_\mathrm{B} I_\mathrm{b,in}}{k_\mathrm{B} - k_\mathrm{A}}, \qquad I_\mathrm{a} = (k_\mathrm{A} - 1)I_0 . $$ {#eq:chair-p}
With $I_0$ and $I_\mathrm{a}$, predict $k_\mathrm{C}$ for the $\qty{0.5}{L}$ bottles. Then make run C.

*A sample record.* The table gives the result of nine simulated runs. The numbers come from a model of such runs with random errors, as the record of the opening. They are not a measurement. Make your own runs and use your own numbers. The model uses $r_{\text{out}} = \qty{0.75}{m}$, $r_{\text{in}} = \qty{0.20}{m}$ and bottles of $\qty{1.50}{kg}$ and $\qty{0.50}{kg}$, and the person does not reach the same place in each run.

| Run | Bottles | $\omega_1$ (rad/s) | $\omega_2$ (rad/s) | $k$ |
| --- | --- | --- | --- | --- |
| A1 | none | 1.71 | 2.96 | 1.728 |
| A2 | none | 1.68 | 2.89 | 1.719 |
| A3 | none | 1.78 | 3.01 | 1.695 |
| B1 | $\qty{1.5}{L}$ | 1.99 | 4.62 | 2.321 |
| B2 | $\qty{1.5}{L}$ | 1.88 | 4.43 | 2.356 |
| B3 | $\qty{1.5}{L}$ | 1.95 | 4.49 | 2.301 |
| C1 | $\qty{0.5}{L}$ | 1.79 | 3.46 | 1.930 |
| C2 | $\qty{0.5}{L}$ | 1.74 | 3.34 | 1.917 |
| C3 | $\qty{0.5}{L}$ | 1.79 | 3.44 | 1.924 |

The means are $k_\mathrm{A} = 1.714 \pm 0.010$ and $k_\mathrm{B} = 2.326 \pm 0.016$. The bottles of $\qty{1.50}{kg}$ give $I_\mathrm{b,out} = \qty{1.688}{kg m^2}$ and $I_\mathrm{b,in} = \qty{0.120}{kg m^2}$. @eq:chair-p then gives $I_0 = \qty{2.30(7)}{kg m^2}$ and $I_\mathrm{a} = \qty{1.64}{kg m^2}$. For the bottles of $\qty{0.50}{kg}$, $I_\mathrm{b,out} = \qty{0.563}{kg m^2}$ and $I_\mathrm{b,in} = \qty{0.040}{kg m^2}$, and the prediction is
$$ k_\mathrm{C} = \frac{I_0 + I_\mathrm{a} + I_\mathrm{b,out}}{I_0 + I_\mathrm{b,in}} = 1.925 \pm 0.009 . $$
The three runs C give $1.924 \pm 0.004$. The prediction and the measurement agree within their uncertainties, as @fig:chair-lab-ratios shows.

::: figure fig:chair-lab-ratios {fig=m1-09-chair-lab-ratios width=1}
The ratio $k = \omega_2/\omega_1$ of each run of the simulated record (dots) and the mean of each kind of run with its error bar. Runs A and B fix $I_0$ and $I_\mathrm{a}$. The band is the prediction for run C with its uncertainty, made before run C. The three runs C fall in the band.
:::

*Your record.* Make the same table with your own runs. Does your $k_\mathrm{C}$ agree with your prediction within the combined uncertainty? A difference of a few percent is common, and it has three main causes. The friction torque of the bearing acts during the pull, so it lowers each ratio by about 1 percent. Your arms may not go to the same place in each run. And the bottles are not points: water of $\qty{1.5}{kg}$ in a bottle of $\qty{9}{cm}$ across adds about $\qty{0.0015}{kg m^2}$ of its own. Which of these can you test? @exr:chair-lab-result uses your values of $I_0$ and $I_\mathrm{a}$.

*Doubts.* The model takes your body and the chair as one rigid body in each position, and the change of shape as quick. If you lean or turn your head during the pull, $I_0$ changes. A person who turns fast can feel dizzy, and dizzy people move. Keep the speed low.

::: safety
Start slowly, at one turn in three seconds or slower: the pull makes the chair turn more than twice as fast. Your helper starts and stops the chair by hand and stands beside it all the time, ready to hold the back of the chair. Clear the floor around the chair. Keep the bottles closed and hold them firmly; do not throw or swing them. Stop at once if you feel dizzy or sick, and wait until you feel well before you stand up. Do not use a chair with a tall back that tips easily.
:::
:::
