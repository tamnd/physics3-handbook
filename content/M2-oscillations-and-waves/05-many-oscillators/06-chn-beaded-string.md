---
title: "Lab: the modes of a beaded string"
---

The beaded string of @sec:chn-matrix is a chain that you can build on a table and see with your eyes. In this lab you put five beads on a stretched [elastic cord]{.idx}, drive each of the five modes by hand, and film the free swing with a phone. You measure the five frequencies and the five shapes, and you compare them with @eq:chn-omega-n and @eq:chn-sine-shape. The plot of the frequencies against the wave number is the dispersion relation of @sec:chn-dispersion, measured. The tables and the graphs of this lab show simulated readings, not a measurement. @fig:chn-lab-setup shows the set-up.

::: figure fig:chn-lab-setup {fig=m2-05-lab-setup width=1}
The set-up, to scale. (a) From the front. The elastic cord is clamped to the backs of two chairs at points $D = \qty{1.20}{m}$ apart, and five beads sit on it \qty{20}{cm} apart. The middle bead hangs about \qty{7}{cm} below the line of the clamps. (b) From above. The phone films the beads from \qty{1}{m} in front of the middle bead. (c) One bead: two nuts of \qty{10}{g} on the cord, held by a tight cable tie on each side. The thin safety line runs through the nuts beside the cord.
:::

## The design

The ends are clamped, so the beads form a chain with fixed ends, @eq:chn-fixed-ends. Take the tension $F_\mathrm{T} = \qty{2.4}{N}$, the spacing $a = \qty{0.20}{m}$ and the bead mass $m = \qty{20.6}{g}$. Then $\kappa = F_\mathrm{T}/a = \qty{12}{N/m}$ by @eq:chn-string-kappa, and $\omega_0 = \sqrt{\kappa/m} = \sqrt{\qty{12}{N/m}/\qty{0.0206}{kg}} = \qty{24.1}{rad/s}$. With $N = 5$, @eq:chn-omega-n gives $\omega_n = 2\omega_0\sin(n\pi/12)$. For mode 1, $f_1 = 2 \times \qty{24.1}{rad/s} \times 0.2588/2\pi = \qty{1.99}{Hz}$. The factors $\sin(n\pi/12)$ are 0.259, 0.500, 0.707, 0.866 and 0.966, so the five modes lie at 1.99, 3.84, 5.43, 6.65 and \qty{7.42}{Hz}.

The chain model of @sec:chn-matrix leaves out gravity. On this cord the beads hang down, and the cord [sags]{.idx key="sag of a cord"}. The next derivation finds the sag and checks if it is small.

::: derivation der:chn-lab-sag (The sag of five beads)
Let $\theta = mg/F_\mathrm{T}$. At rest each bead hangs in its weight $mg$ and the pulls of its two pieces of cord. The horizontal part of each pull is $F_\mathrm{T}$, and the vertical parts differ by $mg$, so the slope changes by $\theta$ at each bead. By symmetry the clamps each carry half the weight of the five beads, $2.5\,mg$. So the six pieces have the slopes $2.5\theta$, $1.5\theta$, $0.5\theta$, $-0.5\theta$, $-1.5\theta$ and $-2.5\theta$. The middle bead hangs $a(2.5 + 1.5 + 0.5)\theta$ below the clamps. A piece of length $a$ with the slope $\alpha$ is longer than $a$ by $a\alpha^2/2$. Add the six pieces:
$$ s = 4.5\,a\,\frac{mg}{F_\mathrm{T}}, \qquad \Delta L = 8.75\,a\,\theta^2 = 0.432\,\frac{s^2}{a}. $$ {#eq:chn-lab-sag}
:::

At \qty{2.4}{N} the angle is $\theta = \qty{0.202}{N}/\qty{2.4}{N} = \qty{0.084}{rad}$. The steepest pieces have the slope \qty{0.21}{rad}, about $12^\circ$, and the middle bead hangs $s = \qty{7.6}{cm}$ low (@fig:chn-lab-sag). For angles below \qty{0.21}{rad}, the sine and the angle differ by less than 1 percent, so the chain model holds. But the sag is not small enough to leave out. The cord is $\Delta L = \qty{1.2}{cm}$ longer than $D$, and this extra stretch raises the tension by about 3 percent and the frequencies by 1.5 percent. The higher tension in turn makes the sag a little smaller, \qty{7.4}{cm}. So you measure the sag and correct the tension.

::: figure fig:chn-lab-sag {fig=m2-05-lab-sag width=1}
The cord at rest, with the vertical scale three times the horizontal scale. The slope changes by $\theta = mg/F_\mathrm{T}$ at each bead, so the six pieces have the slopes $2.5\theta$, $1.5\theta$ and $0.5\theta$ and their mirror images. The inset shows the forces on bead 1: its weight and the pulls of the two pieces of cord.
:::

The swing must also stay small. A swing bends the cord, which stretches it and raises the tension. In mode 5 a swing of \qty{1}{cm} makes the cord up to \qty{2.8}{mm} longer and raises the tension by up to 0.7 percent. A swing of \qty{2.5}{cm} raises it by 4 percent. So keep the largest swing under \qty{1}{cm}.

::: lab lab:chn-beaded-string (The modes of a beaded string) {kind=home kit=phone}
*Goal.* Measure the frequencies and the shapes of the five modes of five beads on an elastic cord. Compare them with the chain with fixed ends, @eq:chn-omega-n, and with a smooth string of the same mass per length.

*Kit.* Parts list:

- \qty{2}{m} of round elastic cord of about \qty{2}{mm}, as used for masks and beading;
- ten steel nuts of \qty{10}{g}, size M10;
- ten cable ties of \qty{100}{mm};
- \qty{1.5}{m} of braided fishing line for \qty{10}{kg} or more, as the safety line;
- two chairs with backs of the same height, and about \qty{5}{kg} of books for each seat;
- two G-clamps or strong spring clamps;
- a [kitchen scale]{.idx}, a bag and some rice;
- a tape measure and a fine marker;
- [safety glasses]{.idx} for each person in the room;
- a phone that films in [slow motion]{.idx key="slow-motion video"} at 240 frames per second, and a stand or a pile of books for it;
- a [metronome app]{.idx} or a tone generator, and the free program [Tracker]{.idx} on a computer.

*Set-up.*

1. Lay the cord slack on a table. Mark two end points \qty{80.0}{cm} apart, with about \qty{60}{cm} of cord to spare at each end. Mark five points between them, \qty{13.3}{cm} apart, at 1/6 to 5/6 of the distance. The cord stretches evenly, so these points will be \qty{20.0}{cm} apart when the end marks are \qty{1.200}{m} apart.
2. [Calibrate]{.idx key="calibration!of an elastic cord"} the cord. Clamp it at one end mark to the edge of a shelf, and hang the bag from the other end mark. For bag masses of 100, 200, 300 and \qty{400}{g}, measure the length $l$ between the end marks.
3. Weigh the ten nuts and the ten cable ties together. The tails that you cut off later weigh less than \qty{1}{g}.
4. Make the beads. Thread two nuts onto the cord at each of the five inner marks. Pull a cable tie tight around the cord on each side of each pair of nuts, and cut off its tail.
5. Thread the safety line through the ten nuts, beside the cord and outside the ties.
6. Put the chairs back to back and the books on the seats. Clamp the cord to the top bars at the end marks, $D = \qty{1.200}{m}$ apart. The cord then carries about \qty{2.4}{N}. Tie the safety line to the two bars with \qty{5}{cm} of slack.
7. Measure the sag $s$ of the middle bead below the line between the clamps.
8. Fix the tape measure along the line of the clamps, as a scale. Put the phone on its stand \qty{1}{m} in front of the middle bead, at its height, with all five beads and the tape in view.

*Method.*

1. Mode $n$. Set the beat to $f_n$ from the design, $60f_n$ beats a minute. A metronome app goes up to about 300 beats a minute. For the faster modes, play two tones together, one of \qty{440}{Hz} and one $f_n$ higher, and drive at the beats that you hear (@sec:cpl-beats).
2. Hold the cord between finger and thumb \qty{5}{cm} from one clamp. Move it up and down by about \qty{2}{mm}, once in each beat, for about \qty{5}{s}. For modes 4 and 5, tap the cord with two fingers in turn. Change the beat a little until the swing grows fastest.
3. Stop when the largest swing is about \qty{8}{mm}, and take your hand away. Film the free swing for at least 10 swings.
4. Do steps 1 to 3 for each of the modes 1 to 5.
5. In Tracker, set the frame rate to 240 frames per second, because a slow-motion file often plays at 30. Set the scale with the tape measure. Track bead 1, which moves in every mode.
6. Read the time $t_{10}$ of 10 swings of bead 1, from one maximum to the tenth maximum after it. In the frame of the largest swing, read the displacement of each bead from its rest position, upward positive.

*Analysis.*

1. Fit $l = l_0 + Mg/k_\mathrm{b}$ to the calibration, and find the band constant $k_\mathrm{b}$ and the slack length $l_0$.
2. Find $\Delta L$ from $s$ with @eq:chn-lab-sag, and the tension $F_\mathrm{T} = k_\mathrm{b}(D + \Delta L - l_0)$.
3. Find $\omega_0$ and the model frequencies from @eq:chn-omega-n, and the measured $f_n = 10/t_{10}$.
4. Plot $f_n$ against $k_n = n\pi/D$, with the curve of @eq:chn-dispersion and the line $f = vk/2\pi$ of a smooth string, $v = \sqrt{F_\mathrm{T}/\mu}$ with $\mu = m/a$.
5. Compare each shape with $\sin(jn\pi/6)$.

::: safety
Wear safety glasses for the whole lab, also during the calibration. The stretched cord stores the energy $\frac12 F_\mathrm{T}$ times its stretch. At \qty{2.4}{N} the stretch is \qty{0.40}{m} and the energy \qty{0.48}{J}. At \qty{4}{N} the stretch is \qty{0.67}{m} and the energy \qty{1.3}{J}, enough to throw a bead at \qty{11}{m/s}. Keep the tension between \qty{1}{N} and \qty{4}{N}, with the clamps 0.97 to \qty{1.47}{m} apart for this cord (@fig:chn-lab-energy). Below \qty{1}{N} the beads sag \qty{18}{cm} and the model fails. Clamp the ends, because a knot in elastic cord slips. The cable ties keep each bead on its piece of cord, and the safety line holds the beads if the cord breaks. Weigh down the chairs, keep your face out of the line of the cord, and check the cord for cuts before each run.
:::
:::

::: figure fig:chn-lab-energy {fig=m2-05-lab-energy width=0.75}
The energy stored in the cord of the lab, $F_\mathrm{T}^2/2k_\mathrm{b}$ with $k_\mathrm{b} = \qty{6.0}{N/m}$, against the tension. The band marks the safe range from \qty{1}{N} to \qty{4}{N}, and the dot the tension of the lab. The energy grows as the square of the tension: at \qty{4}{N} it is almost three times the energy at \qty{2.4}{N}.
:::

## The readings

*Simulated readings.* The tables give [simulated readings]{.idx}, not a measurement. The program of the data set `chn-beaded-string` computed them from the model of this section, with no rounding inside the model. It used $l_0 = \qty{0.800}{m}$, $k_\mathrm{b} = \qty{6.0}{N/m}$, $D = \qty{1.200}{m}$, $m = \qty{20.6}{g}$, the sag of @eq:chn-lab-sag and fixed ends. It added a random error of \qty{2}{mm} to each length and to the sag, one of \qty{0.006}{s} to each time of 10 swings, and one of \qty{0.7}{mm} to each displacement. A real run should take their place, and the doubts of the chapter ask for one. Make your own runs and use your own numbers.

The calibration gave the lengths $l = 0.961$, 1.125, 1.292 and \qty{1.449}{m} for $M = 100$, 200, 300 and \qty{400}{g} (@fig:chn-lab-calibration). The five beads weigh \qty{103}{g} together, so $m = \qty{20.6}{g}$, and the middle bead hangs $s = \qty{7.3}{cm}$ low.

::: figure fig:chn-lab-calibration {fig=m2-05-lab-calibration width=0.75}
The calibration of the cord: simulated, not a measurement. The length between the end marks against the weight $Mg$ of the bag, with the line of the fit. The slope is $1/k_\mathrm{b}$, and the line meets the axis at the slack length $l_0$. The arrow marks the tension in the lab.
:::

| $n$ | $t_{10}$ (s) | $y_1$ (mm) | $y_2$ (mm) | $y_3$ (mm) | $y_4$ (mm) | $y_5$ (mm) |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 4.944 | 4.8 | 7.1 | 8.9 | 6.6 | 4.3 |
| 2 | 2.564 | 7.5 | 8.1 | -0.9 | -8.2 | -7.5 |
| 3 | 1.815 | 7.7 | 1.5 | -8.0 | -0.4 | 8.1 |
| 4 | 1.478 | 7.7 | -8.2 | 1.4 | 8.0 | -7.9 |
| 5 | 1.332 | 5.4 | -7.1 | 7.6 | -5.2 | 3.0 |

@fig:chn-lab-track shows the track of bead 1 in the free swing of mode 3. The swing keeps one frequency and dies out slowly, so the start was a clean mode.

::: figure fig:chn-lab-track {fig=m2-05-lab-track width=1}
The track of bead 1 in the free swing of mode 3: simulated, not a measurement. The two marks are 10 swings apart, $t_{10} = \qty{1.815}{s}$. The swing shrinks slowly, because the cord and the air take energy away.
:::

## The analysis

The fit gives $k_\mathrm{b} = \qty{6.01(5)}{N/m}$ and $l_0 = \qty{0.799(4)}{m}$, so a straight cord would carry $k_\mathrm{b}(D - l_0) = \qty{2.41}{N}$. The sag gives $\theta = s/(4.5a) = \qty{0.081}{rad}$ and $\Delta L = \qty{1.15}{cm}$ by @eq:chn-lab-sag. So $F_\mathrm{T} = \qty{2.481(10)}{N}$, 3 percent more. Then $\kappa = \qty{12.41}{N/m}$, $\omega_0 = \qty{24.54}{rad/s}$ and $\omega_0/\pi = \qty{7.81}{Hz}$, with an uncertainty of 0.3 percent from $F_\mathrm{T}$ and $m$. A time of 10 swings is good to \qty{0.006}{s}, about one frame at each end. The numbers in brackets are the uncertainties in the last digits.

| $n$ | $k_n$ (rad/m) | $f_n = 10/t_{10}$ (Hz) | model $f_n$ (Hz) | $f_n/f_1$ | $\sin(n\pi/12)/\sin(\pi/12)$ | string $nv/2D$ (Hz) |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 2.62 | 2.023(2) | 2.022(6) | 1 | 1 | 2.05 |
| 2 | 5.24 | 3.900(9) | 3.906(12) | 1.928 | 1.932 | 4.09 |
| 3 | 7.85 | 5.510(18) | 5.523(18) | 2.724 | 2.732 | 6.14 |
| 4 | 10.47 | 6.766(27) | 6.765(22) | 3.345 | 3.346 | 8.18 |
| 5 | 13.09 | 7.508(34) | 7.545(24) | 3.712 | 3.732 | 10.2 |

Each measured frequency agrees with the model within one [combined uncertainty]{.idx key="uncertainty!combined"} (@fig:chn-lab-results). The ratios $f_n/f_1$ agree with the sine ratios within 0.6 percent, and they need neither the tension nor the mass. The smooth string, with $v = \sqrt{F_\mathrm{T}/\mu} = \qty{4.91}{m/s}$, gives the right $f_1$ but puts mode 5 at \qty{10.2}{Hz}. The beads ring at \qty{7.5}{Hz}, 27 percent lower. The points bend over toward the cut-off $\omega_0/\pi = \qty{7.81}{Hz}$ at $k = \pi/a$. This is the dispersion relation of a real chain, measured. Chapter 6 takes the limit of many small beads, where the curve becomes the line of the string.

::: figure fig:chn-lab-results {fig=m2-05-lab-results width=1}
The results of the simulated runs, not a measurement. (a) The five measured frequencies against the wave number $k_n = n\pi/D$. The curve is the dispersion relation @eq:chn-dispersion of the chain. The dashed line is a smooth string of the same mass per length and tension. The curve ends at the cut-off. (b) The measured frequency minus the model, with the error bars of the two combined.
:::

The shapes agree as well (@fig:chn-lab-shapes). Mode $n$ changes sign $n - 1$ times. Some beads sit at the nodes of the sine: bead 3 in modes 2 and 4, and beads 2 and 4 in mode 3. They move \qty{1.5}{mm} or less. A fit of $A\sin(jn\pi/6)$ to each row leaves an rms difference of 0.5 to \qty{1.0}{mm}, about the error of a reading.

::: figure fig:chn-lab-shapes {fig=m2-05-lab-shapes width=1}
The shapes of the five modes in the frame of the largest swing: simulated, not a measurement. The dots are the five beads with their error bars, and the curve is the fitted sine $A\sin(n\pi x/D)$ between the clamps.
:::

## The uncertainty

The model leaves out three effects that the simulated readings do not show. First, a sagged elastic cord stiffens the symmetric modes 1, 3 and 5, because their swing changes the length of the cord at first order. For this sag the estimate is about 1 percent for mode 1 and much less for modes 3 and 5. Second, the cord has a mass of about \qty{2}{g}, against \qty{103}{g} of beads, and this lowers all the frequencies by up to 1 percent. Third, a real elastic cord is not linear and [creeps]{.idx key="creep of rubber"} under load. So repeat the calibration after the runs, and use the mean of the two values of $k_\mathrm{b}$.

*Your record.* Make the two tables and the two graphs. A real run should show mode 1 about 1 percent above the model, from the first effect. If it lies further off, measure the sag again and repeat the calibration. If a frequency disagrees and its track changes in size as it swings, two modes were mixed: drive again closer to the beat. The symbols $k_\mathrm{b}$, $l_0$, $l$, $M$, $D$, $s$, $\theta$, $\Delta L$ and $t_{10}$ are local to this lab.
