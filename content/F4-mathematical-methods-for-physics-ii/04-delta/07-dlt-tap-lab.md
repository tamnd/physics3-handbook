---
title: "Lab: the ring of a glass"
---

The opening asked how a push of almost no length can set a glass ringing for a second. @sec:dlt-response gave the answer: a tap is a kick, and the glass answers with its impulse response, a sum of damped tones. This lab records that answer with a phone. It reads the frequency of each mode from the spectrum of the ring, and its decay time from the fall of its peak. By @eq:dlt-impulse-response, each mode decays as
$$ A(t) = A_0\,e^{-t/\tau} , \qquad \tau = \frac{1}{\gamma} = \frac{2Q}{\omega_0} , $$ {#eq:dlt-mode-decay}
so a straight line through $\ln A$ against $t$ gives $\tau$, and with the frequency it gives $Q$.

## The lab

::: lab lab:dlt-glass-ring (The frequencies and the decay times of a ringing glass) {kind=home kit=phone}
*Goal.* Record the ring of a wine glass after a tap with a pencil. Find the frequencies of its two strongest modes, and the decay time and the quality factor of each from a straight-line fit. Then test what the length of the tap does to the weights of the modes.

*Kit.* A phone with phyphox [@staacks2018], or any app that saves the sound as a WAV file. A thin wine glass on a stem. A pencil with a rubber at its end. A computer with a spreadsheet or a short program that computes a discrete transform, as in Chapter 3. A soft towel and a quiet room.

*Set-up.* Stand the glass on the towel on a table. Put the phone on the table with its microphone about \qty{10}{cm} from the bowl, as in panel (a) of @fig:dlt-opening. Hold the glass by its foot with one hand, so that the bowl is free to ring.

*Steps.*

1. Before you start, write down your prediction. Which end of the pencil brings out the higher notes more, the lead or the rubber?
2. Start the recording. Tap the rim once with the side of the lead tip, and keep still until the ring has died away. Stop the recording.
3. Cut the record to the first \qty{1.0}{s} after the tap. Compute the size of its transform from \qty{0}{Hz} to \qty{3}{kHz}, and read the frequencies of the two strongest peaks.
4. Cut windows of \qty{0.10}{s} from the record, centred at the times $t$ of the tables below. For each window and each mode, read the height of the peak in its transform. Divide every height by the first height of the strongest mode.
5. For each mode fit the straight line $\ln A = a - t/\tau$ by least squares, as in F2. Find $\tau$ and its standard uncertainty from the slope, and the starting amplitude $A_0 = e^a$.
6. Compute $Q = \pi f\tau$ for each mode, and the width $1/\pi\tau$ of its line in hertz.
7. Tap the same place with the rubber end, and repeat steps 4 and 5. Compare the ratio $A_{0,2}/A_{0,1}$ of the starting amplitudes with the ratio after the lead tap.

::: safety
Tap gently, with the force you would use on a door with one finger. A hard blow or a tap on a cracked glass can break it, and the pieces cut. Use a glass that you are allowed to risk, keep the towel under it, and keep children's faces away from the bowl. If the glass breaks, collect the pieces with a brush and a pan, not with your hands.
:::
:::

## Results

The readings in this section are simulated: a computer made them to show what a lab of this kind gives. It used a glass with modes at \qty{880.4}{Hz} and \qty{2311}{Hz}, with the decay times \qty{0.40}{s} and \qty{0.15}{s}. It added $2\,\%$ of noise to each height and a little hum from the room. The spectrum of the first second has its two strongest peaks at \qty{880.4}{Hz} and \qty{2311}{Hz}, in the ratio $2.625$ (@fig:dlt-glass-ring).

The strongest mode, at \qty{880.4}{Hz}, rings long enough to be read every \qty{0.1}{s} for a second:

| $t$ (s) | 0.05 | 0.15 | 0.25 | 0.35 | 0.45 | 0.55 | 0.65 | 0.75 | 0.85 | 0.95 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $A_1$ | 1.000 | 0.786 | 0.635 | 0.485 | 0.361 | 0.290 | 0.223 | 0.177 | 0.133 | 0.107 |

The mode at \qty{2311}{Hz} dies faster, so it is read every \qty{0.05}{s} for half a second:

| $t$ (s) | 0.05 | 0.10 | 0.15 | 0.20 | 0.25 | 0.30 | 0.35 | 0.40 | 0.45 | 0.50 | 0.55 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $A_2$ | 0.414 | 0.309 | 0.213 | 0.154 | 0.104 | 0.083 | 0.052 | 0.041 | 0.028 | 0.020 | 0.014 |

The fits give the slopes $-1/\tau_1 = \qty{-2.514}{s^{-1}}$ with the standard uncertainty \qty{0.022}{s^{-1}}, and $-1/\tau_2 = \qty{-6.784}{s^{-1}}$ with \qty{0.074}{s^{-1}} (@fig:dlt-glass-decay). The points scatter about the lines by $0.020$ and $0.039$ in $\ln A$. So the decay times are $\tau_1 = \qty{0.3977}{s}$ with \qty{0.0035}{s}, and $\tau_2 = \qty{0.1474}{s}$ with \qty{0.0016}{s}. The starting amplitudes are $A_{0,1} = 1.152$ and $A_{0,2} = 0.593$, in the ratio $0.515$.

::: figure fig:dlt-glass-ring {fig=f4-04-glass-ring width=1}
The simulated ring of the lab. (a) The sound against time over \qty{1.0}{s}, drawn as its envelope, with the tap at $t = 0$. (b) The first \qty{10}{ms}, where the fast wiggles of the second mode ride on the first. (c) The size of the transform of the first second on a logarithmic scale. The peaks stand at \qty{880.4}{Hz} and \qty{2311}{Hz}, and the hum of the room at \qty{50}{Hz}.
:::

::: figure fig:dlt-glass-decay {fig=f4-04-glass-decay width=1}
The decay of the two modes. (a) $\ln A$ against $t$ for the mode at \qty{880.4}{Hz} (series 1, dots) and the mode at \qty{2311}{Hz} (series 2, open circles), with the fitted lines. (b) The residuals of the fits in $\ln A$, with the same marks.
:::

With $Q = \pi f\tau$, the strongest mode has $Q_1 = 1100$ with the standard uncertainty $10$, and the second $Q_2 = 1070$ with $12$. Their lines are $1/\pi\tau_1 = \qty{0.800}{Hz}$ and $1/\pi\tau_2 = \qty{2.16}{Hz}$ wide. After the rubber tap the ratio $A_{0,2}/A_{0,1}$ was $0.036$, against $0.515$ after the lead tap.

## What the lab shows

Each mode decays as one exponential, as the impulse response says: the residuals show no curve, only scatter. The two modes have nearly the same $Q$, so the higher one dies faster, in proportion to its period. That is why the ring of a glass ends on its lowest note.

The spectrum of one second cannot show the widths. A window of \qty{1.0}{s} gives the transform in steps of \qty{1.0}{Hz} (Chapter 3), wider than the line of \qty{0.80}{Hz}. The decay gives the width instead, since the line width and the decay time are a transform pair. A line $\gamma/\pi$ hertz wide belongs to the decay $e^{-\gamma t}$. So the fit of $\ln A$ reads the width more finely than the spectrum can.

The rubber tap tests the last part of @sec:dlt-response. A tap of about \qty{1}{ms} has the weights $0.443$ at \qty{880}{Hz} and $0.0275$ at \qty{2311}{Hz}, and the lead tap $0.993$ and $0.951$. The ratio of the starting amplitudes should then fall by the factor $(0.0275/0.443)/(0.951/0.993) = 0.065$, from $0.515$ to $0.033$. The measured $0.036$ is close, but the test is a rough one. The weight at \qty{2311}{Hz} lies near a zero of the spectrum of the tap, so it changes fast with the length. A tap of \qty{0.95}{ms} gives the ratio $0.050$, and one of \qty{1.05}{ms} gives $0.014$. The frequencies and the decay times did not change, as the impulse response says: a tap chooses only the weights.

::: check chk:dlt-glass-lab
1. Why does the ring of a glass end on its lowest note, though both modes have nearly the same $Q$?
2. How long a record would show the line of the strongest mode from the spectrum, with no fit?
3. The lead tap lasts \qty{0.30}{ms} instead of \qty{0.10}{ms}. Does the ratio of the peaks change much?
:::
