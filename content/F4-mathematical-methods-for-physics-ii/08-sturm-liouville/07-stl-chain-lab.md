---
title: "Lab: a hanging chain on video"
---

The chain of @sec:stl-form makes two claims that a phone can test. Its period grows as $\sqrt{L}$, with the factor $2\pi/\sqrt{g \times 1.4458}$ in place of the $2\pi/\sqrt{g}$ of a pendulum. Its second mode has a still point at the height $0.1898\,L$, the same fraction for every length. The mass of the chain enters neither claim, so any chain of small balls will do.

## The model to test

The first mode has the frequency $f_1 = \sqrt{g\,\lambda_1 L/L}/(2\pi)$ with $\lambda_1 L = 1.4458$ (@eq:stl-chain-series). So the period is
$$ T_1 = C\,\sqrt{L} , \qquad C = \frac{2\pi}{\sqrt{g\,\lambda_1 L}} = \frac{2\pi}{\sqrt{\qty{9.81}{m/s^2} \times 1.4458}} = \qty{1.6684}{s/m^{1/2}} . $$ {#eq:stl-lab-period}
A pendulum with all of its mass at the lower end has $\lambda_1 L = 1$ and the factor $2\pi/\sqrt{g} = \qty{2.006}{s/m^{1/2}}$. The chain swings faster, like a pendulum of the length $L/1.4458 = 0.692\,L$.

The second mode is $J_0\bigl(2\sqrt{\lambda_2 x}\bigr)$, and its zero inside the chain lies where $2\sqrt{\lambda_2 x}$ equals the first zero $2.4048$ of $J_0$. The first mode puts the same zero at the hook, so $2\sqrt{\lambda_1 L} = 2.4048$ too. Divide the two, and the node sits where the example of @sec:stl-form found it,
$$ \frac{x_\mathrm{node}}{L} = \frac{\lambda_1}{\lambda_2} = \frac{1.4458}{7.6178} = 0.1898 . $$ {#eq:stl-lab-node}
The ratio of the frequencies is $f_2/f_1 = \sqrt{7.6178/1.4458} = 2.2954$, far from the $2$ of a string.

## The lab

::: lab lab:stl-chain-swing (The modes of a hanging chain) {kind=home kit=phone}
*Goal.* Film a ball chain swinging at five lengths from \qty{30}{cm} to \qty{100}{cm}, and find its period from the frames of the video. Fit @eq:stl-lab-period for $C$, and from it find $g$ or the eigenvalue $\lambda_1 L$. Then shake the chain into its second mode, and read the height of its node and its frequency.

*Kit.* A ball chain about \qty{1.2}{m} long, of the kind sold for lamp pulls and plugs, with balls a few millimetres across. A binder clip, and a shelf or a door frame to clip it to. A tape measure or a ruler marked in millimetres, and tape. A phone that films at 30 frames per second, a stand that holds it still, and an app or a computer program that steps through a video one frame at a time. A second phone with a stopwatch, and a metronome app.

*Set-up.* Clip the chain to the edge of the shelf, so that the clip holds it at one point and the rest hangs free (@fig:stl-lab-setup). Tape the ruler upright on the wall a few centimetres beside the chain, with its zero at the height of the lower end. Stick a strip of tape upright on the wall right behind the chain at rest, to mark its centre line. Set the phone on its stand about \qty{1.5}{m} in front, square to the wall, so that the whole chain and the ruler fill the frame. To check the frame rate, film the stopwatch on the second phone for one minute. Step to two frames 1800 apart, and read the time between them on the stopwatch. A phone may record a little off its label, and more so in dim light, so film in good light.

*Steps.*

1. Before you start, write down your prediction. Does the chain of \qty{80}{cm} swing faster or slower than a small ball on a thread of the same length, and by how much?
2. Let the chain hang \qty{30}{cm} below the clip, and measure $L$ from the clip to the bottom of the last ball. Pull the lower end aside by about a tenth of $L$, with the chain held straight, and let go. A straight chain is close to the first mode (@sec:stl-expansion). Let it swing twice, so that the jolt of the release dies out, and film twenty swings.
3. In the video, find the frame where the lower end crosses the tape moving to the right. Count the frames to the same crossing twenty swings later. Time the crossings at the centre, where the end moves fastest, and not at the turns, where it lingers.
4. Repeat for $L = \qty{45}{cm}$, \qty{60}{cm}, \qty{80}{cm} and \qty{100}{cm}. Each period is $T = (\text{frames})/(30 \times 20)$ in seconds.
5. Fit $T = C\sqrt{L}$ to the five points. Find $g$ from $C$ with $\lambda_1 L = 1.4458$, or $\lambda_1 L$ from $C$ with your local $g$.
6. With $L = \qty{80}{cm}$, take the clip off the shelf and hold it in your hand. Set the metronome to $92$ beats per minute, and move your hand a few millimetres to the right on each beat. Adjust the rate a little until the lower end swings against the middle of the chain, with a still point between them.
7. Film the chain with the ruler behind it. Read the height of the still point. Then hold the hand still and count the frames for ten swings of the lower end, while the chain swings freely in that shape.

::: safety
Keep the swings small and the chain away from the eyes; a chain swung hard can whip. If the shelf is high, use a stable step and not a chair on wheels.
:::
:::

::: figure fig:stl-lab-setup {fig=f4-08-lab-setup width=0.8}
The set-up of the lab. A binder clip holds the ball chain at the edge of a shelf, and a ruler on the wall beside it has its zero at the height of the lower end. The phone stands about \qty{1.5}{m} in front. The dashed line shows the first mode, and the dotted line the second mode with its node at $0.19\,L$.
:::

## Results

This page has no measured data set. The frame counts below come from @eq:stl-lab-period with $g = \qty{9.81}{m/s^2}$, rounded to whole frames and moved by up to one frame, as a reading by eye would move them. A real run gives its own numbers.

| $L$ (cm) | Frames for 20 swings | $T$ (s) | $T^2$ ($\unit{s^2}$) |
| --- | --- | --- | --- |
| 30 | 548 | 0.9133 | 0.8342 |
| 45 | 672 | 1.1200 | 1.2544 |
| 60 | 776 | 1.2933 | 1.6727 |
| 80 | 895 | 1.4917 | 2.2251 |
| 100 | 1001 | 1.6683 | 2.7833 |

A free fit of $\ln T$ against $\ln L$ gives the power $0.5001$, so the period does grow as $\sqrt{L}$. The fit of $T = C\sqrt{L}$ gives $C = \qty{1.6685(4)}{s/m^{1/2}}$ (@fig:stl-lab-periods). The points scatter about it by less than \qty{1}{ms}, below the \qty{1.7}{ms} of one frame spread over twenty swings. With $\lambda_1 L = 1.4458$, step 5 gives
$$ g = \frac{4\pi^2}{\lambda_1 L\,C^2} = \frac{4\pi^2}{1.4458 \times (\qty{1.6685}{s/m^{1/2}})^2} = \qty{9.808(5)}{m/s^2} , $$
within \qty{0.02}{\%} of the value used. With $g = \qty{9.81}{m/s^2}$ instead, the same $C$ gives $\lambda_1 L = 1.4455$.

::: figure fig:stl-lab-periods {fig=f4-08-lab-periods width=0.8}
The period of the chain against its length, from the sample frame counts of the lab, not from a measurement. The dots are the five periods, and the accent curve is the fit $T = C\sqrt{L}$ with $C = \qty{1.6685}{s/m^{1/2}}$. The dashed curve is a pendulum of the same length, which swings slower by the factor $\sqrt{1.4458} = 1.202$.
:::

In the second mode the chain of \qty{80}{cm} swings ten times in $196$ frames, so $f_2 = \qty{1.531}{Hz}$. The first mode at this length has $f_1 = 1/T = \qty{0.6704}{Hz}$, and the ratio is $2.283$. The model gives \qty{1.538}{Hz} and $2.2954$. A count of $196$ frames is good to one frame, or \qty{0.5}{\%}, so the two agree within the reading. The still point is read at \qty{15.5}{cm} above the lower end, where @eq:stl-lab-node puts it at $0.1898 \times \qty{80}{cm} = \qty{15.18}{cm}$ (@fig:stl-lab-node).

::: figure fig:stl-lab-node {fig=f4-08-lab-node width=0.8}
The second mode of the chain of \qty{80}{cm}, with the height up the page. The accent curve is $J_0\bigl(2\sqrt{\lambda_2 x}\bigr)$, which crosses zero at \qty{15.18}{cm}. The dot at the left is the still point read from the sample video, \qty{15.5(5)}{cm}. The dashed curve is the first mode, which has no node on the chain.
:::

## What the lab shows

Which number of the lab is the most precise? The frame count makes it the period. One frame is \qty{33}{ms}, but twenty swings spread it over up to \qty{33}{s}, so the period is good to \qty{0.1}{\%} to \qty{0.2}{\%}. The percent error of $g$ from one length is twice as large, and the fit of all five brings it down. The length is the next error. An error of \qty{2}{mm} in $L = \qty{30}{cm}$ moves the expected period by \qty{0.3}{\%}. Measure to the bottom of the last ball, since the model counts the whole chain.

A ball chain is close to the model, but not equal to it. A chain \qty{30}{cm} long has about a hundred balls, so its steps are small next to the length of any low mode. It bends with almost no stiffness, and the air slows the swing without changing its period much. A wide swing is not linear, and it lengthens the period as it does for a pendulum, so keep the end within a tenth of $L$. The clip must not move. A clip on a loose shelf adds its own swing and lowers both frequencies.

The second mode tests the shape and not only a number. The node at $0.19\,L$ follows from the Bessel function and from nothing in the chain itself, so a long chain and a short one put it at the same fraction. Mode 2 dies out faster than mode 1, and a shaking hand mixes in some of mode 1. So read the node while you drive the chain, and count the free swings soon after the hand stops.

::: check chk:stl-chain-lab
1. A chain \qty{50}{cm} long swings twenty times in $708$ frames at 30 frames per second. Find $C$ and $g$.
2. Why does the mass per metre of the chain not enter the period?
3. Where is the node of mode 2 on a chain \qty{1.2}{m} long?
:::
