---
title: "Lab: standing waves and the speed of sound"
---

You can see a standing wave on a cord, and you can hear one in a tube. This lab tests the two main results of the chapter with kitchen things. In part one a [small speaker]{.idx key="speaker"} shakes a cord that a bottle of water pulls tight. At certain frequencies the cord swings in loops, and the frequencies give the speed of waves on the cord, which you compare with $\sqrt{F_\mathrm{T}/\mu}$ of Chapter 6. In part two a clear tube stands in a bucket of water, and a steady tone sounds at its mouth. At certain lengths of the air column the tube is loud, and the lengths give the speed of sound. You compare it with the speed that the formula of [Cramer]{.idx key="Cramer, Owen"} gives at the temperature of your room. The tables and the graphs of this lab show simulated readings, not a measurement.

## The cord and the tube {#sec:stw-lab-models}

The cord runs from a fixed point, through a small loop on the cone of the speaker, to a round pencil at the edge of a table, and down to the bottle. The loop moves only a fraction of a millimetre, so it is close to a node, and the pencil is a node. Between them the cord is a string with fixed ends of the length $L$, and @eq:stw-string-frequencies gives its modes. The cord swings strongly when the tone of the speaker is at one of them, $f_n = nv/(2L)$. The mode $n$ shows $n$ loops, so you can count $n$ by eye. A straight line through the points $(n, f_n)$ has the slope $f_1 = v/(2L)$, so
$$ v = 2Lf_1 . $$ {#eq:stw-lab-string}
The tension is the weight of the bottle, $F_\mathrm{T} = mg$, and a kitchen scale gives $m$ and the mass per length $\mu$ of the cord. So you can compare $v$ from the loops with $\sqrt{F_\mathrm{T}/\mu}$ from the scale.

The tube is open at the top, and the water closes it at the bottom. It is a tube closed at one end, as in @eq:stw-closed-tube. Write $L_j$ for the length of the air column from the water to the top of the tube, and $\Delta L$ for the end correction of @sec:stw-end-correction. A tone of the frequency $f$ makes the tube loud when the column with its end correction holds an odd number of quarter wavelengths, $L_j + \Delta L = (2j - 1)\lambda/4$, with $j = 1, 2, 3, \dots$ and $\lambda = v/f$. Write $t_j = (2j - 1)/(4f)$, the time in which sound crosses $2j - 1$ quarter wavelengths. Then
$$ L_j = vt_j - \Delta L . $$ {#eq:stw-lab-tube}
A plot of $L_j$ against $t_j$ is a straight line with the slope $v$, and it cuts the axis $L_j$ at $-\Delta L$. Two neighbouring lengths at one tone differ by $\lambda/2$, and the end correction drops out of their difference.

::: lab lab:stw-string-tube (Loops on a cord and the speed of sound in a tube) {kind=home kit=phone}
*Goal.* Part one: find the frequencies at which a cord swings in $n = 1$ to 6 loops, find $v$ from them with @eq:stw-lab-string, and compare it with $\sqrt{F_\mathrm{T}/\mu}$. Part two: find the lengths at which a tube in water is loud for five tones. Find the speed of sound and the end correction from them with @eq:stw-lab-tube, and compare the speed with the data set `speed-of-sound-air` at the temperature of the room.

*Kit.* A phone with the free app [phyphox]{.idx}, whose [tone generator]{.idx} sets the frequency to \qty{1}{Hz}. A small speaker with a cable, such as a computer speaker, that runs on a battery or on a power bank, with its grille taken off so that you can reach the cone. A cotton bud, a paper clip and tape. A ball of thin nylon cord, such as mason's line. A plastic bottle of \qty{1}{L} with water. A kitchen scale that reads to \qty{1}{g}. A tape measure. A small screw clamp, two pencils and a stack of books. A clear plastic tube about \qty{30}{cm} long with an inner diameter of about \qty{2.5}{cm}, from a hardware store. A bucket that holds at least \qty{30}{cm} of water. A thermometer, or the thermostat of the room. A towel and glasses that protect your eyes.

*Part one, set-up.* @fig:stw-lab-string-setup shows the set-up to scale.

1. Measure off \qty{20.0}{m} of the cord and weigh it. The mass per length $\mu$ is its mass over its length.
2. Fill the bottle, tie a loop of cord round its neck, and weigh the bottle with the loop. Call its mass $m$.
3. Tape the cotton bud upright to the middle of the cone, cut to about \qty{3}{cm}. Bend the paper clip into a small loop and tape it to the top of the bud.
4. Clamp one pencil upright at one end of the table, and lay the speaker on its back \qty{5}{cm} from it. Put the stack of books at the edge of the table, with the second pencil taped along its top edge.
5. Tie the cord to the upright pencil, pass it through the loop and over the pencil on the books, and hang the bottle on it. Set the height of the knot so that the cord runs straight. The loop must not push the cord up or pull it down.
6. Measure $L$, from the loop to the top of the pencil on the books.

::: figure fig:stw-lab-string-setup {fig=m2-08-lab-string-setup width=1}
The cord, the speaker and the bottle, drawn to scale from the side, with the cord in its mode $n = 3$. The height of the loops is drawn ten times larger than in life. Follow the cord from the knot to the bottle, and check that it runs straight through the loop on the speaker.
:::

*Part one, method.*

1. Connect the speaker to the phone and start a tone of \qty{40}{Hz} at a low volume.
2. Raise the frequency slowly. Near \qty{80}{Hz} the cord swings in one loop. Find the frequency at which the loop is widest, and write it down as $f_1$.
3. Go on to two, three and up to six loops, and write down each frequency $f_n$. @fig:stw-lab-loops shows what to look for. Raise the volume a little only if a mode is too weak to see.
4. Go back down through the six modes and read each frequency again. Use the mean of the two readings.

::: figure fig:stw-lab-loops {fig=m2-08-lab-loops width=0.9}
The cord in its first six modes, drawn from the model for the cord of the simulated readings, not photographed. Each mode is drawn at its two extreme positions, with the frequency of the readings beside it. Count the nodes between the two ends of each mode.
:::

*Part one, analysis.*

1. Find $\mu$ and $F_\mathrm{T} = mg$, and then $\sqrt{F_\mathrm{T}/\mu}$ with its uncertainty from the scale.
2. Plot $f_n$ against $n$, and fit a straight line. The intercept should be zero within its uncertainty.
3. Find $v$ from the slope with @eq:stw-lab-string, with its uncertainty from the fit and from $L$.

*Part one, simulated readings.* The numbers below are simulated readings for a cord that stretches by 0.2 percent under the load, with a random error of \qty{1}{Hz} on each frequency. They are not a measurement. The piece of \qty{20.0}{m} has the mass \qty{24}{g}, so $\mu = \qty{1.20}{g/m}$. The bottle has $m = \qty{1.046}{kg}$, and $L = \qty{0.600}{m}$.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| $f_n$ (Hz) | 79 | 151 | 232 | 308 | 384 | 464 |

The tension is $F_\mathrm{T} = mg = (\qty{1.046}{kg})(\const{g}) = \qty{10.26}{N}$. Then $\sqrt{F_\mathrm{T}/\mu} = \sqrt{(\qty{10.26}{N})/(\qty{1.20e-3}{kg/m})} = \qty{92.47}{m/s}$. A scale that reads to \qty{1}{g} gives the \qty{24}{g} of cord to \qty{0.5}{g}, or 2.1 percent. The speed goes as $\mu^{-1/2}$, so its uncertainty is half of that, 1.0 percent, and $\sqrt{F_\mathrm{T}/\mu} = \qty{92.5(10)}{m/s}$. The fit of a line to the six points of the table gives the slope $f_1 = \qty{77.14}{Hz}$ with the uncertainty \qty{0.51}{Hz}, and the intercept \qty{-0.3}{Hz} with the uncertainty \qty{2.0}{Hz}. So @eq:stw-lab-string gives $v = 2(\qty{0.600}{m})(\qty{77.14}{Hz}) = \qty{92.57}{m/s}$. Its uncertainty is 0.66 percent from the slope and 0.33 percent from \qty{2}{mm} on $L$, together 0.74 percent, so $v = \qty{92.6(7)}{m/s}$. @fig:stw-lab-string-fit shows the points and the line.

::: figure fig:stw-lab-string-fit {fig=m2-08-lab-string-fit width=0.6}
The frequency of each mode against the number of loops, for the simulated readings of part one, not a measurement. The line is the fit. Look at where the line meets the axis $f_n$.
:::

The two speeds differ by \qty{0.1}{m/s}, much less than either uncertainty. The loops confirm $v = \sqrt{F_\mathrm{T}/\mu}$ to about one percent, and $f_n = nf_1$ for six modes. The weak point is the scale. A cord that stretches under the load is a little lighter per metre than on the scale, so $v$ comes out a few tenths of a percent faster than $\sqrt{F_\mathrm{T}/\mu}$ from the scale. That is less than the uncertainty here.

*Part two, set-up.* @fig:stw-lab-tube-setup shows the set-up to scale.

1. Fill the bucket with water to \qty{2}{cm} below the rim, and let it stand in the room for some hours. The air in the tube sits over the water, so it takes the temperature of the water.
2. Stick a strip of paper along the tube and mark it every centimetre from the top, or tape the tape measure to it. Measure the inner diameter of the tube, and halve it to get $r$.
3. Tape the speaker of part one to the top of the tube, to one side of the mouth and facing across it, so that it moves with the tube. Lay the phone on the table, at least \qty{1}{m} from the bucket.
4. Read the temperature of the air near the bucket, and write it down.

::: figure fig:stw-lab-tube-setup {fig=m2-08-lab-tube-setup width=1}
The tube in the bucket, drawn to scale, at the second loud length for the tone of \qty{1400}{Hz}. The curve beside the tube is the largest displacement of the air, with its antinode a distance $\Delta L$ above the mouth. The phone stays on the table, away from the water. Find the nodes of the displacement inside the tube.
:::

*Part two, method.*

1. Start a tone of \qty{1000}{Hz} at a volume at which the tone is quiet with the tube out of the water.
2. Lower the tube into the water until only \qty{3}{cm} stands above the surface. Raise it slowly, and listen at about \qty{30}{cm} from the mouth. At one length the tone grows loud. Move the tube up and down through it, and read the length $L_1$ where it is loudest.
3. Raise the tube further, find the next loud length $L_2$, and, if the tube is long enough, $L_3$.
4. Find each length three times, once from below and twice from above, and use the mean.
5. Repeat with the tones \qty{1200}{Hz}, \qty{1400}{Hz}, \qty{1600}{Hz} and \qty{1800}{Hz}.
6. A second phone with the audio amplitude of phyphox, held at the same place each time, can find the loudest length in place of your ear.

*Part two, analysis.*

1. For each length, find $t_j = (2j - 1)/(4f)$, and plot $L_j$ against $t_j$.
2. Fit a straight line. By @eq:stw-lab-tube its slope is $v$ and its intercept is $-\Delta L$.
3. For each tone, find also $v = 2f(L_2 - L_1)$ from the first two lengths, and compare the five values with the fit.
4. Look up the speed of sound at the temperature of the room in the file `extract/speed.csv` of the data set `speed-of-sound-air`, and compare.
5. Compare $\Delta L$ with $0.6r$ of @eq:stw-end-correction.

*Part two, simulated readings.* These are simulated readings for a tube with $r = \qty{13.0}{mm}$, not a measurement. They were computed from @eq:stw-lab-tube with the speed of the data set at \qty{22}{°C} and 50 percent humidity, \qty{345.24}{m/s}, and with $\Delta L = 0.61r$ [@levine1948]. Each length has a random error of \qty{2}{mm}. The room is at \qty{22}{°C}, and the tube is \qty{30}{cm} long, so a third loud length fits only at the two highest tones.

| $f$ (Hz) | $L_1$ (mm) | $L_2$ (mm) | $L_3$ (mm) | $2f(L_2 - L_1)$ (m/s) |
| --- | --- | --- | --- | --- |
| 1000 | 76 | 253 | | 354.0 |
| 1200 | 64 | 206 | | 340.8 |
| 1400 | 55 | 176 | | 338.8 |
| 1600 | 45 | 156 | 262 | 355.2 |
| 1800 | 42 | 136 | 232 | 338.4 |

The five speeds from the first two lengths scatter from \qty{338}{m/s} to \qty{355}{m/s}. An error of \qty{2}{mm} on each of two lengths makes an error of about \qty{3}{mm} on their difference, which is 2 percent of a difference of \qty{140}{mm}. Their mean is \qty{345.4}{m/s}, and the scatter gives it the uncertainty \qty{3.8}{m/s}. The fit of @eq:stw-lab-tube uses all twelve lengths. It gives $v = \qty{345.5(20)}{m/s}$ and $\Delta L = \qty{7.9(10)}{mm}$. @fig:stw-lab-tube-fit shows the fit and the five speeds.

::: figure fig:stw-lab-tube-fit {fig=m2-08-lab-tube-fit width=1}
Simulated readings of part two, not a measurement. (a) The loud lengths against $t_j$, with the fitted line; the inset shows how far each point lies from the line. (b) The speed from the first two lengths at each tone, with its error bar, and the speed from the fit as a grey band. Compare the width of the band with the error bars.
:::

The data set, from the formula of Cramer [@cramer1993], gives \qty{344.52}{m/s} in dry air at \qty{22}{°C}, \qty{345.24}{m/s} at 50 percent humidity and \qty{345.95}{m/s} at 100 percent. The fit agrees with all three, as @fig:stw-lab-sound-speed shows. The whole range of humidity spans \qty{1.4}{m/s}, less than the uncertainty of the fit, so the tube cannot tell dry air from damp air. The temperature matters more. The speed rises by about \qty{0.6}{m/s} for each degree near \qty{22}{°C}, so a thermometer that is wrong by \qty{2}{°C} moves the comparison by about \qty{1.2}{m/s}. The end correction of the fit agrees with $0.6r = \qty{7.8}{mm}$.

::: figure fig:stw-lab-sound-speed {fig=m2-08-lab-sound-speed width=0.9}
The speed of sound in air from the data set `speed-of-sound-air`, computed with the formula of Cramer at sea-level pressure: dry air (ink), 50 percent humidity (grey) and 100 percent humidity (accent). The point with its error bar is the fit of part two at \qty{22}{°C}, from simulated readings. Compare the error bar with the gap between the curves.
:::

*Your record.* Make the two tables and the three graphs. If the intercept of part one is far from zero, you may have missed the first mode. Then each $n$ in your table is one too small, as @exr:stw-lab-loop-count shows. If the loops are lopsided, the loop on the speaker pushes the cord up or down. Set the height of the knot again. In part two, the first length at each tone is the hardest to find, because most of the tube is under the water. If your fit of part two gives a $\Delta L$ that is negative or larger than $r$, check the zero of your scale at the mouth of the tube.

::: safety
Wear glasses: a cord under a load of \qty{10}{N} can snap and whip. Put the towel on the floor under the bottle, and keep your feet clear of it. Keep the volume of the speaker low and raise it only as far as you must. Keep your ears at least \qty{30}{cm} from the speaker and from the mouth of the tube, and stop if a tone hurts your ears. Keep the phone dry. It stays on the table, at least \qty{1}{m} from the bucket, and is not on a charger. Only the speaker on its cable goes near the water, and it must run on a battery or a power bank, never on a plug in the wall. Wipe up spilt water at once.
:::
:::
