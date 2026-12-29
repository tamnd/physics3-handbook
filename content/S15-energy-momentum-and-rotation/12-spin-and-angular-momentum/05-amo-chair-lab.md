---
title: "Lab: a swivel chair"
---

Sit on a swivel chair with a bottle of water in each hand, and let a helper set you turning slowly with your arms out. Pull the bottles in to your chest, and the chair turns faster; push them out, and it slows again. A phone on your lap records the angular velocity the whole time, so the readings test @eq:amo-conservation on your own body.

## The phone on your lap

The free app phyphox reads the sensors of a phone [@staacks2018]. Its experiment "Gyroscope (Rotation Rate)" gives the readings of the gyroscope in rad/s [@phyphox-gyroscope]. Its $z$ axis points out of the screen [@phyphox-sensors]. So a phone that lies flat with its screen up reads $\omega_z$, the angular velocity of the chair. Every part of a rigid body turns with the same angular velocity (@sec:rot-angular-velocity). So the phone need not lie on the axis, and your knee will do. The phone must lie flat, though: at a tilt of \qty{10}{°}, every reading is 1.5 per cent low.

The bearing of the chair rubs, so the chair slows a little all the time. So take each reading immediately before and immediately after a pull, less than a second apart. In the \qty{0.8}{s} between two such readings, friction takes away only about 1 per cent of $L$.

## The arms move too

Two bottles of \qty{0.52}{kg} add $B = 2 m r^2$ to $I$. This is \qty{0.51}{kg m^2} at \qty{0.70}{m} and \qty{0.042}{kg m^2} at \qty{0.20}{m}, so the bottles change $I$ by \qty{0.47}{kg m^2}. Each arm, though, has a mass of about \qty{3.5}{kg}, nearly seven times the mass of a bottle. Treat each arm as a rod from the shoulder, \qty{0.18}{m} from the axis, to the hand. Then the arms change $I$ by about \qty{1.2}{kg m^2}, more than twice as much as the bottles do.

So the bottles in one run cannot give $I$. Let $k_\text{b}$ be the ratio $\omega_\text{in}/\omega_\text{out}$ with bottles. A method that leaves out the arms solves $I + B_\text{out} = k_\text{b}(I + B_\text{in})$ for $I$. In a model where $I$ is \qty{3.0}{kg m^2}, $k_\text{b}$ is 1.55, and this method gives only \qty{0.81}{kg m^2}.

A sound method adds runs without bottles, with the same arm motion. Let $I$ be the moment of inertia of the person and chair with the arms in, and $\Delta I$ the extra with the arms out. Without bottles, @eq:amo-conservation gives the ratio $k_0 = (I + \Delta I)/I$, so $I + \Delta I = k_0 I$. With bottles, $k_0 I + B_\text{out} = k_\text{b}(I + B_\text{in})$, and solving for $I$ gives
$$ I = \frac{B_\text{out} - k_\text{b} B_\text{in}}{k_\text{b} - k_0} . $$ {#eq:amo-chair-i}

The bottom of this fraction, $k_\text{b} - k_0$, is small: about 0.15 in the model. Each reading is good to about \qty{0.05}{rad/s}, so each ratio is good to about 0.06. A mean of three runs is good to about 0.04, and the difference of two such means is good to about 0.05. So three runs of each kind give $I$ to about a third, and ten runs of each give it to about a fifth.

## The lab

::: lab lab:amo-chair (A swivel chair) {kind=home kit=phone}
*Goal.* Measure the angular velocity of a swivel chair immediately before and immediately after you pull your arms in, with bottles and without. Find $I$ of the person and chair from @eq:amo-chair-i.

*Kit.* A swivel chair that turns freely, and two bottles of \qty{0.5}{L} of water with closed caps, about \qty{0.52}{kg} each. A phone with phyphox, a tape measure, a helper, and a clear floor at least \qty{2}{m} round the chair.

*Set-up.* Sit upright on the chair, and lay the phone flat on your knee with its screen up, as in @fig:amo-chair. Put a cloth or a non-slip mat under the phone, or tuck it under a band round the leg, so that it cannot slide but still lies flat. Keep your legs still during a run, because they change $I$ too. Measure $r$ from the column of the chair to the middle of a bottle, with your arms out and with the bottles at your chest.

::: figure fig:amo-chair {fig=s15-12-chair width=0.9 interactive=amo-chair}
A person on a swivel chair, with a bottle in each hand (not to scale). (a) Arms out: each bottle is \qty{0.70}{m} from the axis. (b) Arms in: each bottle is \qty{0.20}{m} from the axis. Look at the phone: it lies flat on a knee, away from the axis, with its $z$ axis up.
:::

*Steps.*

1. Write down your prediction. How much faster does the chair turn with your arms in, with bottles and without?
2. In phyphox, open "Gyroscope (Rotation Rate)". Turn the chair slowly counterclockwise by hand, seen from above, and check that $\omega_z$ is positive.
3. Start the recording, or let the helper start it. Then take the bottles and hold them with your arms out. The helper turns the chair to about one turn in \qty{4}{s} and lets go, and you lift your feet.
4. After \qty{3}{s} of turning, pull the bottles to your chest in about half a second, and hold them there for \qty{4}{s}. Then push them out again and hold for \qty{4}{s}. The helper stops the chair, and the recording is stopped after the chair stands still.
5. Do steps 3 and 4 three times. Then do them three times without bottles, with the same arm motion and closed fists.
6. On each trace, read $\omega_\text{out}$ immediately before the jump and $\omega_\text{in}$ immediately after it, and find the ratio $\omega_\text{in}/\omega_\text{out}$.
7. Find the mean ratio $k_\text{b}$ with bottles and the mean ratio $k_0$ without bottles. Put them in @eq:amo-chair-i.

::: safety
A second person stands by the chair to steady it and to stop it. Keep a clear floor at least \qty{2}{m} round the chair, and turn slowly, never faster than one turn in \qty{2}{s}. Hold the bottles firmly, with the caps closed. Lift your feet only while the chair turns slowly, and stop at once if you feel dizzy. Nobody stands up while the chair turns.
:::
:::

## Results

The readings in this section are simulated: a computer made them to show what a lab of this kind gives. The model person and chair have $I = \qty{3.0}{kg m^2}$ with the arms in, and the arms add \qty{1.2}{kg m^2} when they are out. The model chair starts at 1.4 to \qty{1.6}{rad/s}, and a friction torque of \qty{0.10}{N m} takes \qty{0.10}{kg m^2/s} of $L$ each second. A pull takes \qty{0.6}{s}, and the readings come \qty{0.1}{s} before it and \qty{0.1}{s} after it, with a random scatter of about \qty{0.04}{rad/s}. Your own readings will differ.

| Run | Bottles | $\omega_\text{out}$ (rad/s) | $\omega_\text{in}$ (rad/s) | $\omega_\text{in}/\omega_\text{out}$ |
| --- | --- | --- | --- | --- |
| 1 | yes | 1.56 | 2.26 | 1.45 |
| 2 | yes | 1.53 | 2.26 | 1.48 |
| 3 | yes | 1.38 | 2.17 | 1.57 |
| 4 | no | 1.32 | 1.83 | 1.39 |
| 5 | no | 1.39 | 1.91 | 1.37 |
| 6 | no | 1.40 | 2.03 | 1.45 |

: The simulated readings immediately before and immediately after the pull, three runs with bottles and three without. {#tbl:amo-lab-readings}

@fig:amo-lab-plot shows the whole trace of run 1. The mean ratios are $k_\text{b} = 1.50$ and $k_0 = 1.40$. Then @eq:amo-chair-i gives $I = (\qty{0.51}{kg m^2} - 1.50 \times \qty{0.042}{kg m^2})/0.10 = \qty{4.5}{kg m^2}$. The method that leaves out the arms would give $(\qty{0.51}{kg m^2} - 1.50 \times \qty{0.042}{kg m^2})/0.50 = \qty{0.89}{kg m^2}$.

::: figure fig:amo-lab-plot {fig=s15-12-lab-plot width=0.9}
The simulated trace of run 1 of @tbl:amo-lab-readings, one reading every \qty{0.1}{s}. Look at the jump up when the bottles come in, the drop when they go out, and the slow fall between them. The two larger dots are the readings of the table.
:::

## What the lab shows

The chair turns faster each time the bottles come in, and slower each time they go out. Most of the jump comes from the arms: without bottles the ratio is already 1.40, and the bottles add only 0.10 to it.

The difference of 0.10 is good to about 0.05, so it lies anywhere from 0.05 to 0.15. The top of the fraction is \qty{0.447}{kg m^2}, so $I$ lies anywhere from $0.447/0.15$ to $0.447/0.05$, or from about 3 to \qty{9}{kg m^2}. The range is not even about 4.5: as the bottom of a fraction comes near zero, the fraction grows fast, so the upper end of the range is long. The model value of \qty{3.0}{kg m^2} lies just at the lower end of this range. The method that leaves out the arms gives \qty{0.89}{kg m^2}, far below it.

Arms that do not go fully out or fully in lower the ratio. So does a body that leans away from the axis during the pull, and so do feet that touch the floor. If a fault lowers only $k_\text{b}$, the value of $I$ comes out too large. If it lowers both ratios by the same amount, it cancels in the difference. A phone that is not flat reads low by the same share before and after the pull, so the ratio does not change.

The energy grows too. In the model at \qty{1.50}{rad/s}, $I$ falls from 4.71 to \qty{3.04}{kg m^2}, and $L = \qty{7.06}{kg m^2/s}$. By @eq:amo-krot, $K_\text{rot}$ rises from \qty{5.3}{J} to \qty{8.2}{J}, and the arms do \qty{2.9}{J} of work, as in @sec:amo-spin-energy.

::: check chk:amo-chair-lab
1. Why can the phone lie on your knee, away from the axis of the chair?
2. A run reads \qty{1.48}{rad/s} immediately before a pull and \qty{2.20}{rad/s} immediately after it. Find the ratio of the rates, and the share of $I$ that is left after the pull.
3. Two bottles of \qty{0.52}{kg} come in from \qty{0.70}{m} to \qty{0.20}{m}. By how much does their moment of inertia fall?
4. Why do you take the two readings less than a second apart?
5. The chair turns at \qty{1.5}{rad/s} before a pull and \qty{2.3}{rad/s} after it, and $L$ stays the same. By what factor does $K_\text{rot}$ grow?
:::
