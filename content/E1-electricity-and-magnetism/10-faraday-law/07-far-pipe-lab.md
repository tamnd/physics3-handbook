---
title: "Lab: a magnet in a pipe"
---

@sec:far-eddy predicts that a magnet falls through a metal pipe at a terminal speed $v_\text{t}$ that goes as $1/(\sigma w)$, for one magnet and one bore. In this lab you time the same magnet through a copper pipe and an aluminium pipe of the same bore, @fig:far-lab-setup. Then you compare the ratio of the speeds with the ratio of $\sigma w$ for the two pipes. The phone is the clock: the [acoustic stopwatch]{.idx key="phyphox" sub="acoustic stopwatch"} of the app phyphox [@staacks2018] starts at one loud sound and stops at the next.

::: figure fig:far-lab-setup {fig=e1-10-lab-setup width=1}
(a) The set-up. A pipe \qty{1}{m} long stands upright on a ceramic tile, held by a clamp or taped to the leg of a table, with a gap of a few centimetres under it. The phone lies near the foot of the pipe. You tap the top of the pipe with a pen as you let the magnet go; the magnet makes a click when it lands on the tile. (b) A simulated recording of one run, not a measurement: the tap, then the click of the landing about \qty{9}{s} later in a copper pipe.
:::

::: lab lab:far-magnet-pipe (A magnet in a copper pipe and an aluminium pipe) {kind=home kit=phone}
*Kit.* A phone with phyphox. A copper pipe and an aluminium pipe, each about \qty{1}{m} long, with the same inner diameter, about \qty{15}{mm}. A cylinder magnet of neodymium that falls freely through both, about \qty{10}{mm} across, or a stack of disc magnets. A pen, a ceramic tile, a tape measure, a clamp or tape. A plastic tube or a rolled sheet of paper of the same bore, for a check. A vernier caliper if you have one; otherwise a ruler.

*Steps.*

1. Measure the length $L$ of each pipe, its outer diameter and its inner diameter. The wall thickness $w$ is half the difference of the diameters. Measure several places and take the mean. Note the alloy of each pipe if the seller gives it.
2. Stand the copper pipe upright over the tile, with a gap of a few centimetres, so that the magnet falls out onto the tile. Lay the phone near the foot of the pipe.
3. Open the acoustic stopwatch of phyphox. Set the threshold so that a tap of the pen on the pipe starts the clock and a loud noise in the room does not. Try a few taps.
4. Hold the magnet inside the top of the pipe. Tap the top of the pipe with the pen in your other hand, and let the magnet go at the same moment. The click of the magnet on the tile stops the clock. Note the time.
5. Repeat step 4 ten times. Then do the same with the aluminium pipe.
6. Check the clock with the plastic tube: the magnet falls freely, and the time must be close to $\sqrt{2L/g}$, about \qty{0.45}{s} for \qty{1}{m}. The difference tells you how well you start the clock with the pen.
7. Optional. Wind 200 turns of [enamelled wire]{.idx key="enamelled copper wire"} round the middle of the plastic tube, and scrape the ends clean. Join them through a resistor of \qty{1}{k\ohm} to the microphone input of the phone with a headset adapter. Open the audio scope of phyphox and drop the magnet through the tube. You see the emf of @fig:far-coil-pulse: a pulse one way as the magnet enters the coil and the other way as it leaves.

::: safety
Neodymium magnets are strong. Two of them, or a magnet and a steel object, snap together hard: they pinch skin and the magnets can break into sharp pieces. Handle one magnet at a time. Keep the magnets away from pacemakers and other medical implants, from bank cards and from small children, who can swallow them; two swallowed magnets can pull together through the gut and cause serious harm. File or tape the cut ends of the pipes, which can be sharp. In step 7 join nothing but the coil and the resistor to the phone: no battery and no mains. The lab uses no voltage above the few millivolts of the coil.
:::
:::

## The analysis

The magnet reaches its terminal speed within a few millimetres, as @ex:far-pipe-speed shows, so the time $t$ in the pipe gives $v_\text{t} = L/t$ to better than one percent. For each pipe, find the mean time $\bar t$ of the ten runs and the standard deviation $s$ of the times. The uncertainty of the mean is $s/\sqrt{10}$. The ratio of the speeds is
$$ \frac{v_\text{Al}}{v_\text{Cu}} = \frac{L_\text{Al}/\bar t_\text{Al}}{L_\text{Cu}/\bar t_\text{Cu}} . $$
Its relative uncertainty is about the square root of the sum of the squares of the relative uncertainties of the two mean times.

The prediction comes from @ex:far-pipe-speed. For one magnet, $v_\text{t}$ goes as $a^4/(\sigma w)$, where $a$ is the radius of the middle of the wall. So
$$ \frac{v_\text{Al}}{v_\text{Cu}} = \frac{\sigma_\text{Cu}w_\text{Cu}}{\sigma_\text{Al}w_\text{Al}}\left(\frac{a_\text{Al}}{a_\text{Cu}}\right)^4 . $$
Copper for water pipes has the conductivity $\sigma_\text{Cu} \approx \qty{4.9e7}{S/m}$, about 85 percent of pure copper. Aluminium pipes are made of alloys, and their conductivity depends on the alloy: about $\qty{3.2e7}{S/m}$ for the common alloy 6063, and about $\qty{2.5e7}{S/m}$ for 6061. With equal walls and bores, the aluminium pipe should let the magnet fall about 1.5 to 2 times as fast.

@fig:far-lab-ratio shows the prediction. Plot your two speeds against $1/(\sigma w)$, with the factor $(a/a_\text{Cu})^4$ if the bores differ. If the model is right, the two points and the origin lie on one line. Its slope gives the remaining factor $1024Mg/(45\mu_0^2\mu^2)$, from which you can find the moment $\mu$ of your magnet, if you weigh it.

::: figure fig:far-lab-ratio {fig=e1-10-lab-ratio width=0.8}
The prediction for the lab. The terminal speed of the magnet of @ex:far-pipe-speed against $1/(\sigma w)$, for pipes of the same bore, is a line through the origin. The marks show a copper pipe, at $\qty{0.11}{m/s}$, and pipes of the aluminium alloys 6063 and 6061, at $\qty{0.17}{m/s}$ and $\qty{0.21}{m/s}$, all with walls of $\qty{1.0}{mm}$. Your two points must lie on one line through the origin.
:::

## The uncertainty

The largest error of a single run is in the start: the tap of the pen and the release of the magnet are not at the same instant. Step 6 measures this error. A difference of $\qty{0.1}{s}$ is one percent of a fall of $\qty{9}{s}$, so the times in the metal pipes are much less sensitive to it than the free fall. The ten runs average part of it out. The next error is in $w$. A wall of $\qty{1.0}{mm}$ measured with a ruler to $\qty{0.2}{mm}$ has an error of 20 percent, larger than everything else. A caliper reduces it to a few percent. The conductivity of the alloy is the last error: if the seller does not name the alloy, the prediction has a range, not a value. @fig:far-lab-times shows the analysis on simulated readings, not a measurement.

::: figure fig:far-lab-times {fig=e1-10-lab-times width=1}
Simulated readings, not a measurement: the data set `far-pipe-lab`. The model of @ex:far-pipe-speed gives the times, and each run has a random error of \qty{0.10}{s} from the start. (a) Ten runs in each pipe of \qty{1.00}{m}. The line is the mean, and the band is the mean plus or minus $s/\sqrt{10}$. For copper the mean is \qty{9.19}{s}, with the uncertainty \qty{0.04}{s}. For aluminium 6063 it is \qty{6.00}{s}, with the uncertainty \qty{0.02}{s}. (b) The ratio of the speeds, $1.531 \pm 0.008$, against the predictions for the alloys 6063 and 6061. Each band is the error of the prediction when a caliper measures the walls to 3 percent. With a ruler the error of the prediction is 28 percent, and the two bands overlap.
:::

A magnet that touches the wall rubs on it and falls more slowly. If the times of one pipe differ by more than a few percent from run to run, check that the magnet is not tilted or too wide. Do not try a steel pipe: the magnet sticks to it.

::: check chk:far-pipe-lab
1. Why does the time in the copper pipe give the terminal speed, although the magnet starts from rest?
2. Your copper and aluminium pipes have walls of $\qty{1.0}{mm}$ and $\qty{1.5}{mm}$ and the same middle radius $a$. The conductivities are $\qty{4.9e7}{S/m}$ and $\qty{3.2e7}{S/m}$. Predict the ratio $v_\text{Al}/v_\text{Cu}$.
3. Why is a reaction error of $\qty{0.1}{s}$ worse for the check with the plastic tube than for the metal pipes?
:::
