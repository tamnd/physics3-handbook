---
title: "Lab: a phone on a cord"
---

A car at $\qty{30}{m/s}$ raises the pitch of its horn by about 10 percent while it comes toward you. You cannot drive a car past a microphone at a known speed in your kitchen, but you can swing a phone on a cord. In this lab one phone plays a steady tone while it moves on a circle round you, and a second phone records the tone from a few metres away. The shift gives the speed of the phone, by @eq:wsp-doppler. A tape measure and a stopwatch give the same speed from the size of the circle and the time of one turn. The two numbers test the formula. The tables and the graphs of this lab show simulated readings, not a measurement.

::: lab lab:wsp-doppler-swing (A phone on a cord) {kind=home kit=phone}
*Goal.* Measure the largest and the smallest frequency that a fixed phone hears from a phone that moves on a circle. Find the speed $u_\mathrm{D}$ of the moving phone from the shift, and compare it with the speed $u_\mathrm{circ} = 2\pi r/T$ from the radius $r$ of the circle and the period $T$.

*Kit.* Two phones with the free app [phyphox]{.idx}. A padded pouch for a phone that closes with a zip. About $\qty{1.2}{m}$ of strong cord, for example braided nylon cord for $\qty{20}{kg}$ or more. A tape measure. A thermometer, or the temperature from a weather report. A box or a stool. A helper with a stopwatch, for example a third phone. An open space outdoors, such as a lawn, at least $\qty{8}{m}$ across.

*Set-up.* @fig:wsp-lab-setup shows the set-up to scale.

1. Tie the cord firmly to the loop of the pouch. Test the knot: hang a bag of $\qty{5}{kg}$ from the cord for one minute. During the lab the cord pulls with about $\qty{10}{N}$, the weight of $\qty{1}{kg}$, so the test has a margin of five.
2. On phone A, open the tone generator of phyphox and set it to $\qty{4000}{Hz}$, at a volume that you can hear well from $\qty{4}{m}$ but no louder than normal talk. Put phone A in the pouch and close it.
3. Mark the place where you will stand. Put the box $D = \qty{4.0}{m}$ from the mark and phone B on the box, with its microphone toward the mark. On phone B, open an experiment that shows the frequency of the loudest tone against time, for example the Doppler experiment of phyphox.
4. Hold the end of the cord in both hands with straight arms in front of you. When you turn on the spot, your arms and the cord make one nearly straight line from the axis of your body. Measure the length $\ell$ of this line. It is the distance from your breastbone to your hands, plus $\qty{0.10}{m}$ from the breastbone to the axis of the body, plus the cord from your hands to the middle of the pouch. Aim for $\ell$ near $\qty{1.5}{m}$. Your estimate of the axis is good to about $\qty{5}{cm}$.
5. Read the temperature $\theta$ of the air. The speed of sound in dry air is $\qty{331}{m/s}$ at $\qty{0}{°C}$ and grows by $\qty{0.60}{m/s}$ for each degree [@cramer1993], so $v = \qty{340}{m/s}$ at $\qty{15}{°C}$. An error of 2 degrees changes $v$ by $\qty{1.2}{m/s}$.

::: figure fig:wsp-lab-setup {fig=m2-11-lab-setup width=1.0}
The set-up, to scale, for a person of $\qty{1.75}{m}$ who turns once in $\qty{1.46}{s}$. (a) From above. The two dashed lines from the recording phone L touch the circle. At these two points the phone on the cord moves straight toward L or straight away from it. (b) From the side. The arms and the cord make one line of length $\ell$ at the angle $\theta_\mathrm{c}$ below the horizontal. The faster you turn, the smaller $\theta_\mathrm{c}$ becomes.
:::

*Method.*

1. Put the two phones side by side and record the tone of phone A for $\qty{10}{s}$ with phone B. Read the frequency $f$. The clocks of two phones differ a little, so $f$ is often a few tenths of a hertz from $\qty{4000}{Hz}$.
2. Put phone A in the pouch. Start the recording on phone B. Stand on your mark and hold the cord as in step 4 of the set-up. Turn on the spot, slowly at first, until the pouch moves on a steady circle below the height of your head.
3. When the turns are steady, your helper times ten turns with the stopwatch. Turn for about fifteen turns in all, then slow down and stop. Rest until you no longer feel dizzy.
4. Make two more runs, one slower and one faster. Keep the turns steady in each run.
5. On the graph of each run, find the steady part. Read the five largest values $f'_\mathrm{max}$ and the five smallest values $f'_\mathrm{min}$, one of each from each turn.

*Analysis.* In each turn the phone moves once straight toward L and once straight away from L, at the two points of @fig:wsp-lab-setup (a). This is true for any $D$ larger than $r$. At these points the whole speed $u$ of the phone lies along the line of sight, and L is at rest, so @eq:wsp-doppler with $v_\mathrm{obs} = 0$ gives $f'_\mathrm{max} = f v/(v - u)$ and $f'_\mathrm{min} = f v/(v + u)$. Turn both upside down: $1/f'_\mathrm{min} - 1/f'_\mathrm{max} = 2u/(fv)$ and $1/f'_\mathrm{min} + 1/f'_\mathrm{max} = 2/f$. Divide the first by the second, and solve the second for $f$:
$$ u_\mathrm{D} = v\,\frac{f'_\mathrm{max} - f'_\mathrm{min}}{f'_\mathrm{max} + f'_\mathrm{min}}, \qquad f = \frac{2f'_\mathrm{max}f'_\mathrm{min}}{f'_\mathrm{max} + f'_\mathrm{min}}. $$ {#eq:wsp-lab-speed}
The first formula does not need $f$. The second is a test: it must give the tone of step 1 of the method.

The radius of the circle is not $\ell$, because the cord hangs below the horizontal. The pull $F_\mathrm{T}$ of the cord carries the weight $mg$ of the phone and gives it the acceleration $\omega^2 r$ toward the axis, with $\omega = 2\pi/T$ and $r = \ell\cos\theta_\mathrm{c}$. So $F_\mathrm{T}\sin\theta_\mathrm{c} = mg$ and $F_\mathrm{T}\cos\theta_\mathrm{c} = m\omega^2\ell\cos\theta_\mathrm{c}$. The second equation gives $F_\mathrm{T} = m\omega^2\ell$, and the first then gives
$$ \sin\theta_\mathrm{c} = \frac{gT^2}{4\pi^2\ell}, \qquad u_\mathrm{circ} = \frac{2\pi\ell\cos\theta_\mathrm{c}}{T}. $$ {#eq:wsp-lab-circle}
Here $\theta_\mathrm{c}$, $u_\mathrm{D}$ and $u_\mathrm{circ}$ are local to this lab. The model takes the arms and the cord as one straight line from the axis, and it neglects the mass of the arms and the drag of the air on the pouch.

1. For each run, find the means of the five values of $f'_\mathrm{max}$ and of $f'_\mathrm{min}$, and the uncertainty of each mean: the standard deviation of the five values divided by $\sqrt{5}$.
2. Find $u_\mathrm{D}$ and $f$ from @eq:wsp-lab-speed. Compare $f$ with step 1 of the method.
3. Find $T$ from the time of ten turns, then $\theta_\mathrm{c}$, $r$ and $u_\mathrm{circ}$ from @eq:wsp-lab-circle.
4. Find the uncertainty of $u_\mathrm{circ}$ from $\qty{5}{cm}$ on $\ell$ and $\qty{0.2}{s}$ on the time of ten turns, and the uncertainty of $u_\mathrm{D}$ from the means and from $v$.
5. Plot $u_\mathrm{D}$ against $u_\mathrm{circ}$ for the three runs, with the line $u_\mathrm{D} = u_\mathrm{circ}$.

*Simulated readings.* The two tables give simulated readings for three runs, not a measurement. They were computed from the model of the analysis for $\ell = \qty{1.50}{m}$, $D = \qty{4.0}{m}$, $v = \qty{340}{m/s}$ and a tone of $\qty{4000.6}{Hz}$. A random error of $\qty{0.15}{s}$ was added to each time of ten turns, and one of $\qty{1.5}{Hz}$ to each frequency. Make your own runs and use your own numbers. With the phones side by side, phone B reads $f = \qty{4000.6}{Hz}$.

| Run | ten turns (s) | $f'_\mathrm{max}$ (Hz) | $f'_\mathrm{min}$ (Hz) |
| --- | --- | --- | --- |
| 1 | 17.8 | 4054, 4055, 4052, 4051, 4053 | 3950, 3951, 3947, 3947, 3950 |
| 2 | 14.6 | 4076, 4075, 4073, 4073, 4077 | 3930, 3929, 3928, 3930, 3930 |
| 3 | 11.9 | 4092, 4093, 4093, 4094, 4093 | 3910, 3914, 3911, 3913, 3911 |

@fig:wsp-lab-spectrogram shows the [spectrogram]{.idx} that phone B would show in run 2. Each column is the spectrum of a short piece of sound, and the dark band is the tone. @fig:wsp-lab-trace shows the same run as the app shows it: one frequency each $\qty{0.04}{s}$. The frequency goes up and down once in each turn. On the curve of the model, the fall from $f'_\mathrm{max}$ to $f'_\mathrm{min}$ takes $\qty{0.56}{s}$ and the rise takes $\qty{0.90}{s}$, together the period $T = \qty{1.46}{s}$ of the table. After the point of $f'_\mathrm{max}$ the phone passes the near side of the circle, where the line of sight turns fast. After the point of $f'_\mathrm{min}$ it passes the far side, where the line of sight turns slowly.

::: figure fig:wsp-lab-spectrogram {fig=m2-11-lab-spectrogram width=1.0}
The spectrogram of run 2, computed from a simulated sound, not recorded. Darker means louder, in steps of 6 dB. The dashed lines are the largest and the smallest frequency of the model and the tone $f$. The band is wide because each column uses $\qty{0.128}{s}$ of sound.
:::

::: figure fig:wsp-lab-trace {fig=m2-11-lab-trace width=1.0 interactive=wsp-swing-doppler}
The frequency against time in run 2, as the app shows it: simulated readings, not a measurement. The curve is the model with the speed $u_\mathrm{D}$ from the shift and the period from the count. Look at the shape: the frequency falls faster than it rises.
:::

The analysis gives this table.

| Run | $T$ (s) | $\theta_\mathrm{c}$ | $r$ (m) | $u_\mathrm{circ}$ (m/s) | $f'_\mathrm{max}$ (Hz) | $f'_\mathrm{min}$ (Hz) | $f$ (Hz) | $u_\mathrm{D}$ (m/s) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 1.78 | $31.7^\circ$ | 1.28 | 4.51(23) | 4053.0(7) | 3949.0(8) | 4000.3 | 4.42(5) |
| 2 | 1.46 | $20.7^\circ$ | 1.40 | 6.04(25) | 4074.8(8) | 3929.4(4) | 4000.8 | 6.18(4) |
| 3 | 1.19 | $13.6^\circ$ | 1.46 | 7.70(31) | 4093.0(3) | 3911.8(7) | 4000.3 | 7.70(4) |

The value of $f$ from each run lies within $\qty{0.3}{Hz}$ of the reading at rest, $\qty{4000.6}{Hz}$. @fig:wsp-lab-speeds plots $u_\mathrm{D}$ against $u_\mathrm{circ}$. The two speeds agree within the uncertainty of $u_\mathrm{circ}$ in each run: the differences are $\qty{-0.09}{m/s}$, $\qty{0.14}{m/s}$ and $\qty{0.00}{m/s}$. The mean of the three ratios $u_\mathrm{D}/u_\mathrm{circ}$ is 1.00.

::: figure fig:wsp-lab-speeds {fig=m2-11-lab-speeds width=0.6}
The speed from the shift against the speed from the circle, for the three runs of the simulated readings, not a measurement. The dashed line is $u_\mathrm{D} = u_\mathrm{circ}$. Compare the error bars: the shift gives the speed five times more precisely than the tape and the stopwatch do.
:::

The shift is the better measurement. The uncertainty of $u_\mathrm{D}$ is less than 1 percent. It comes from the scatter of the readings and, a little less, from the temperature. The uncertainty of $u_\mathrm{circ}$ is 4 to 5 percent, and most of it comes from $\ell$: nobody knows exactly where the axis of a turning body is. The correction for the angle of the cord is not small. In run 1 it makes $r$ 15 percent smaller than $\ell$. Without it, $u_\mathrm{circ}$ would miss $u_\mathrm{D}$ by much more than its uncertainty. The speed of sound itself is a test of the other kind: if you take $u_\mathrm{circ}$ as known, the same readings give $v$, but only to 4 or 5 percent.

*Your record.* Make the two tables and the graph. If your values of $f'_\mathrm{max}$ in one run scatter by more than about $\qty{5}{Hz}$, your turns were not steady: read the values from a part of the graph where the peaks have the same height. If the graph shows two bands, or jumps between two values, a wall or a car near you reflects the tone: move further into the open. If $u_\mathrm{D}$ is less than $u_\mathrm{circ}$ in all runs, check the height of phone B. A phone far above or below the circle sees only a part of each velocity along its line of sight.

*One phone.* With one phone the roles change. Put a small speaker on the box with a tone of $\qty{4000}{Hz}$, and put the phone that records in the pouch. Now the observer moves and the source is at rest. @exr:wsp-lab-one-phone shows that @eq:wsp-lab-speed still gives the speed, and that $f$ is then the mean of $f'_\mathrm{max}$ and $f'_\mathrm{min}$.

::: safety
Test the cord and the knot before each session, and use a pouch that closes. Turn only outdoors, on flat ground with nothing to trip on, and keep the pouch below the height of your head. Keep other people, phone B and the box at more than twice $\ell$ from you, so at least $\qty{3}{m}$. Stop at once if you feel dizzy, and rest between the runs. Keep the tone below the loudness of normal talk.
:::
:::
