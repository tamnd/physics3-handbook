---
title: "Lab: the efficiency of stepping"
---

The lab of this chapter measures the efficiency of your own muscles. You step up onto a stair and down again for three minutes, and the work of lifting your body is easy to find. The energy used is harder. A mask for the oxygen of @sec:bdy-heart-and-breath is not found at home, so we use the heart rate instead, calibrated with two activities of known MET value.

::: lab lab:bdy-step-test (The efficiency of stepping, by the heart rate) {kind=home kit=phone}
*Goal.* Find the mechanical power of stepping, the metabolic power above rest, and the net efficiency of the muscles.

*Kit.* A stair or a sturdy step of 20 to $\qty{30}{cm}$ height, and a tape measure. A bathroom scale. A phone with a metronome app and a heart-rate app that reads the pulse with the camera and the flash. Instead of the app, a watch with a second hand to count the pulse at the wrist. A level path of at least $\qty{100}{m}$, and a timer.

::: safety
Use a step that does not slide or tip, and wear shoes with a firm sole. Keep a rail or a wall within reach. Stop at once if you feel pain in the chest, dizziness, or a shortness of breath that is more than you expect. If you have a heart or lung condition, or a doctor has told you to limit hard exercise, do not do the stepping: work through the sample record below instead. The test is a moderate effort for a healthy adult, not a test of fitness or of health.
:::

*Method.* @fig:bdy-lab-setup shows the set-up. Weigh yourself in the clothes and shoes of the test, and measure the height $h$ of the step.

1. *Rest.* Sit quietly for five minutes, then measure the heart rate $f_\mathrm{rest}$ while still seated.
2. *Walk.* Walk briskly on the level path for three minutes at $\qty{100}{m}$ a minute, $\qty{6.0}{km/h}$. Measure the heart rate $f_\mathrm{walk}$ at once when you stop. Sit and rest until your heart rate is back near $f_\mathrm{rest}$.
3. *Step.* Set the metronome to 96 beats a minute. On four beats step up with one foot, up with the other, down with the first, down with the other. That is 24 climbs a minute. Step for three minutes, 72 climbs, then stand still and measure the heart rate $f_\mathrm{step}$ at once.
4. *Recovery.* Sit down and measure the heart rate every $\qty{30}{s}$ for the first two minutes, and then every minute up to five minutes.

To measure the heart rate, hold a fingertip on the camera and the flash for $\qty{15}{s}$. The light that comes back through the finger grows dimmer at each beat, when blood fills the small vessels (@fig:bdy-lab-ppg). Or count the pulse at the wrist for $\qty{15}{s}$ and multiply by 4.

::: figure fig:bdy-lab-setup {fig=b1-04-lab-setup width=0.8}
The step lab. A person of mass $m$ steps up onto a step of height $h = \qty{0.25}{m}$ and down again, to a metronome at 96 beats a minute. Four beats make one climb, so there are 24 climbs a minute for three minutes. A phone with a fingertip on the camera reads the heart rate after the stepping.
:::

*Analysis.* Each climb lifts the body by $h$, so the work of $N$ climbs is $W = N m \const{g} h$, and the mechanical power over the time $t$ of stepping is $P_\mathrm{mech} = W/t$. The steps down do no work on the outside; the muscles brake the body, and that costs energy too.

The heart rate is not a power, so we calibrate it. Take, as a model, a straight line between the heart rate and the metabolic power, through two points of known MET value [@pacompendium2024]. Sitting quietly is 1.0 MET, and brisk walking on the level at 5.6 to $\qty{6.3}{km/h}$ is 4.8 MET. With @eq:bdy-met the two points are $P_\mathrm{rest} = 1.162 \times 1.0\, m\ \unit{W/kg}$ and $P_\mathrm{walk} = 1.162 \times 4.8\, m\ \unit{W/kg}$. The metabolic power above rest during the stepping is then
$$ P_\mathrm{net} = (P_\mathrm{walk} - P_\mathrm{rest}) \frac{f_\mathrm{step} - f_\mathrm{rest}}{f_\mathrm{walk} - f_\mathrm{rest}} , $$ {#eq:bdy-step-net}
and the net efficiency of stepping is $\eta_\mathrm{net} = P_\mathrm{mech}/P_\mathrm{net}$, by @eq:bdy-efficiency with the energy used at rest taken away.

Two kinds of error enter $P_\mathrm{net}$. Each heart rate has an error, about 2 per minute for a camera app, which is a model value; a pulse counted for $\qty{15}{s}$ has steps of 4 per minute. And the MET values are means over many adults [@herrmann2024]; take an error of 10 percent for each, as a model value. The errors are independent, so their relative sizes add in squares.

*Sample record.* The record below is simulated, not measured. It is for a model person of $\qty{70}{kg}$ on a step of $h = \qty{0.25}{m}$, with the heart rates rounded to whole beats a minute. Use it to test your analysis before you take your own data.

| Stage | Heart rate (1/min) |
| --- | --- |
| rest, seated | 68 |
| after 3 min of brisk walking | 112 |
| after 3 min of stepping | 124 |

Work. The 72 climbs do $W = 72 \times \qty{70}{kg} \times \const{g} \times \qty{0.25}{m} = \qty{12.36}{kJ}$ in $\qty{180}{s}$, so $P_\mathrm{mech} = \qty{68.7}{W}$.

Calibration. For $\qty{70}{kg}$, $P_\mathrm{rest} = \qty{81.3}{W}$ and $P_\mathrm{walk} = \qty{390.4}{W}$. The difference, $\qty{309.1}{W}$, belongs to $112 - 68 = 44$ beats a minute, or $\qty{7.025}{W}$ for each beat a minute. The stepping raised the heart rate by $124 - 68 = 56$, so by @eq:bdy-step-net
$$ P_\mathrm{net} = \qty{7.025}{W} \times 56 = \qty{393.4}{W} , $$
and the whole metabolic power was $\qty{81.3}{W} + \qty{393.4}{W} = \qty{474.7}{W}$, or 5.8 MET.

Efficiency. $\eta_\mathrm{net} = \qty{68.7}{W}/\qty{393.4}{W} = 0.1746$.

Uncertainty. Move each heart rate by 2 per minute and see how much $P_\mathrm{net}$ changes. The rate after stepping changes it by $2/56 = 3.57$ percent and the rate after walking by $2/44 = 4.55$ percent. The rate at rest enters both differences, and its two effects nearly cancel: $2 \times (1/44 - 1/56) = 0.0097$, or 0.97 percent. Together they give $\sqrt{3.57^2 + 4.55^2 + 0.97^2} = 5.9$ percent. The MET values give $0.1 \times \sqrt{81.3^2 + 390.4^2}\ \unit{W} = \qty{39.9}{W}$ on the difference of $\qty{309.1}{W}$, or 12.9 percent. In all, $\sqrt{5.9^2 + 12.9^2} = 14.2$ percent, and $P_\mathrm{net} = \qty{393}{W} \pm \qty{56}{W}$. An error of $\qty{5}{mm}$ in $h$ gives 2 percent in the work, so the relative error of the efficiency is $\sqrt{14.2^2 + 2^2} = 14.3$ percent, and $0.1746 \times 0.143 = 0.025$:
$$ \eta_\mathrm{net} = 0.17 \pm 0.03 . $$
The MET values, not the heart rates, set most of the error.

Recovery. @fig:bdy-lab-recovery shows the simulated heart rate after the stepping. It falls from 124 to 102 per minute in the first minute, a drop of 22 per minute, and then more slowly, to 76 after five minutes.

::: figure fig:bdy-lab-ppg {fig=b1-04-lab-ppg width=0.9}
A simulated light signal of a fingertip on the camera of a phone, for $\qty{6}{s}$ at rest. The light grows dimmer at each beat, when blood fills the vessels of the finger. The dots mark seven beats; the six intervals between them last $\qty{5.29}{s}$, so the heart rate is $6 \times \qty{60}{s}/\qty{5.29}{s} = 68$ per minute. The signal is simulated, not measured.
:::

::: figure fig:bdy-lab-recovery {fig=b1-04-lab-recovery width=0.8}
A simulated record of the heart rate $f_\mathrm{H}$ of the step lab, against the time $t$ after the last climb, read every $\qty{30}{s}$ in the first two minutes and then every minute. The rate falls from 124 to 102 per minute in the first minute and is 76 after five minutes. The dashed line is the resting rate of 68 per minute. The record is simulated, not measured.
:::

*Model.* The net efficiency of the sample record, $0.17 \pm 0.03$, is lower than the gross efficiency of about 0.24 of a cyclist at $\qty{200}{W}$ (@sec:bdy-efficiency). A part of the reason is the steps down: the muscles use energy to brake the body, and that energy does no work on the outside. Another part is the calibration. The stepping is 5.8 MET, above the walk at 4.8 MET, so the straight line is used beyond its upper point. The heart rate also rises for other reasons, such as heat, excitement or coffee, so keep these the same in the three stages.

*Questions.* Is your efficiency in the range of the sample record? Repeat the stepping on a step of another height: does $P_\mathrm{mech}$ change in proportion to $h$, and does $\eta_\mathrm{net}$ change? How fast does your heart rate fall in the first minute of recovery, compared with the sample record?
:::

The lab gives two numbers that the exercises use: for the model person of $\qty{70}{kg}$, the stepping does $P_\mathrm{mech} = \qty{68.7}{W}$ of work at a metabolic power of $\qty{474.7}{W}$, and the net efficiency is $0.17 \pm 0.03$. The heart is a usable meter of power only after a calibration, and only to within about 15 percent.
